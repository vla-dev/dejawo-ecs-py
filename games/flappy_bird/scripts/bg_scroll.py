from dejawo_engine.ecs import Sprite, Transform, ScriptComponent

SCROLL_SPEED = 60

class BgScroll(ScriptComponent):
    def __init__(self, element_tag, speed = SCROLL_SPEED):
        super().__init__()
        self.element_tag = element_tag
        self.speed = speed

    def on_update(self, dt):
        transform = self.entity.get_component(Transform)
        sprite = self.entity.get_component(Sprite)

        # Scroll left
        transform.position.x -= self.speed * dt

        # When tile goes completely off screen to the left, wrap it to the right
        if transform.position.x + sprite.width < 0:
            # Find all background tiles with the same tag
            world = self.entity.world
            bg_tiles = world.get_entities_by_tag(self.element_tag)

            # Find the rightmost tile position
            rightmost_x = max(
                tile.get_component(Transform).position.x
                for tile in bg_tiles
            )

            # Position this tile to the right of the rightmost tile
            transform.position.x = rightmost_x + sprite.width - 1


