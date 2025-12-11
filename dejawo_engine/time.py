class Time:
    time_scale: float = 1.0

    @classmethod
    def pause(cls):
        cls.time_scale = 0.0

    @classmethod
    def resume(cls):
        cls.time_scale = 1.0

    @classmethod
    def set_scale(cls, scale: float):
        cls.time_scale = max(0.0, scale)

    @classmethod
    def get_scaled_dt(cls, dt: float) -> float:
        return dt * cls.time_scale
