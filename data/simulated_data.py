
from datetime import datetime

drone_observations = [
    {
        "frame_id": 1,
        "timestamp": "2026-12-03 12:00:00",
        "location": "Main Gate",
        "latitude": 12.9716,
        "longitude": 77.5946,
        "altitude": 15,
        "description": "A blue Ford F150 truck is entering through the main gate.",
        "objects": ["truck", "vehicle"],
        "activity": "vehicle_entering"
    },
    {
        "frame_id": 2,
        "timestamp": "2026-12-03 12:01:00",
        "location": "Main Gate",
        "latitude": 12.9717,
        "longitude": 77.5947,
        "altitude": 15,
        "description": "A person is walking near the main gate.",
        "objects": ["person"],
        "activity": "walking"
    },
    {
        "frame_id": 3,
        "timestamp": "2026-12-03 12:05:00",
        "location": "Garage",
        "latitude": 12.9718,
        "longitude": 77.5948,
        "altitude": 18,
        "description": "A blue Ford F150 truck is parked near the garage.",
        "objects": ["truck", "vehicle"],
        "activity": "vehicle_parked"
    },
    {
        "frame_id": 4,
        "timestamp": "2026-12-03 12:10:00",
        "location": "Parking Area",
        "latitude": 12.9719,
        "longitude": 77.5949,
        "altitude": 18,
        "description": "Two people are walking through the parking area.",
        "objects": ["person"],
        "activity": "walking"
    },
    {
        "frame_id": 5,
        "timestamp": "2026-12-03 23:59:00",
        "location": "Main Gate",
        "latitude": 12.9716,
        "longitude": 77.5946,
        "altitude": 15,
        "description": "A person is standing near the main gate at night.",
        "objects": ["person"],
        "activity": "loitering"
    },
    {
        "frame_id": 6,
        "timestamp": "2026-12-04 00:01:00",
        "location": "Main Gate",
        "latitude": 12.9716,
        "longitude": 77.5946,
        "altitude": 15,
        "description": "The person is still standing near the main gate.",
        "objects": ["person"],
        "activity": "loitering"
    },
    {
        "frame_id": 7,
        "timestamp": "2026-12-04 00:05:00",
        "location": "Main Gate",
        "latitude": 12.9716,
        "longitude": 77.5946,
        "altitude": 15,
        "description": "The person has left the main gate.",
        "objects": ["person"],
        "activity": "leaving"
    },
    {
        "frame_id": 8,
        "timestamp": "2026-12-04 00:10:00",
        "location": "Garage",
        "latitude": 12.9718,
        "longitude": 77.5948,
        "altitude": 18,
        "description": "A blue Ford F150 truck is seen near the garage again.",
        "objects": ["truck", "vehicle"],
        "activity": "vehicle_present"
    }
]


def get_all_observations():
    return drone_observations


def get_observations_by_object(object_name):
    return [
        observation
        for observation in drone_observations
        if object_name.lower() in observation["objects"]
    ]


def get_observations_by_location(location):
    return [
        observation
        for observation in drone_observations
        if observation["location"].lower() == location.lower()
    ]
