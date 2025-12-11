import math
from typing import Union


class Vec4:
    def __init__(self, x: float = 0, y: float = 0, z: float = 0, w: float = 0):
        self.x = x
        self.y = y
        self.z = z
        self.w = w

    def set(self, x=None, y=None, z=None, w=None):
        if x is not None: self.x = x
        if y is not None: self.y = y
        if z is not None: self.z = z
        if w is not None: self.w = w
        return self

    def copy(self):
        return Vec4(self.x, self.y, self.z, self.w)

    def __add__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            return Vec4(self.x + other.x, self.y + other.y, self.z + other.z, self.w + other.w)
        return Vec4(self.x + other, self.y + other, self.z + other, self.w + other)

    def __radd__(self, other: Union['Vec4', float]):
        return self.__add__(other)

    def __iadd__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            self.x += other.x
            self.y += other.y
            self.z += other.z
            self.w += other.w
        else:
            self.x += other
            self.y += other
            self.z += other
            self.w += other
        return self

    def __sub__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            return Vec4(self.x - other.x, self.y - other.y, self.z - other.z, self.w - other.w)
        return Vec4(self.x - other, self.y - other, self.z - other, self.w - other)

    def __rsub__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            return Vec4(other.x - self.x, other.y - self.y, other.z - self.z, other.w - self.w)
        return Vec4(other - self.x, other - self.y, other - self.z, other - self.w)

    def __isub__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            self.x -= other.x
            self.y -= other.y
            self.z -= other.z
            self.w -= other.w
        else:
            self.x -= other
            self.y -= other
            self.z -= other
            self.w -= other
        return self

    def __mul__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            return Vec4(self.x * other.x, self.y * other.y, self.z * other.z, self.w * other.w)
        return Vec4(self.x * other, self.y * other, self.z * other, self.w * other)

    def __rmul__(self, other: Union['Vec4', float]):
        return self.__mul__(other)

    def __imul__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            self.x *= other.x
            self.y *= other.y
            self.z *= other.z
            self.w *= other.w
        else:
            self.x *= other
            self.y *= other
            self.z *= other
            self.w *= other
        return self

    def __truediv__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            return Vec4(self.x / other.x, self.y / other.y, self.z / other.z, self.w / other.w)
        return Vec4(self.x / other, self.y / other, self.z / other, self.w / other)

    def __rtruediv__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            return Vec4(other.x / self.x, other.y / self.y, other.z / self.z, other.w / self.w)
        return Vec4(other / self.x, other / self.y, other / self.z, other / self.w)

    def __itruediv__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            self.x /= other.x
            self.y /= other.y
            self.z /= other.z
            self.w /= other.w
        else:
            self.x /= other
            self.y /= other
            self.z /= other
            self.w /= other
        return self

    def __floordiv__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            return Vec4(self.x // other.x, self.y // other.y, self.z // other.z, self.w // other.w)
        return Vec4(self.x // other, self.y // other, self.z // other, self.w // other)

    def __ifloordiv__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            self.x //= other.x
            self.y //= other.y
            self.z //= other.z
            self.w //= other.w
        else:
            self.x //= other
            self.y //= other
            self.z //= other
            self.w //= other
        return self

    def __mod__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            return Vec4(self.x % other.x, self.y % other.y, self.z % other.z, self.w % other.w)
        return Vec4(self.x % other, self.y % other, self.z % other, self.w % other)

    def __imod__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            self.x %= other.x
            self.y %= other.y
            self.z %= other.z
            self.w %= other.w
        else:
            self.x %= other
            self.y %= other
            self.z %= other
            self.w %= other
        return self

    def __pow__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            return Vec4(self.x ** other.x, self.y ** other.y, self.z ** other.z, self.w ** other.w)
        return Vec4(self.x ** other, self.y ** other, self.z ** other, self.w ** other)

    def __ipow__(self, other: Union['Vec4', float]):
        if isinstance(other, Vec4):
            self.x **= other.x
            self.y **= other.y
            self.z **= other.z
            self.w **= other.w
        else:
            self.x **= other
            self.y **= other
            self.z **= other
            self.w **= other
        return self

    def __neg__(self):
        return Vec4(-self.x, -self.y, -self.z, -self.w)

    def __pos__(self):
        return Vec4(self.x, self.y, self.z, self.w)

    def __abs__(self):
        return Vec4(abs(self.x), abs(self.y), abs(self.z), abs(self.w))

    def __eq__(self, other):
        if not isinstance(other, Vec4):
            return False
        return self.x == other.x and self.y == other.y and self.z == other.z and self.w == other.w

    def __ne__(self, other):
        return not self.__eq__(other)

    def __getitem__(self, index: int):
        if index == 0:
            return self.x
        elif index == 1:
            return self.y
        elif index == 2:
            return self.z
        elif index == 3:
            return self.w
        else:
            raise IndexError("Vec4 index out of range (0-3)")

    def __setitem__(self, index: int, value: float):
        if index == 0:
            self.x = value
        elif index == 1:
            self.y = value
        elif index == 2:
            self.z = value
        elif index == 3:
            self.w = value
        else:
            raise IndexError("Vec4 index out of range (0-3)")

    def __len__(self):
        return 4

    def __iter__(self):
        yield self.x
        yield self.y
        yield self.z
        yield self.w

    def dot(self, other: 'Vec4') -> float:
        return self.x * other.x + self.y * other.y + self.z * other.z + self.w * other.w

    def magnitude(self) -> float:
        return math.sqrt(self.x * self.x + self.y * self.y + self.z * self.z + self.w * self.w)

    def magnitude_squared(self) -> float:
        return self.x * self.x + self.y * self.y + self.z * self.z + self.w * self.w

    def normalize(self) -> 'Vec4':
        mag = self.magnitude()
        if mag == 0:
            return Vec4(0, 0, 0, 0)
        return Vec4(self.x / mag, self.y / mag, self.z / mag, self.w / mag)

    def normalize_self(self):
        mag = self.magnitude()
        if mag != 0:
            self.x /= mag
            self.y /= mag
            self.z /= mag
            self.w /= mag
        return self

    def distance(self, other: 'Vec4') -> float:
        dx = self.x - other.x
        dy = self.y - other.y
        dz = self.z - other.z
        dw = self.w - other.w
        return math.sqrt(dx * dx + dy * dy + dz * dz + dw * dw)

    def distance_squared(self, other: 'Vec4') -> float:
        dx = self.x - other.x
        dy = self.y - other.y
        dz = self.z - other.z
        dw = self.w - other.w
        return dx * dx + dy * dy + dz * dz + dw * dw

    def lerp(self, other: 'Vec4', t: float) -> 'Vec4':
        return Vec4(
            self.x + (other.x - self.x) * t,
            self.y + (other.y - self.y) * t,
            self.z + (other.z - self.z) * t,
            self.w + (other.w - self.w) * t
        )

    def clamp(self, min_val: float, max_val: float) -> 'Vec4':
        return Vec4(
            max(min_val, min(max_val, self.x)),
            max(min_val, min(max_val, self.y)),
            max(min_val, min(max_val, self.z)),
            max(min_val, min(max_val, self.w))
        )

    def clamp_self(self, min_val: float, max_val: float):
        self.x = max(min_val, min(max_val, self.x))
        self.y = max(min_val, min(max_val, self.y))
        self.z = max(min_val, min(max_val, self.z))
        self.w = max(min_val, min(max_val, self.w))
        return self

    def reflect(self, normal: 'Vec4') -> 'Vec4':
        dot_product = self.dot(normal)
        return self - normal * (2 * dot_product)

    def project(self, other: 'Vec4') -> 'Vec4':
        dot_product = self.dot(other)
        other_mag_sq = other.magnitude_squared()
        if other_mag_sq == 0:
            return Vec4(0, 0, 0, 0)
        return other * (dot_product / other_mag_sq)

    def angle_to(self, other: 'Vec4') -> float:
        dot_product = self.dot(other)
        mag_product = self.magnitude() * other.magnitude()
        if mag_product == 0:
            return 0
        return math.acos(max(-1, min(1, dot_product / mag_product)))

    def is_zero(self, tolerance: float = 1e-10) -> bool:
        return (abs(self.x) < tolerance and abs(self.y) < tolerance and
                abs(self.z) < tolerance and abs(self.w) < tolerance)

    def is_normalized(self, tolerance: float = 1e-6) -> bool:
        return abs(self.magnitude_squared() - 1.0) < tolerance

    def to_tuple(self) -> tuple:
        return (self.x, self.y, self.z, self.w)

    def to_list(self) -> list:
        return [self.x, self.y, self.z, self.w]

    def __str__(self):
        return f"Vector4(x={self.x}, y={self.y}, z={self.z}, w={self.w})"

    def __repr__(self):
        return f"Vec4({self.x}, {self.y}, {self.z}, {self.w})"

    @staticmethod
    def zero():
        return Vec4(0, 0, 0, 0)

    @staticmethod
    def one():
        return Vec4(1, 1, 1, 1)

    @staticmethod
    def unit_x():
        return Vec4(1, 0, 0, 0)

    @staticmethod
    def unit_y():
        return Vec4(0, 1, 0, 0)

    @staticmethod
    def unit_z():
        return Vec4(0, 0, 1, 0)

    @staticmethod
    def unit_w():
        return Vec4(0, 0, 0, 1)

    @staticmethod
    def from_tuple(t: tuple):
        return Vec4(t[0], t[1], t[2], t[3])

    @staticmethod
    def from_list(lst: list):
        return Vec4(lst[0], lst[1], lst[2], lst[3])
