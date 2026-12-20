from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_docker_build_context_includes_license_notice():
    assert "!NOTICE" in (ROOT / ".dockerignore").read_text(encoding="utf-8").splitlines()
    assert "COPY pyproject.toml README.md LICENSE NOTICE ./" in (
        ROOT / "Dockerfile"
    ).read_text(encoding="utf-8")
