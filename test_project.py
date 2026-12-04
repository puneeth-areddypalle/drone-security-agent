
from data.simulated_data import get_all_observations
from modules.analysis_agent import SecurityAnalystAgent
from modules.event_manager import EventManager
from modules.context_tracker import ContextTracker
from modules.alert_engine import AlertEngine


observations = get_all_observations()

agent = SecurityAnalystAgent()
events = agent.analyze_all(observations)

event_manager = EventManager()
event_manager.add_events(events)

context_tracker = ContextTracker()

for event in events:
    context_tracker.update_context(event)

alert_engine = AlertEngine()
alerts = alert_engine.analyze_events(events)


assert len(observations) == 8
assert len(events) == 8

assert len(event_manager.get_events_by_object("truck")) == 3
assert len(event_manager.get_events_by_object("person")) == 5

assert len(context_tracker.get_context("truck")) == 3

night_loitering_alerts = [
    alert for alert in alerts
    if alert["alert_type"] == "Night-time loitering"
]

assert len(night_loitering_alerts) == 2

print("All project validation tests passed.")
print("Frames:", len(observations))
print("Events:", len(events))
print("Alerts:", len(alerts))
print("Truck observations:", len(
    event_manager.get_events_by_object("truck")
))
print("Night loitering alerts:", len(
    night_loitering_alerts
))
