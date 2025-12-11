import random
from dejawo_engine.ecs import AudioSource, ScriptComponent, Velocity, Transform, BoxCollider, CircleCollider
from dejawo_engine.screen import Screen
from dejawo_engine.utils import Vec3


class BallController(ScriptComponent):
    """
    Controls ball movement and collision detection.

    The ball bounces off paddles and top/bottom walls.
    When the ball goes off screen left or right, the opposing player scores.
    """

    def __init__(self):
        super().__init__()
        self.velocity_component = None
        self.transform = None
        self.collider = None
        self.initial_position = None
        self.ball_speed = 400.0
        self.max_bounce_angle = 60.0  # Maximum bounce angle in degrees

    def on_start(self):
        """Initialize the ball controller."""
        self.velocity_component = self.entity.get_component(Velocity)
        self.transform = self.entity.get_component(Transform)
        self.collider = self.entity.get_component(CircleCollider)
        self.audio_source = self.entity.get_component(AudioSource)

        # Store initial position for reset
        if self.transform:
            self.initial_position = self.transform.position.copy()

    def on_update(self, dt: float):
        """Update ball movement and handle collisions."""
        if not self.transform or not self.velocity_component:
            return

        # Get game manager to check state
        from .game_manager import GameManager
        game_manager = GameManager.instance

        if not game_manager:
            return

        # Only move ball during PLAYING state
        if not game_manager.is_playing():
            return

        # Check for collisions with top and bottom walls
        ball_radius = self.collider.radius if self.collider else 10
        ball_center_y = self.transform.position.y + self.collider.offset.y

        if ball_center_y - ball_radius <= 0:
            self.transform.position.y = ball_radius - self.collider.offset.y
            self.velocity_component.velocity.y *= -1  # Bounce off top wall

        if ball_center_y + ball_radius >= Screen.height:
            self.transform.position.y = Screen.height - ball_radius - self.collider.offset.y
            self.velocity_component.velocity.y *= -1  # Bounce off bottom wall

        # Check for collisions with paddles
        self._check_paddle_collision()

        # Check if ball went off screen (scoring)
        ball_radius = self.collider.radius if self.collider else 10
        ball_center_x = self.transform.position.x + self.collider.offset.x

        if ball_center_x - ball_radius < 0:
            # Right player scores
            game_manager.add_score_right()
            self.reset()
        elif ball_center_x + ball_radius > Screen.width:
            # Left player scores
            game_manager.add_score_left()
            self.reset()

    def _check_paddle_collision(self):
        """Check for collision with paddles."""
        if not self.transform or not self.collider:
            return

        # Get all paddles
        left_paddles = self.entity.world.get_entities_by_tag("left_paddle")
        right_paddles = self.entity.world.get_entities_by_tag("right_paddle")

        all_paddles = left_paddles + right_paddles

        for paddle in all_paddles:
            paddle_transform = paddle.get_component(Transform)
            paddle_collider = paddle.get_component(BoxCollider)

            if not paddle_transform or not paddle_collider:
                continue

            # Check if ball overlaps with paddle
            if self._check_collision(paddle_transform, paddle_collider):
                if self.audio_source:
                    self.audio_source.play("hit")

                # Calculate bounce angle based on where ball hit paddle
                paddle_center_y = paddle_transform.position.y + paddle_collider.height / 2
                ball_center_y = self.transform.position.y + self.collider.offset.y

                relative_intersect_y = paddle_center_y - ball_center_y
                normalized_intersect = relative_intersect_y / (paddle_collider.height / 2)

                # Calculate bounce angle (in radians)
                import math
                bounce_angle = normalized_intersect * math.radians(self.max_bounce_angle)

                # Determine direction based on which paddle was hit
                if paddle in left_paddles:
                    # Ball hit left paddle, bounce right
                    self.velocity_component.velocity.x = self.ball_speed * math.cos(bounce_angle)
                else:
                    # Ball hit right paddle, bounce left
                    self.velocity_component.velocity.x = -self.ball_speed * math.cos(bounce_angle)

                self.velocity_component.velocity.y = -self.ball_speed * math.sin(bounce_angle)

                # Move ball out of paddle to prevent multiple collisions
                if paddle in left_paddles:
                    self.transform.position.x = paddle_transform.position.x + paddle_collider.width + self.collider.radius + 1 - self.collider.offset.x
                else:
                    self.transform.position.x = paddle_transform.position.x - self.collider.radius - 1 - self.collider.offset.x

    def _check_collision(self, paddle_transform: Transform, paddle_collider) -> bool:
        """Check if ball (circle) collides with a paddle (box) using circle-rect collision detection."""
        import math

        # Ball (circle) properties - center point (accounting for offset)
        ball_center_x = self.transform.position.x + self.collider.offset.x
        ball_center_y = self.transform.position.y + self.collider.offset.y
        ball_radius = self.collider.radius

        # Paddle (box) properties
        paddle_x = paddle_transform.position.x
        paddle_y = paddle_transform.position.y
        paddle_width = paddle_collider.width
        paddle_height = paddle_collider.height

        # Find the closest point on the rectangle to the circle center
        closest_x = max(paddle_x, min(ball_center_x, paddle_x + paddle_width))
        closest_y = max(paddle_y, min(ball_center_y, paddle_y + paddle_height))

        # Calculate distance from circle center to closest point
        distance_x = ball_center_x - closest_x
        distance_y = ball_center_y - closest_y
        distance_squared = distance_x * distance_x + distance_y * distance_y

        # Collision if distance is less than radius
        return distance_squared < (ball_radius * ball_radius)

    def launch_ball(self):
        """Launch the ball in a random direction."""
        if not self.velocity_component:
            return

        # Random direction (left or right)
        direction = random.choice([-1, 1])

        # Random angle between -30 and 30 degrees
        import math
        angle = math.radians(random.uniform(-30, 30))

        self.velocity_component.velocity.x = direction * self.ball_speed * math.cos(angle)
        self.velocity_component.velocity.y = self.ball_speed * math.sin(angle)

    def reset(self):
        """Reset ball to center position."""

        if self.audio_source:
                    self.audio_source.play("die")

        if self.transform and self.initial_position:
            self.transform.position = self.initial_position.copy()
        if self.velocity_component:
            self.velocity_component.velocity = Vec3(0, 0, 0)
