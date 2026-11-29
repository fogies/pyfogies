"""Test fogies.tasks.terraform get_task_apply/get_task_destroy."""

import io
import pathlib
import sys

import pytest
from invoke.context import Context
from pydantic import BaseModel

from fogies.tasks.terraform import get_task_apply, get_task_destroy
from fogies.tools.terraform import terraform_tfvars
from tasks.paths import STAGING_BINARY_CACHE_PATH

_MODULE_PATH = pathlib.Path(__file__).parent


class _TestVars(BaseModel):
    content: str


def test_task_apply_and_destroy(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: pathlib.Path,
) -> None:
    """apply creates the resource using a passed tfvars value; destroy removes it."""
    monkeypatch.setattr(sys, "stdin", io.StringIO(""))
    expected_file_path = _MODULE_PATH / "test_resource.txt"
    expected_content = "test_task_apply_and_destroy"

    task_apply = get_task_apply(
        module_path=_MODULE_PATH,
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        tfvars_factory=lambda: terraform_tfvars(
            path=tmp_path / "test.tfvars.json",
            variables=_TestVars(content=expected_content),
        ),
        default_apply_auto_approve=True,
    )
    task_destroy = get_task_destroy(
        module_path=_MODULE_PATH,
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        tfvars_factory=lambda: terraform_tfvars(
            path=tmp_path / "test.tfvars.json",
            variables=_TestVars(content=expected_content),
        ),
        default_destroy_auto_approve=True,
    )

    try:
        _ = task_apply(Context())
        assert expected_file_path.exists()
        assert (
            expected_file_path.read_text(encoding="utf-8").strip() == expected_content
        )
    finally:
        _ = task_destroy(Context())
        assert not expected_file_path.exists()


def test_task_apply_and_destroy_run_twice(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: pathlib.Path,
) -> None:
    """The same task objects can run more than once in one process.

    tfvars_factory builds a fresh terraform_tfvars() context manager on each
    call; passing a single pre-built context manager instead would fail on
    this second run, since a @contextlib.contextmanager instance can only be
    entered once.
    """
    monkeypatch.setattr(sys, "stdin", io.StringIO(""))
    expected_file_path = _MODULE_PATH / "test_resource.txt"
    expected_content = "test_task_apply_and_destroy_run_twice"

    task_apply = get_task_apply(
        module_path=_MODULE_PATH,
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        tfvars_factory=lambda: terraform_tfvars(
            path=tmp_path / "test.tfvars.json",
            variables=_TestVars(content=expected_content),
        ),
        default_apply_auto_approve=True,
    )
    task_destroy = get_task_destroy(
        module_path=_MODULE_PATH,
        binary_cache_path=STAGING_BINARY_CACHE_PATH,
        tfvars_factory=lambda: terraform_tfvars(
            path=tmp_path / "test.tfvars.json",
            variables=_TestVars(content=expected_content),
        ),
        default_destroy_auto_approve=True,
    )

    try:
        for _ in range(2):
            _ = task_apply(Context())
            assert expected_file_path.exists()
            assert (
                expected_file_path.read_text(encoding="utf-8").strip()
                == expected_content
            )
            _ = task_destroy(Context())
            assert not expected_file_path.exists()
    finally:
        _ = task_destroy(Context())
