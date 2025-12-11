from ..component import Component


class Animation(Component):
    def __init__(self, frame_duration: float = 0.1, loop: bool = True,
                 frame_sequence: list[int] = None, playing: bool = True):

        super().__init__()
        self.frame_duration = frame_duration
        self.loop = loop
        self.frame_sequence = frame_sequence if frame_sequence is not None else []
        self.playing = playing

        self.current_sequence_index = 0
        self.time_accumulator = 0.0
        self.finished = False

    def play(self):
        self.playing = True
        self.finished = False

    def pause(self):
        self.playing = False

    def stop(self):
        self.playing = False
        self.current_sequence_index = 0
        self.time_accumulator = 0.0
        self.finished = False

    def reset(self):
        self.current_sequence_index = 0
        self.time_accumulator = 0.0
        self.finished = False

    def get_current_frame_index(self) -> int:
        if not self.frame_sequence:
            return 0
        return self.frame_sequence[self.current_sequence_index]

    def __str__(self):
        status = "playing" if self.playing else "paused"
        return f"Animation(duration={self.frame_duration}, loop={self.loop}, {status})"
