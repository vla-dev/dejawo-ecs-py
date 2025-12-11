from dejawo_engine.ecs import (
    Collision, 
    Velocity, 
    InputSystem, 
    Transform, 
    ScriptComponent, 
    AudioSource
)
from .game_manager import GameManager

JUMP_FORCE = -310 
JUMP_ROTATION = -25 
MAX_FALL_ROTATION = 90 
ROTATION_SPEED = 3.0 

class BirdController(ScriptComponent):
    def __init__(self):
        super().__init__()

    def on_start(self):
        self.dead = False
        self.input_system = self.entity.world.get_system(InputSystem)
        self.transform = self.entity.get_component(Transform)
        self.velocity = self.entity.get_component(Velocity)
        self.audio_source = self.entity.get_component(AudioSource)

        # Store initial position for reset
        self.initial_position = self.transform.position.copy()

        self.velocity.velocity.y = JUMP_FORCE

    def reset(self):
        """Reset the bird to its initial state."""
        self.dead = False
        if self.transform:
            self.transform.position = self.initial_position.copy()
            self.transform.rotation.z = 0
        if self.velocity:
            self.velocity.velocity.y = JUMP_FORCE
            self.velocity.velocity.x = 0

    def on_update(self, dt):
        if not self.input_system:
            return

        if not self.velocity or not self.transform:
            return

        game_manager = GameManager.instance
        if not game_manager or not game_manager.is_playing():
            return

        if not self.dead and self.input_system.is_key_just_pressed("space"):
            self.velocity.velocity.y = JUMP_FORCE
            self.transform.rotation.z = JUMP_ROTATION

            if self.audio_source:
                self.audio_source.play("jump")

        target_rotation = self.velocity.velocity.y * ROTATION_SPEED / 10.0
        target_rotation = max(-30, min(MAX_FALL_ROTATION, target_rotation))
        self.transform.rotation.z += (target_rotation - self.transform.rotation.z) * dt * 5.0

    def on_collision_enter(self, collision: Collision):
        if not self.dead and self.audio_source and collision.magnitude > 0.05:
            self.audio_source.play_sequence(["hit", "die"], delay=0.2)
            self.dead = True

            # Trigger game over
            if GameManager.instance:
                GameManager.instance.trigger_game_over()