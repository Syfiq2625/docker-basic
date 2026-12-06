from app.config import read_setting


def test_read_from_env(monkeypatch):
    monkeypatch.setenv("DEMO", "dari-env")
    assert read_setting("DEMO") == "dari-env"


def test_read_from_file_overrides_env(monkeypatch, tmp_path):
    secret = tmp_path / "secret.txt"
    secret.write_text("dari-file\n")
    monkeypatch.setenv("DEMO", "dari-env")
    monkeypatch.setenv("DEMO_FILE", str(secret))
    assert read_setting("DEMO") == "dari-file"


def test_default(monkeypatch):
    monkeypatch.delenv("DEMO", raising=False)
    assert read_setting("DEMO", "bawaan") == "bawaan"
