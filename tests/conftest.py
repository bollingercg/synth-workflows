import pytest


@pytest.fixture(autouse=True)
def isolated_settings(tmp_path, monkeypatch):
    """Keep tests from reading or writing the real ~/.config settings."""
    monkeypatch.setenv("SYNTH_WORKFLOWS_CONFIG", str(tmp_path / "settings.toml"))
