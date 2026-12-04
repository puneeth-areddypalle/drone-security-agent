
from data.simulated_data import get_all_observations
from modules.analysis_agent import SecurityAnalystAgent
from modules.event_manager import EventManager
from modules.context_tracker import ContextTracker


observations = get_all_observations()

agent = SecurityAnalystAgent()
events = agent.analyze_all(observations)

event_manager = EventManager()
event_manager.add_events(events)

context_tracker = ContextTracker()

for event in events:
    context_tracker.update_context(event)

print("EVENT SUMMARY")
print(event_manager.get_event_summary())

print("\nTRUCK EVENTS")
truck_events = event_manager.get_events_by_object("truck")

for event in truck_events:
    print(event["event_summary"])

print("\nMAIN GATE EVENTS")
gate_events = event_manager.get_events_by_location("Main Gate")

for event in gate_events:
    print(event["event_summary"])

print("\nTRUCK CONTEXT")
print(context_tracker.summarize_object("truck"))

print("\nACTIVITY REPORT")
for report in event_manager.generate_activity_report():
    print(report)
