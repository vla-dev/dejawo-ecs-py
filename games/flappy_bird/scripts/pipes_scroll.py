import random
from dejawo_engine.ecs import Sprite, Transform, ScriptComponent, AudioSource

SCROLL_SPEED = 120
GAP_SIZE = 150
MIN_Y_POSITION = 100
MAX_Y_POSITION = 400

class PipesScroll(ScriptComponent):
    def on_start(self):
        self.transform = self.entity.get_component(Transform)
        self.sprite = self.entity.get_component(Sprite)

        # Store initial position for reset
        self.initial_x = self.transform.position.x
        self.initial_y = self.transform.position.y

        # Track if the bird has scored by passing this pipe
        self.scored = False

    def on_update(self, dt):
        # Scroll left
        self.transform.position.x -= SCROLL_SPEED * dt

        # Check for scoring (only for lower pipes to avoid double-counting)
        if not self.scored and "Lower" in self.entity.name:
            # Find the bird
            world = self.entity.world
            birds = world.get_entities_by_tag("player")

            if birds:
                bird = birds[0]
                bird_transform = bird.get_component(Transform)

                # Check if bird has passed the right edge of the pipe
                if bird_transform and bird_transform.position.x > self.transform.position.x + self.sprite.width:
                    self.scored = True

                    # Play point sound and increment score
                    bird_audio = bird.get_component(AudioSource)
                    if bird_audio:
                        bird_audio.play("point")

                    # Increment score via GameManager
                    from .game_manager import GameManager
                    if GameManager.instance:
                        GameManager.instance.add_score()

        # When pipe goes completely off screen to the left, wrap it to the right
        if self.transform.position.x + self.sprite.width < 0:
            # Find all pipe tiles with the same tag
            world = self.entity.world
            pipe_tiles = world.get_entities_by_tag("pipe-tile")

            # Extract pair index from entity name (e.g., "Pipe-Upper-0" -> "0")
            entity_name = self.entity.name
            pair_index = entity_name.split("-")[-1]
            is_upper = "Upper" in entity_name

            # Find the other pipe in this pair
            other_pipe_name = f"Pipe-{'Lower' if is_upper else 'Upper'}-{pair_index}"
            other_pipe = None
            for tile in pipe_tiles:
                if tile.name == other_pipe_name:
                    other_pipe = tile
                    break

            # Find the rightmost pipe position
            rightmost_x = max(
                tile.get_component(Transform).position.x
                for tile in pipe_tiles
            )

            # Generate new random Y position for the gap
            gap_center_y = random.randint(MIN_Y_POSITION, MAX_Y_POSITION)

            # Calculate new positions
            new_x = rightmost_x + self.sprite.width + 200

            if is_upper:
                # Upper pipe
                new_y = gap_center_y - GAP_SIZE / 2 - self.sprite.height
                self.transform.position.x = new_x
                self.transform.position.y = new_y

                # Move the lower pipe in the pair
                if other_pipe:
                    other_transform = other_pipe.get_component(Transform)
                    other_transform.position.x = new_x
                    other_transform.position.y = gap_center_y + GAP_SIZE / 2
            else:
                # Lower pipe
                new_y = gap_center_y + GAP_SIZE / 2
                self.transform.position.x = new_x
                self.transform.position.y = new_y

                # Move the upper pipe in the pair
                if other_pipe:
                    other_transform = other_pipe.get_component(Transform)
                    other_sprite = other_pipe.get_component(Sprite)
                    other_transform.position.x = new_x
                    other_transform.position.y = gap_center_y - GAP_SIZE / 2 - other_sprite.height

            # Reset scored flag when wrapping (for both pipes in the pair)
            self.scored = False
            if other_pipe:
                other_pipe_scroll = other_pipe.get_component(PipesScroll)
                if other_pipe_scroll:
                    other_pipe_scroll.scored = False

    def reset(self):
        """Reset the pipe to its initial position."""
        self.transform.position.x = self.initial_x
        self.transform.position.y = self.initial_y

        # Reset scored flag
        self.scored = False
