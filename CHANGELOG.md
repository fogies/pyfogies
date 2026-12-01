# Changelog

Notable changes will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Will not document changes to agent configuration used in development.

<!--
## [1.0.0] - YYYY-MM-DD

### Added
- New feature description.

### Changed
- Changed feature description.

### Deprecated
- Deprecated feature description.

### Removed
- Removed feature description.

### Fixed
- Bug fix description.

### Security
- Security fix description.

### Documentation
- Documentation change description.

### Tests
- Testing change description.

Entries are described as:
- Added: something new was added.
- Removed: something was removed.
- Fixed: a bug was fixed.
- Refactored: renamed or reorganized, with no change in behavior.
- Updated: something that exists was added to or improved.
- Reworked: something that exists was changed, with potential change in behavior.
-->

## [0.0.0-dev.14] (2026-11-30)

### Changed
- Updated to require Python 3.15. ([#14](https://github.com/fogies/pyfogies/pull/14))
- Updated dependencies. ([#14](https://github.com/fogies/pyfogies/pull/14))
- Updated tasks to use lazy import of expensive modules. ([#14](https://github.com/fogies/pyfogies/pull/14))
- Updated scripts to use `poetry sync`. ([#14](https://github.com/fogies/pyfogies/pull/14))
- Updated `spawn_new_terminal` to support Ctrl+C on Windows. ([#14](https://github.com/fogies/pyfogies/pull/14))
- Refactored library and tests to explicitly use UTF-8 encoding and newline. ([#14](https://github.com/fogies/pyfogies/pull/14))
- Refactored naming of configuration paths. ([#14](https://github.com/fogies/pyfogies/pull/14))

### Fixed
- Fixed undeclared dependencies on `colorama` and `boto3` stubs. ([#14](https://github.com/fogies/pyfogies/pull/14))

### Tests
- Reworked the self-signed ALB fixture. ([#14](https://github.com/fogies/pyfogies/pull/14))

## [0.0.0-dev.13] (2026-11-27)

### Added
- Added `load_config` and support for redirection to another location. ([#13](https://github.com/fogies/pyfogies/pull/13))
- Added `spawn_new_terminal`. ([#13](https://github.com/fogies/pyfogies/pull/13))
- Added tools and tasks for `claude_code` and `claude_desktop`. ([#13](https://github.com/fogies/pyfogies/pull/13))

### Changed
- Reworked `claude_sync` tool and tasks. ([#13](https://github.com/fogies/pyfogies/pull/13))
- Reworked `claude_sync` to use a bucket for recording deletions. ([#13](https://github.com/fogies/pyfogies/pull/13))

## [0.0.0-dev.12] (2026-10-11)

### Added
- Added Terraform module and tasks for `claude_sync`. ([#12](https://github.com/fogies/pyfogies/pull/12))
- Added `--init-migrate-state` to Terraform tasks. ([#12](https://github.com/fogies/pyfogies/pull/12))
- Added `pyrage` dependency, for `age_key`. ([#12](https://github.com/fogies/pyfogies/pull/12))

### Changed
- Refactored for naming clarity of `backend_config`. ([#12](https://github.com/fogies/pyfogies/pull/12))

### Removed
- Removed automatic short flags from tasks. ([#12](https://github.com/fogies/pyfogies/pull/12))

### Tests
- Added `timeout` to `requests` in tests. ([#12](https://github.com/fogies/pyfogies/pull/12))

## [0.0.0-dev.11] (2026-10-08)

### Changed
- Updated `AwsEnviron` to provide `account_id`. ([#11](https://github.com/fogies/pyfogies/pull/11))
- Reworked for naming clarity around Terraform modules for `backend`. ([#11](https://github.com/fogies/pyfogies/pull/11))

### Security
- Reworked to require S3 buckets are created in account regional namespace. ([#11](https://github.com/fogies/pyfogies/pull/11))

## [0.0.0-dev.10] (2026-10-05)

### Changed
- Reworked `get_collection` support in tasks. ([#10](https://github.com/fogies/pyfogies/pull/10))
- Reworked Terraform module for `hosted_zone` to support `mode`. ([#10](https://github.com/fogies/pyfogies/pull/10))

### Removed
- Removed `terraform_templated`. ([#10](https://github.com/fogies/pyfogies/pull/10))
- Removed misleading `region` variable from Terraform modules. ([#10](https://github.com/fogies/pyfogies/pull/10))

### Security
- Added `download_verified` for SHA-256 verification of tool downloads. ([#10](https://github.com/fogies/pyfogies/pull/10))
- Updated Terraform module for `alb` to apply `ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09`. ([#10](https://github.com/fogies/pyfogies/pull/10))

## [0.0.0-dev.9] (2026-10-01)

### Added
- Added `version_format` to `pyfogies_version`. ([#9](https://github.com/fogies/pyfogies/pull/9))

### Changed
- Reworked `access-key` task parameters to be explicit. ([#9](https://github.com/fogies/pyfogies/pull/9))
- Refactored for consistent `_path` suffix. ([#9](https://github.com/fogies/pyfogies/pull/9))
- Updated `Terraform.output` to allow `None`. ([#9](https://github.com/fogies/pyfogies/pull/9))
- Reworked Terraform module for `access_key_permissions`. ([#9](https://github.com/fogies/pyfogies/pull/9))

### Fixed
- Fixed support for AWS root credentials. ([#9](https://github.com/fogies/pyfogies/pull/9))
- Fixed deprecation in Terraform module for `ecr`. ([#9](https://github.com/fogies/pyfogies/pull/9))
- Fixed missing `tags` in Terraform module for `alb`. ([#9](https://github.com/fogies/pyfogies/pull/9))

## [0.0.0-dev.8] (2026-09-18)

### Added
- Added tools for `go` and `claude_sync`. ([#8](https://github.com/fogies/pyfogies/pull/8))

### Changed
- Updated Terraform to require 1.15, gaining support for `const` variables. ([#8](https://github.com/fogies/pyfogies/pull/8))
- Reworked `environ` to consistently expose `raise_if_env_exists`. ([#8](https://github.com/fogies/pyfogies/pull/8))

### Removed
- Removed `__PYFOGIES_VERSION__` from `terraform_templated`. ([#8](https://github.com/fogies/pyfogies/pull/8))

## [0.0.0-dev.7] (2026-09-17)

### Added
- Added consistent support for `tags` variable in Terraform modules. ([#7](https://github.com/fogies/pyfogies/pull/7))
- Added `terraform_templated` with support for `__PYFOGIES_VERSION__`. ([#7](https://github.com/fogies/pyfogies/pull/7))

### Changed
- Reworked tasks to accept context manager factories. ([#7](https://github.com/fogies/pyfogies/pull/7))
- Reworked Terraform tool to resolve relative paths. ([#7](https://github.com/fogies/pyfogies/pull/7))

### Tests
- Refactored testing for Terraform backend. ([#7](https://github.com/fogies/pyfogies/pull/7))

## [0.0.0-dev.6] (2026-09-15)

### Added
- Added Terraform modules for `access_key_permissions`, `alb_dns`, `cloudwatch`, `ecs`, `security_group/alb_public_http_https`, and `security_group/ecs_from_alb_http`. ([#6](https://github.com/fogies/pyfogies/pull/6))
- Added tool and tasks for `aws_access_key`. ([#6](https://github.com/fogies/pyfogies/pull/6))
- Added `ensure_from_template`. ([#6](https://github.com/fogies/pyfogies/pull/6))

### Changed
- Reworked `ready_poll`. ([#6](https://github.com/fogies/pyfogies/pull/6))
- Reworked `aws_environ_from_config` and `aws_environ_from_profile`. ([#6](https://github.com/fogies/pyfogies/pull/6))

### Tests
- Refactored self-signed ALB into a shared fixture. ([#6](https://github.com/fogies/pyfogies/pull/6))
- Updated testing for Terraform modules. ([#6](https://github.com/fogies/pyfogies/pull/6))

## [0.0.0-dev.5] (2026-08-11)

### Added
- Added Terraform modules for `alb`, `backend`, `ecr`, `hosted_zone`, `network`. ([#5](https://github.com/fogies/pyfogies/pull/5))
- Added tools and tasks for `terraform` and `terraform_backend`. ([#5](https://github.com/fogies/pyfogies/pull/5))
- Added tool for `aws_environ`. ([#5](https://github.com/fogies/pyfogies/pull/5))
- Added templates for `secrets/aws.toml`, `secrets/poetry.toml`, `secrets/pyfogies-tests.toml`. ([#5](https://github.com/fogies/pyfogies/pull/5))

### Changed
- Reworked task for `format`. ([#5](https://github.com/fogies/pyfogies/pull/5))
- Updated tool for `command`. ([#5](https://github.com/fogies/pyfogies/pull/5))

### Tests
- Refactored tests. ([#5](https://github.com/fogies/pyfogies/pull/5))
- Updated testing for Terraform modules. ([#5](https://github.com/fogies/pyfogies/pull/5))

## [0.0.0-dev.4] (2026-04-14)

### Added
- Added `py.typed` marker for typed distribution. ([#4](https://github.com/fogies/pyfogies/pull/4))

## [0.0.0-dev.3] (2026-03-24)

### Fixed
- Fixed shadowing caused by `paths.py`. ([#3](https://github.com/fogies/pyfogies/pull/3))

## [0.0.0-dev.2] (2026-03-20)

### Added
- Added tools for `aws_environ`, `command`, `environ`, `ollama`, `terraform`. ([#2](https://github.com/fogies/pyfogies/pull/2))
- Added Terraform module for `backend`. ([#2](https://github.com/fogies/pyfogies/pull/2))

### Tests
- Added testing for Terraform modules. ([#2](https://github.com/fogies/pyfogies/pull/2))
- Updated testing of tools. ([#2](https://github.com/fogies/pyfogies/pull/2))

## [0.0.0-dev.1] (2025-12-23)

### Added
- Added tasks for `format`, `lint`, `poetry`, `test`. ([#1](https://github.com/fogies/pyfogies/pull/1))

### Tests
- Added testing for tool availability. ([#1](https://github.com/fogies/pyfogies/pull/1))
