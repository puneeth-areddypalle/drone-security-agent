
from data.simulated_data import (
    get_all_observations,
    get_observations_by_object,
    get_observations_by_location
)

observations = get_all_observations()

print("Total frames:", len(observations))

print("\nAll drone observations:")
for observation in observations:
    print(
        observation["frame_id"],
        observation["timestamp"],
        observation["description"]
    )

print("\nTruck observations:")
for observation in get_observations_by_object("truck"):
    print(observation["description"])

print("\nMain gate observations:")
for observation in get_observations_by_location("Main Gate"):
    print(observation["description"])
