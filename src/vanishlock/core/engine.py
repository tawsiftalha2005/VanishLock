from vanishlock.config.settings import Settings


class ProtectionEngine:
    def __init__(self):
        self.settings = Settings()
        self.is_running = False

    def start(self):
        self.is_running = True
        self.settings.set("protection_enabled", True)

    def stop(self):
        self.is_running = False
        self.settings.set("protection_enabled", False)

    def get_status(self):
        return {
            "protection_enabled": self.is_running,
            "walk_away_enabled": self.settings.get("walk_away_enabled"),
            "right_hand_fist_enabled": self.settings.get("right_hand_fist_enabled"),
            "camera_enabled": self.settings.get("camera_enabled"),
            "sensitivity": self.settings.get("sensitivity"),
        }

    def update_trigger(self, trigger, enabled):
        if trigger not in ("walk_away_enabled", "right_hand_fist_enabled"):
            raise ValueError("Invalid security trigger")

        self.settings.set(trigger, bool(enabled))