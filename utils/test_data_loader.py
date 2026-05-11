from __future__ import annotations

import json
import uuid
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"


def load_json_data(file_name: str) -> dict:
    data_path = DATA_DIR / file_name
    with data_path.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def build_test_user(name_prefix: str = "CodexUser") -> dict:
    template = load_json_data("test_users.json")["registration_template"]
    unique_token = uuid.uuid4().hex[:8]
    email = f"{name_prefix.lower()}.{unique_token}@yopmail.com"

    return {
        **template,
        "name": f"{template['name']} {unique_token}",
        "email": email,
    }


def get_checkout_data() -> dict:
    return load_json_data("checkout_data.json")
