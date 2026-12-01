# Publishing the independent library

Distribution: **mipc-camera-client-local**. Import: `mipc_camera_client_local`.
The original project and its PyPI name remain credited and separate.

## One-time PyPI setup

In the maintainer's PyPI account, open
[Publishing](https://pypi.org/manage/account/publishing/) and add a pending
GitHub Trusted Publisher with these exact fields:

| Field | Value |
| --- | --- |
| PyPI project name | `mipc-camera-client-local` |
| GitHub owner | `brylee123` |
| Repository | `mipc-camera-client-python` |
| Workflow filename | `release.yml` |
| Environment | `pypi` |

Use the workflow filename, not its display name or full path. No API token needs
to be shared or stored in this repository. A pending publisher does not reserve
the name; it creates the project on the first successful publication.

## Release order

1. Review and merge the library packaging PR to `main` after its tests pass.
2. Confirm the pending publisher above exists. Optionally configure required
   reviewers on the GitHub environment named `pypi`.
3. Create a GitHub release tagged `v0.2.0` at the reviewed main commit. The release
   event starts `.github/workflows/release.yml`.
4. The workflow verifies that the commit belongs to main, matches the tag to the
   package version, tests Python 3.10/3.12/3.14, builds wheel and sdist, checks the
   metadata and embedded RPC data, and publishes through PyPI Trusted Publishing.
5. Verify `https://pypi.org/project/mipc-camera-client-local/0.2.0/` exists and a
   clean environment can install `mipc-camera-client-local==0.2.0` from PyPI.
6. Only then merge and release the Home Assistant dependency migration, after
   its regular clean-install tests, HACS and hassfest checks pass.

Local wheel tests do not prove that PyPI publication completed. Do not publish
the integration while its pinned dependency is unavailable. PyPI versions are
immutable; make a new version for later changes rather than rebuilding 0.2.0.

## Local verification

```shell
poetry check --lock
poetry install --with=dev --extras audio
poetry run pytest -q
poetry build
python tools/check_distribution.py dist 0.2.0
python -m twine check --strict dist/*
```

Keep `dist/` limited to the independent distribution. The identity check rejects
an old-name wheel or multiple release versions in the publication directory.
