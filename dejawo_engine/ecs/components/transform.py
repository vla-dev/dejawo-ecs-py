from dejawo_engine.ecs import Component
from dejawo_engine.utils import Vec3, Vec4


class Transform(Component):
    def __init__(
        self,
        position: Vec3 = None,
        rotation: Vec4 = None,
        scale: Vec3 = None
    ):
        super().__init__()
        self.position = position if position is not None else Vec3(0, 0, 0)
        self.rotation = rotation if rotation is not None else Vec4(0, 0, 0, 1)
        self.scale = scale if scale is not None else Vec3(1, 1, 1)

    @property
    def world_position(self) -> Vec3:
        return self._calculate_world_position()

    @property
    def world_rotation(self) -> Vec4:
        return self._calculate_world_rotation()

    @property
    def world_scale(self) -> Vec3:
        return self._calculate_world_scale()

    def _calculate_world_position(self) -> Vec3:
        if not self.entity or not self.entity.parent:
            return Vec3(self.position.x, self.position.y, self.position.z)
        else:
            parent_transform = self.entity.parent.get_component(Transform)
            if parent_transform:
                parent_world_pos = parent_transform.world_position
                parent_world_scale = parent_transform.world_scale

                return Vec3(
                    parent_world_pos.x + (self.position.x * parent_world_scale.x),
                    parent_world_pos.y + (self.position.y * parent_world_scale.y),
                    parent_world_pos.z + (self.position.z * parent_world_scale.z)
                )
            else:
                return Vec3(self.position.x, self.position.y, self.position.z)

    def _calculate_world_rotation(self) -> Vec4:
        if not self.entity or not self.entity.parent:
            return Vec4(self.rotation.x, self.rotation.y, self.rotation.z, self.rotation.w)
        else:
            parent_transform = self.entity.parent.get_component(Transform)
            if parent_transform:
                return Vec4(self.rotation.x, self.rotation.y, self.rotation.z, self.rotation.w)
            else:
                return Vec4(self.rotation.x, self.rotation.y, self.rotation.z, self.rotation.w)

    def _calculate_world_scale(self) -> Vec3:
        if not self.entity or not self.entity.parent:
            return Vec3(self.scale.x, self.scale.y, self.scale.z)
        else:
            parent_transform = self.entity.parent.get_component(Transform)
            if parent_transform:
                parent_world_scale = parent_transform.world_scale
                
                return Vec3(
                    parent_world_scale.x * self.scale.x,
                    parent_world_scale.y * self.scale.y,
                    parent_world_scale.z * self.scale.z
                )
            else:
                return Vec3(self.scale.x, self.scale.y, self.scale.z)

    def __str__(self):
        return f"Transform(position={self.position}, rotation={self.rotation}, scale={self.scale})"

    def __repr__(self):
        return self.__str__()