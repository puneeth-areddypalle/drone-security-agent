
from datetime import datetime


class SecurityAnalystAgent:
    def __init__(self):
        self.event_history = []
        self.object_history = {}

    def analyze_frame(self, observation):
        timestamp = datetime.strptime(
            observation["timestamp"],
            "%Y-%m-%d %H:%M:%S"
        )

        objects = observation["objects"]
        activity = observation["activity"]

        event = {
            "frame_id": observation["frame_id"],
            "timestamp": observation["timestamp"],
            "location": observation["location"],
            "altitude": observation["altitude"],
            "description": observation["description"],
            "objects": objects,
            "activity": activity,
            "event_summary": self.generate_summary(observation),
            "hour": timestamp.hour
        }

        for object_name in objects:
            if object_name not in self.object_history:
                self.object_history[object_name] = []

            self.object_history[object_name].append({
                "frame_id": observation["frame_id"],
                "timestamp": observation["timestamp"],
                "location": observation["location"],
                "activity": activity
            })

        self.event_history.append(event)

        return event

    def generate_summary(self, observation):
        objects = ", ".join(observation["objects"])
        activity = observation["activity"].replace("_", " ")

        return (
            f"{objects.capitalize()} detected at "
            f"{observation['location']}. "
            f"Activity: {activity}. "
            f"Time: {observation['timestamp']}."
        )

    def analyze_all(self, observations):
        results = []

        for observation in observations:
            event = self.analyze_frame(observation)
            results.append(event)

        return results

    def get_object_history(self, object_name):
        return self.object_history.get(object_name.lower(), [])
