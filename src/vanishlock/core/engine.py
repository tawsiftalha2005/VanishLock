from vanishlock.config.settings import Settings
from vanishlock.core.monitor import ProtectionMonitor
from vanishlock.security.system_lock import SystemLock


class ProtectionEngine:
    def __init__(self):
        self.settings = Settings()
        self.is_running = False
        self.monitor = None

    def start(self):
        if self.is_running:
            return True

        if not self.settings.get("camera_enabled"):
            return False

        fist_enabled = self.settings.get("right_hand_fist_enabled")
        walk_away_enabled = self.settings.get("walk_away_enabled")

        if not fist_enabled and not walk_away_enabled:
            return False

        self.monitor = ProtectionMonitor(
            on_fist_detected=SystemLock.lock,
            is_fist_enabled=lambda: (
                self.settings.get("right_hand_fist_enabled")
            ),
            on_walk_away_detected=SystemLock.lock,
            is_walk_away_enabled=lambda: (
                self.settings.get("walk_away_enabled")
            ),
        )

        if not self.monitor.start():
            self.monitor = None
            return False

        self.is_running = True
        self.settings.set("protection_enabled", True)
        return True

    def stop(self):
        if self.monitor is not None:
            self.monitor.stop()
            self.monitor = None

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
        if trigger not in (
            "walk_away_enabled",
            "right_hand_fist_enabled",
        ):
            raise ValueError("Invalid security trigger")

        self.settings.set(trigger, bool(enabled))
