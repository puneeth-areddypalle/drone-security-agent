
from collections import defaultdict


class ContextTracker:
    def __init__(self):
        self.object_context = defaultdict(list)

    def update_context(self, event):
        for object_name in event["objects"]:
            self.object_context[object_name].append({
                "timestamp": event["timestamp"],
                "location": event["location"],
                "activity": event["activity"],
                "frame_id": event["frame_id"]
            })

    def get_context(self, object_name):
        return self.object_context.get(object_name.lower(), [])

    def summarize_object(self, object_name):
        history = self.get_context(object_name)

        if not history:
            return f"No observations found for {object_name}."

        locations = sorted({
            item["location"] for item in history
        })

        activities = sorted({
            item["activity"].replace("_", " ")
            for item in history
        })

        return (
            f"{object_name.capitalize()} was observed "
            f"{len(history)} times. "
            f"Locations: {', '.join(locations)}. "
            f"Activities: {', '.join(activities)}."
        )
