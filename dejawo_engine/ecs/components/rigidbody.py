from ..component import Component


class Rigidbody(Component):
    def __init__(self, mass: float = 1.0, gravity_scale: float = 1.0, drag: float = 0.0,
                 bounciness: float = 0.0, friction: float = 0.0):
        super().__init__()
        self.mass = mass
        self.gravity_scale = gravity_scale
        self.drag = drag
        self.use_gravity = True
        self.is_kinematic = False
        self.bounciness = bounciness
        self.friction = friction
        self.use_collision = True
    
        self.lock_position_x = False
        self.lock_position_y = False
        self.lock_position_z = False
    
        self.lock_velocity_x = False
        self.lock_velocity_y = False
        self.lock_velocity_z = False

    def __str__(self):
        return f"Rigidbody(mass={self.mass}, gravity_scale={self.gravity_scale})"
