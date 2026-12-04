
from data.simulated_data import get_all_observations
from modules.analysis_agent import SecurityAnalystAgent


observations = get_all_observations()

agent = SecurityAnalystAgent()

events = agent.analyze_all(observations)

print("Total events generated:", len(events))

print("\nEvent summaries:")
for event in events:
    print(event["event_summary"])

print("\nTruck history:")
truck_history = agent.get_object_history("truck")

for item in truck_history:
    print(
        item["timestamp"],
        item["location"],
        item["activity"]
    )

print("\nPerson history:")
person_history = agent.get_object_history("person")

for item in person_history:
    print(
        item["timestamp"],
        item["location"],
        item["activity"]
    )
