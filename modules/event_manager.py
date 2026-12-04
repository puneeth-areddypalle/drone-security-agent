
from collections import defaultdict


class EventManager:
    def __init__(self):
        self.events = []
        self.object_counts = defaultdict(int)
        self.location_counts = defaultdict(int)

    def add_event(self, event):
        self.events.append(event)

        for object_name in event["objects"]:
            self.object_counts[object_name] += 1

        self.location_counts[event["location"]] += 1

    def add_events(self, events):
        for event in events:
            self.add_event(event)

    def get_events_by_object(self, object_name):
        return [
            event
            for event in self.events
            if object_name.lower() in event["objects"]
        ]

    def get_events_by_location(self, location):
        return [
            event
            for event in self.events
            if event["location"].lower() == location.lower()
        ]

    def get_event_summary(self):
        return {
            "total_events": len(self.events),
            "object_counts": dict(self.object_counts),
            "location_counts": dict(self.location_counts)
        }

    def generate_activity_report(self):
        report = []

        for object_name, count in self.object_counts.items():
            report.append(
                f"{object_name.capitalize()} appeared in "
                f"{count} frame observations."
            )

        for location, count in self.location_counts.items():
            report.append(
                f"{location} had {count} recorded observations."
            )

        return report
