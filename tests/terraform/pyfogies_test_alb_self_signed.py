"""Session-scoped ALB fixtures shared across test modules."""

import pathlib
from collections.abc import Iterator

import pytest
import requests
from pydantic import BaseModel

from fogies.ready_poll import (
    READY_POLL_EXCEPTIONS_HTTP,
    READY_POLL_TIMING_LONG,
    ready_poll,
)
from fogies.terraform.alb import AlbOutput
from fogies.terraform.backend import BackendOutput
from fogies.terraform.network import NetworkOutput
from fogies.tools.aws_environ import AwsEnviron
from fogies.tools.command import CommandParams
from fogies.tools.terraform import (
    ApplyParams,
    DestroyParams,
    InitParams,
    terraform_output,
    terraform_tfbackend,
    terraform_tfvars,
)
from tasks.paths import STAGING_BINARY_CACHE_PATH, TEST_BACKEND_STATUS_PATH
from tests.pyfogies_tests_config import PyfogiesTestsConfig
from tests.terraform.backend import PyfogiesTestBackendStates

_TEST_ALB_SELF_SIGNED_NAME = "pyfogies-test-alb-self-signed"
_TEST_ALB_SELF_SIGNED_TAGS = {"Project": "pyfogies-test-alb-self-signed"}
_TEST_ALB_SELF_SIGNED_MODULE = pathlib.Path(__file__).parent / "test_alb_self_signed"


class _PyfogiesTestAlbSelfSignedTerraformOutput(BaseModel):
    alb: AlbOutput
    alb_security_group_id: str


class PyfogiesTestAlbSelfSignedOutput(_PyfogiesTestAlbSelfSignedTerraformOutput):
    """What the fixture provides: the module's output, and what tests verify it with."""

    # The ALB's self-signed certificate, for a request to verify the ALB with.
    certificate_pem_path: pathlib.Path


class _TestAlbSelfSignedVars(BaseModel):
    region: str
    alb_name: str
    vpc_id: str
    subnet_ids: list[str]
    tags: dict[str, str] = {}


def _write_certificate_pem(alb: AlbOutput, path: pathlib.Path) -> pathlib.Path:
    """Write the ALB's self-signed certificate to *path*, and return it.

    `requests` verifies against a file, not against the certificate's text.
    """
    assert alb.certificate_pem is not None
    _ = path.write_text(alb.certificate_pem, encoding="utf-8", newline="\n")
    return path


def _wait_for_listener(*, url: str, verify: str) -> None:
    """Poll *url* until it answers.

    Any HTTP status counts as an answer; the tests assert on the responses.
    """
    for attempt in ready_poll(
        exceptions=READY_POLL_EXCEPTIONS_HTTP, timing=READY_POLL_TIMING_LONG
    ):
        with attempt:
            _ = requests.get(url, verify=verify, timeout=5, allow_redirects=False)


def _wait_for_alb(dns_name: str, certificate_pem_path: pathlib.Path) -> None:
    """Wait until both the HTTP and the HTTPS listener respond."""
    _wait_for_listener(
        url="http://{}".format(dns_name), verify=str(certificate_pem_path)
    )
    _wait_for_listener(
        url="https://{}".format(dns_name), verify=str(certificate_pem_path)
    )


@pytest.fixture(scope="session")
def pyfogies_test_alb_self_signed(
    pyfogies_test_config: PyfogiesTestsConfig,
    pyfogies_test_aws_environ: AwsEnviron,
    pyfogies_test_backend: BackendOutput,
    pyfogies_test_network: NetworkOutput,
    tmp_path_factory: pytest.TempPathFactory,
) -> Iterator[PyfogiesTestAlbSelfSignedOutput]:
    """Session-scoped self-signed ALB. Shared by ALB tests and other test modules."""
    command_params = CommandParams(in_stream=False)
    module_path = _TEST_ALB_SELF_SIGNED_MODULE
    tmp_path = tmp_path_factory.mktemp("pyfogies-test-alb-self-signed")
    tfbackend_path = tmp_path / "pyfogies-test-alb-self-signed.tfbackend"
    tfvars_path = tmp_path / "pyfogies-test-alb-self-signed.tfvars.json"
    backend_config = pyfogies_test_backend[
        PyfogiesTestBackendStates.TEST_ALB_SELF_SIGNED
    ]

    with (
        terraform_tfbackend(
            path=tfbackend_path,
            backend_config=backend_config,
            aws_environ=pyfogies_test_aws_environ,
        ) as tfbackend_path,
        terraform_tfvars(
            path=tfvars_path,
            variables=_TestAlbSelfSignedVars(
                region=pyfogies_test_config.aws.region,
                alb_name=_TEST_ALB_SELF_SIGNED_NAME,
                vpc_id=pyfogies_test_network.vpc_id,
                subnet_ids=list(pyfogies_test_network.subnet_ids),
                tags=_TEST_ALB_SELF_SIGNED_TAGS,
            ),
        ) as tfvars_path,
        terraform_output(
            binary_cache_path=STAGING_BINARY_CACHE_PATH,
            command_params=command_params,
            module_path=module_path,
            tfvars_path=tfvars_path,
            tfbackend_path=tfbackend_path,
            backend_config=backend_config,
            aws_environ=pyfogies_test_aws_environ,
            backend_status_path=TEST_BACKEND_STATUS_PATH,
            init_on_entry=True,
            init_params=InitParams(upgrade=True, reconfigure=True),
            apply_on_entry=True,
            apply_params=ApplyParams(auto_approve=True),
            destroy_on_exit=True,
            destroy_params=DestroyParams(auto_approve=True),
            output_model=_PyfogiesTestAlbSelfSignedTerraformOutput,
        ) as tf_output,
    ):
        certificate_pem_path = _write_certificate_pem(
            tf_output.alb, tmp_path / "certificate.pem"
        )
        _wait_for_alb(tf_output.alb.alb_dns_name, certificate_pem_path)
        yield PyfogiesTestAlbSelfSignedOutput(
            alb=tf_output.alb,
            alb_security_group_id=tf_output.alb_security_group_id,
            certificate_pem_path=certificate_pem_path,
        )
