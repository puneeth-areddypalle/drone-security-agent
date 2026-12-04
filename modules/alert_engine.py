
from datetime import datetime


class AlertEngine:
    def __init__(self):
        self.alerts = []

        self.restricted_locations = [
            "Server Room",
            "Restricted Zone"
        ]

    def analyze_event(self, event):
        timestamp = datetime.strptime(
            event["timestamp"],
            "%Y-%m-%d %H:%M:%S"
        )

        hour = timestamp.hour
        location = event["location"]
        objects = event["objects"]
        activity = event["activity"]

        if (
            "person" in objects
            and activity == "loitering"
            and (hour >= 22 or hour < 5)
        ):
            self.create_alert(
                event,
                "Night-time loitering",
                "HIGH",
                "A person is loitering near the property at night."
            )

        if location in self.restricted_locations:
            if "person" in objects or "vehicle" in objects:
                self.create_alert(
                    event,
                    "Restricted-area activity",
                    "HIGH",
                    "An object was detected in a restricted location."
                )

        if (
            (hour >= 22 or hour < 5)
            and ("person" in objects or "vehicle" in objects)
            and activity != "leaving"
        ):
            self.create_alert(
                event,
                "Unusual night activity",
                "MEDIUM",
                "Person or vehicle activity was detected at night."
            )

    def create_alert(self, event, alert_type, severity, message):
        alert = {
            "frame_id": event["frame_id"],
            "timestamp": event["timestamp"],
            "location": event["location"],
            "alert_type": alert_type,
            "severity": severity,
            "message": message
        }

        self.alerts.append(alert)

    def analyze_events(self, events):
        for event in events:
            self.analyze_event(event)

        return self.alerts

    def get_alerts(self):
        return self.alerts
