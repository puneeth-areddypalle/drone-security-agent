
from data.simulated_data import get_all_observations
from modules.analysis_agent import SecurityAnalystAgent
from modules.alert_engine import AlertEngine


observations = get_all_observations()

agent = SecurityAnalystAgent()
events = agent.analyze_all(observations)

alert_engine = AlertEngine()

alerts = alert_engine.analyze_events(events)

print("TOTAL ALERTS:", len(alerts))

print("\nSECURITY ALERTS")

for alert in alerts:
    print("--------------------------------")
    print("Alert Type:", alert["alert_type"])
    print("Severity:", alert["severity"])
    print("Time:", alert["timestamp"])
    print("Location:", alert["location"])
    print("Message:", alert["message"])
