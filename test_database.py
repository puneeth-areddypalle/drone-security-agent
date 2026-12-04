
from data.simulated_data import get_all_observations
from modules.analysis_agent import SecurityAnalystAgent
from modules.alert_engine import AlertEngine
from modules.database_manager import DatabaseManager


observations = get_all_observations()

agent = SecurityAnalystAgent()
events = agent.analyze_all(observations)

alert_engine = AlertEngine()
alerts = alert_engine.analyze_events(events)

database = DatabaseManager()

for observation in observations:
    database.save_frame(observation)
    database.save_telemetry(observation)

for event in events:
    database.save_event(event)

for alert in alerts:
    database.save_alert(alert)

print("Frames and events saved successfully.")

print("\nTRUCK FRAME SEARCH")

truck_frames = database.search_frames_by_object("truck")

for frame in truck_frames:
    print(
        frame["timestamp"],
        frame["location"],
        frame["description"]
    )

print("\nSAVED ALERTS")

for alert in database.get_all_alerts():
    print(
        alert["alert_type"],
        alert["severity"],
        alert["timestamp"]
    )

database.close()
