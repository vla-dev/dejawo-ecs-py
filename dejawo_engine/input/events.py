from enum import Enum


class EventType(Enum):
    QUIT = "quit"
    KEY_DOWN = "key_down"
    KEY_UP = "key_up"
    UNKNOWN = "unknown"


class Event:
    def __init__(self, event_type: EventType, key: str = None):
        self.type = event_type
        self.key = key
