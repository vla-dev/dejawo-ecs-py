from ..component import Component
from typing import Dict, Optional, List, Tuple


class AudioSource(Component):
    def __init__(self, clips: Optional[Dict[str, str]] = None, volume: float = 1.0):
        super().__init__()
        self.clips: Dict[str, str] = clips if clips is not None else {}
        self.volume: float = max(0.0, min(1.0, volume))
        self.current_playing: Optional[str] = None
        self._play_queue: List[Tuple[str, float]] = []
        self._sequence_timer: float = 0.0

    def add_clip(self, key: str, file_path: str):
        self.clips[key] = file_path

    def play(self, key: str):
        if key in self.clips:
            self._play_queue.append((key, 0.0))

    def play_sequence(self, keys: List[str], delay: float = 0.0):
        for i, key in enumerate(keys):
            if key in self.clips:
                sound_delay = i * delay
                self._play_queue.append((key, sound_delay))

    def has_queued_sounds(self) -> bool:
        return len(self._play_queue) > 0

    def get_next_sound(self) -> Optional[str]:
        if not self._play_queue:
            return None

        key, delay = self._play_queue[0]
        if self._sequence_timer >= delay:
            self._play_queue.pop(0)
            self._sequence_timer = 0.0 
            return key

        return None

    def update_timer(self, dt: float):
        if self._play_queue:
            self._sequence_timer += dt
