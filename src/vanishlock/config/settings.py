import json
from pathlib import Path


APP_DIR = Path.home() / "Library" / "Application Support" / "VanishLock"
SETTINGS_FILE = APP_DIR / "settings.json"


DEFAULT_SETTINGS = {
    "walk_away_enabled": True,
    "right_hand_fist_enabled": True,
    "camera_enabled": True,
    "sensitivity": 0.7,
    "protection_enabled": False,
}


class Settings:
    def __init__(self):
        APP_DIR.mkdir(parents=True, exist_ok=True)
        self.data = DEFAULT_SETTINGS.copy()
        self.load()

    def load(self):
        if not SETTINGS_FILE.exists():
            self.save()
            return

        try:
            with SETTINGS_FILE.open("r", encoding="utf-8") as file:
                saved_data = json.load(file)

            if isinstance(saved_data, dict):
                for key in DEFAULT_SETTINGS:
                    if key in saved_data:
                        self.data[key] = saved_data[key]

        except (json.JSONDecodeError, OSError):
            self.data = DEFAULT_SETTINGS.copy()
            self.save()

    def save(self):
        with SETTINGS_FILE.open("w", encoding="utf-8") as file:
            json.dump(self.data, file, indent=4)

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value):
        if key not in DEFAULT_SETTINGS:
            raise KeyError(f"Unknown setting: {key}")

        self.data[key] = value
        self.save()