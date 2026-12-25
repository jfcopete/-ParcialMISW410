from pathlib import Path

import aurora_assess

ROOT = Path(__file__).resolve().parents[1]
SECRET_MARKERS = (
    "AKIA",
    "aws_secret_access_key",
    "BEGIN PRIVATE KEY",
    "BEGIN RSA PRIVATE KEY",
)


def test_package_version_matches_project_metadata() -> None:
    assert aurora_assess.__version__ == "0.1.0"


def test_env_example_has_no_secret_material() -> None:
    text = (ROOT / ".env.example").read_text(encoding="utf-8")
    lowered = text.lower()
    for marker in SECRET_MARKERS:
        assert marker.lower() not in lowered
    assert "PORTAL_HOST=127.0.0.1" in text
    assert "AWS_REGION=us-east-1" in text
