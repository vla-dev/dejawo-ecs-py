from ..component import Component


class Lifetime(Component):
    def __init__(self, lifetime: float = 1.0):
        super().__init__()
        self.lifetime = lifetime
        self.elapsed = 0.0

    def is_expired(self) -> bool:
        return self.elapsed >= self.lifetime

    def __str__(self):
        return f"Lifetime(elapsed={self.elapsed}/{self.lifetime})"
