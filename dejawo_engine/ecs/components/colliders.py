from typing import List
from ..component import Component
from dejawo_engine.utils import Vec3


class BoxCollider(Component):
    def __init__(self, width: float = 1.0, height: float = 1.0, depth: float = 1.0, offset: Vec3 = None):
        super().__init__()
        self.width = width
        self.height = height
        self.depth = depth
        self.offset = offset if offset is not None else Vec3(0, 0, 0)
        self.is_trigger = False

    def __str__(self):
        return f"BoxCollider(size=({self.width}, {self.height}, {self.depth}))"


class CircleCollider(Component):
    def __init__(self, radius: float = 0.5, offset: Vec3 = None):
        super().__init__()
        self.radius = radius
        self.offset = offset if offset is not None else Vec3(0, 0, 0)
        self.is_trigger = False

    def __str__(self):
        return f"CircleCollider(radius={self.radius})"


class ConvexPolygonCollider(Component):
    def __init__(self, vertices: List[Vec3] = None, offset: Vec3 = None):
        super().__init__()
        self.vertices = vertices if vertices is not None else []
        self.offset = offset if offset is not None else Vec3(0, 0, 0)
        self.is_trigger = False

        if len(self.vertices) >= 3:
            self._validate_convex()

    def _validate_convex(self):
        if len(self.vertices) < 3:
            return

        sign = None
        n = len(self.vertices)

        for i in range(n):
            v1 = self.vertices[i]
            v2 = self.vertices[(i + 1) % n]
            v3 = self.vertices[(i + 2) % n]

            edge1 = v2 - v1
            edge2 = v3 - v2
            cross = edge1.x * edge2.y - edge1.y * edge2.x

            if abs(cross) > 1e-6:
                if sign is None:
                    sign = cross > 0
                elif (cross > 0) != sign:
                    raise ValueError("Polygon vertices must form a convex shape. Ensure vertices are in counter-clockwise order.")

    def get_world_vertices(self, transform) -> List[Vec3]:
        import math

        if not self.vertices:
            return []

        world_pos = transform.world_position
        world_scale = transform.world_scale

        angle_degrees = transform.rotation.z
        angle_radians = math.radians(angle_degrees)
        cos_angle = math.cos(angle_radians)
        sin_angle = math.sin(angle_radians)

        min_x = min(v.x for v in self.vertices)
        max_x = max(v.x for v in self.vertices)
        min_y = min(v.y for v in self.vertices)
        max_y = max(v.y for v in self.vertices)
        center_x = (min_x + max_x) / 2
        center_y = (min_y + max_y) / 2

        scaled_center_x = center_x * world_scale.x
        scaled_center_y = center_y * world_scale.y

        scaled_offset_x = self.offset.x * world_scale.x
        scaled_offset_y = self.offset.y * world_scale.y
        rotated_offset_x = scaled_offset_x * cos_angle - scaled_offset_y * sin_angle
        rotated_offset_y = scaled_offset_x * sin_angle + scaled_offset_y * cos_angle

        transformed_vertices = []
        for vertex in self.vertices:
            rel_x = vertex.x - center_x
            rel_y = vertex.y - center_y

            scaled_rel_x = rel_x * world_scale.x
            scaled_rel_y = rel_y * world_scale.y

            rotated_rel_x = scaled_rel_x * cos_angle - scaled_rel_y * sin_angle
            rotated_rel_y = scaled_rel_x * sin_angle + scaled_rel_y * cos_angle

            world_x = world_pos.x + rotated_offset_x + scaled_center_x + rotated_rel_x
            world_y = world_pos.y + rotated_offset_y + scaled_center_y + rotated_rel_y

            transformed_vertices.append(Vec3(world_x, world_y, vertex.z))

        return transformed_vertices

    def get_edges(self) -> List[Vec3]:
        edges = []
        n = len(self.vertices)
        for i in range(n):
            v1 = self.vertices[i]
            v2 = self.vertices[(i + 1) % n]
            edges.append(v2 - v1)
        return edges

    def get_normals(self) -> List[Vec3]:
        edges = self.get_edges()
        normals = []
        for edge in edges:
            normal = Vec3(-edge.y, edge.x, 0)
            length = (normal.x ** 2 + normal.y ** 2) ** 0.5
            if length > 1e-6:
                normal = normal / length
            normals.append(normal)
        return normals

    @staticmethod
    def create_box(width: float, height: float, centered: bool = True) -> 'ConvexPolygonCollider':
        if centered:
            vertices = [
                Vec3(-width / 2, -height / 2, 0),
                Vec3(width / 2, -height / 2, 0),
                Vec3(width / 2, height / 2, 0),
                Vec3(-width / 2, height / 2, 0)
            ]
        else:
            vertices = [
                Vec3(0, 0, 0),
                Vec3(width, 0, 0),
                Vec3(width, height, 0),
                Vec3(0, height, 0)
            ]
        return ConvexPolygonCollider(vertices=vertices)

    @staticmethod
    def create_triangle(base: float, height: float, centered: bool = True) -> 'ConvexPolygonCollider':
        if centered:
            vertices = [
                Vec3(0, -height / 3, 0),
                Vec3(base / 2, height * 2 / 3, 0),
                Vec3(-base / 2, height * 2 / 3, 0)
            ]
        else:
            vertices = [
                Vec3(base / 2, 0, 0),
                Vec3(base, height, 0),
                Vec3(0, height, 0)
            ]
        return ConvexPolygonCollider(vertices=vertices)

    def __str__(self):
        return f"ConvexPolygonCollider(vertices={len(self.vertices)})"
