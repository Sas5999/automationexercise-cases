from __future__ import annotations

from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = PROJECT_ROOT / "config"


def get_settings(env_name: str = "dev") -> dict:
    config_path = CONFIG_DIR / f"{env_name}.yaml"
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with config_path.open("r", encoding="utf-8") as stream:
        settings = yaml.safe_load(stream) or {}

    if "base_url" not in settings:
        raise KeyError(f"'base_url' is missing in {config_path}")

    settings.setdefault("browser", "chromium")
    settings.setdefault("timeout_ms", 15000)
    return settings
