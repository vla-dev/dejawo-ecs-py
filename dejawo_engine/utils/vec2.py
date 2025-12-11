import math
from typing import Union


class Vec2:
    def __init__(self, x: float = 0, y: float = 0):
        self.x = x
        self.y = y

    def set(self, x=None, y=None):
        if x is not None: self.x = x
        if y is not None: self.y = y
        return self

    def copy(self):
        return Vec2(self.x, self.y)

    def __add__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            return Vec2(self.x + other.x, self.y + other.y)
        return Vec2(self.x + other, self.y + other)

    def __radd__(self, other: Union['Vec2', float]):
        return self.__add__(other)

    def __iadd__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            self.x += other.x
            self.y += other.y
        else:
            self.x += other
            self.y += other
        return self

    def __sub__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            return Vec2(self.x - other.x, self.y - other.y)
        return Vec2(self.x - other, self.y - other)

    def __rsub__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            return Vec2(other.x - self.x, other.y - self.y)
        return Vec2(other - self.x, other - self.y)

    def __isub__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            self.x -= other.x
            self.y -= other.y
        else:
            self.x -= other
            self.y -= other
        return self

    def __mul__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            return Vec2(self.x * other.x, self.y * other.y)
        return Vec2(self.x * other, self.y * other)

    def __rmul__(self, other: Union['Vec2', float]):
        return self.__mul__(other)

    def __imul__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            self.x *= other.x
            self.y *= other.y
        else:
            self.x *= other
            self.y *= other
        return self

    def __truediv__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            return Vec2(self.x / other.x, self.y / other.y)
        return Vec2(self.x / other, self.y / other)

    def __rtruediv__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            return Vec2(other.x / self.x, other.y / self.y)
        return Vec2(other / self.x, other / self.y)

    def __itruediv__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            self.x /= other.x
            self.y /= other.y
        else:
            self.x /= other
            self.y /= other
        return self

    def __floordiv__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            return Vec2(self.x // other.x, self.y // other.y)
        return Vec2(self.x // other, self.y // other)

    def __ifloordiv__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            self.x //= other.x
            self.y //= other.y
        else:
            self.x //= other
            self.y //= other
        return self

    def __mod__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            return Vec2(self.x % other.x, self.y % other.y)
        return Vec2(self.x % other, self.y % other)

    def __imod__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            self.x %= other.x
            self.y %= other.y
        else:
            self.x %= other
            self.y %= other
        return self

    def __pow__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            return Vec2(self.x ** other.x, self.y ** other.y)
        return Vec2(self.x ** other, self.y ** other)

    def __ipow__(self, other: Union['Vec2', float]):
        if isinstance(other, Vec2):
            self.x **= other.x
            self.y **= other.y
        else:
            self.x **= other
            self.y **= other
        return self

    def __neg__(self):
        return Vec2(-self.x, -self.y)

    def __pos__(self):
        return Vec2(self.x, self.y)

    def __abs__(self):
        return Vec2(abs(self.x), abs(self.y))

    def __eq__(self, other):
        if not isinstance(other, Vec2):
            return False
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return not self.__eq__(other)

    def __getitem__(self, index: int):
        if index == 0:
            return self.x
        elif index == 1:
            return self.y
        else:
            raise IndexError("Vec2 index out of range (0-1)")

    def __setitem__(self, index: int, value: float):
        if index == 0:
            self.x = value
        elif index == 1:
            self.y = value
        else:
            raise IndexError("Vec2 index out of range (0-1)")

    def __len__(self):
        return 2

    def __iter__(self):
        yield self.x
        yield self.y

    def dot(self, other: 'Vec2') -> float:
        return self.x * other.x + self.y * other.y

    def cross(self, other: 'Vec2') -> float:
        return self.x * other.y - self.y * other.x

    def magnitude(self) -> float:
        return math.sqrt(self.x * self.x + self.y * self.y)

    def magnitude_squared(self) -> float:
        return self.x * self.x + self.y * self.y

    def normalize(self) -> 'Vec2':
        mag = self.magnitude()
        if mag == 0:
            return Vec2(0, 0)
        return Vec2(self.x / mag, self.y / mag)

    def normalize_self(self):
        mag = self.magnitude()
        if mag != 0:
            self.x /= mag
            self.y /= mag
        return self

    def distance(self, other: 'Vec2') -> float:
        dx = self.x - other.x
        dy = self.y - other.y
        return math.sqrt(dx * dx + dy * dy)

    def distance_squared(self, other: 'Vec2') -> float:
        dx = self.x - other.x
        dy = self.y - other.y
        return dx * dx + dy * dy

    def lerp(self, other: 'Vec2', t: float) -> 'Vec2':
        return Vec2(
            self.x + (other.x - self.x) * t,
            self.y + (other.y - self.y) * t
        )

    def clamp(self, min_val: float, max_val: float) -> 'Vec2':
        return Vec2(
            max(min_val, min(max_val, self.x)),
            max(min_val, min(max_val, self.y))
        )

    def clamp_self(self, min_val: float, max_val: float):
        self.x = max(min_val, min(max_val, self.x))
        self.y = max(min_val, min(max_val, self.y))
        return self

    def reflect(self, normal: 'Vec2') -> 'Vec2':
        dot_product = self.dot(normal)
        return self - normal * (2 * dot_product)

    def project(self, other: 'Vec2') -> 'Vec2':
        dot_product = self.dot(other)
        other_mag_sq = other.magnitude_squared()
        if other_mag_sq == 0:
            return Vec2(0, 0)
        return other * (dot_product / other_mag_sq)

    def angle_to(self, other: 'Vec2') -> float:
        dot_product = self.dot(other)
        mag_product = self.magnitude() * other.magnitude()
        if mag_product == 0:
            return 0
        return math.acos(max(-1, min(1, dot_product / mag_product)))

    def angle(self) -> float:
        return math.atan2(self.y, self.x)

    def rotate(self, angle: float) -> 'Vec2':
        cos_a = math.cos(angle)
        sin_a = math.sin(angle)
        return Vec2(
            self.x * cos_a - self.y * sin_a,
            self.x * sin_a + self.y * cos_a
        )

    def rotate_self(self, angle: float):
        cos_a = math.cos(angle)
        sin_a = math.sin(angle)
        new_x = self.x * cos_a - self.y * sin_a
        new_y = self.x * sin_a + self.y * cos_a
        self.x = new_x
        self.y = new_y
        return self

    def perpendicular(self) -> 'Vec2':
        return Vec2(-self.y, self.x)

    def is_zero(self, tolerance: float = 1e-10) -> bool:
        return abs(self.x) < tolerance and abs(self.y) < tolerance

    def is_normalized(self, tolerance: float = 1e-6) -> bool:
        return abs(self.magnitude_squared() - 1.0) < tolerance

    def to_tuple(self) -> tuple:
        return (self.x, self.y)

    def to_list(self) -> list:
        return [self.x, self.y]

    def __str__(self):
        return f"Vector2(x={self.x}, y={self.y})"

    def __repr__(self):
        return f"Vec2({self.x}, {self.y})"

    @staticmethod
    def zero():
        return Vec2(0, 0)

    @staticmethod
    def one():
        return Vec2(1, 1)

    @staticmethod
    def unit_x():
        return Vec2(1, 0)

    @staticmethod
    def unit_y():
        return Vec2(0, 1)

    @staticmethod
    def up():
        return Vec2(0, 1)

    @staticmethod
    def down():
        return Vec2(0, -1)

    @staticmethod
    def left():
        return Vec2(-1, 0)

    @staticmethod
    def right():
        return Vec2(1, 0)

    @staticmethod
    def from_tuple(t: tuple):
        return Vec2(t[0], t[1])

    @staticmethod
    def from_list(lst: list):
        return Vec2(lst[0], lst[1])

    @staticmethod
    def from_angle(angle: float, length: float = 1.0):
        return Vec2(math.cos(angle) * length, math.sin(angle) * length)
