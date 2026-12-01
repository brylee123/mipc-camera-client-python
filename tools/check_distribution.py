"""Check release metadata and required resources without importing the SDK."""

import email
import sys
import tarfile
import zipfile
from pathlib import Path


def main(directory: str, expected_version: str = "0.2.0") -> None:
    artifacts = Path(directory)
    wheels = list(artifacts.glob("*.whl"))
    sources = list(artifacts.glob("*.tar.gz"))
    assert len(wheels) == len(sources) == 1, "Expected one wheel and one sdist"
    with zipfile.ZipFile(wheels[0]) as wheel:
        names = wheel.namelist()
        metadata = email.message_from_bytes(
            wheel.read(next(n for n in names if n.endswith(".dist-info/METADATA")))
        )
        assert metadata["Name"] == "mipc-camera-client-local"
        assert metadata["Version"] == expected_version
        assert metadata["Requires-Python"] == ">=3.10,<4.0"
        assert "mipc_camera_client_local/endpoints.json" in names
        assert "mipc_camera_client_local/__init__.py" in names
        assert not any(n.startswith("mipc_camera_client/") for n in names)
        assert any(n.endswith("LICENSE") for n in names)
        entry_points = wheel.read(
            next(n for n in names if n.endswith(".dist-info/entry_points.txt"))
        ).decode()
        assert (
            "mipc-camera-client-local=mipc_camera_client_local.cli:main"
            in entry_points.replace(" ", "")
        )
    with tarfile.open(sources[0]) as source:
        names = source.getnames()
        assert any(
            n.endswith("/mipc_camera_client_local/endpoints.json") for n in names
        )
        assert any(n.endswith("/LICENSE") for n in names)
        assert not any("/mipc_camera_client/" in n for n in names)
    print("Release identity, import namespace, CLI, license and RPC data verified")


if __name__ == "__main__":
    main(*sys.argv[1:])
