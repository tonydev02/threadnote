from app.core.config import Settings


def test_settings_load_local_defaults() -> None:
    settings = Settings()

    assert settings.database_url == "postgresql+psycopg://threadnote:threadnote@localhost:5432/threadnote"
    assert settings.backend_cors_origins == ["http://localhost:3000"]


def test_settings_parse_comma_separated_cors_origins() -> None:
    settings = Settings(backend_cors_origins="http://localhost:3000,http://localhost:3001")

    assert settings.backend_cors_origins == ["http://localhost:3000", "http://localhost:3001"]
