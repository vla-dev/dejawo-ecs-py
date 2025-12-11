from dejawo_engine.ecs import Sprite, SpriteAtlas, SpriteRenderMode, System, Transform


class RenderSystem(System):
    def __init__(self, renderer):
        super().__init__()
        self.set_required_components(Transform, Sprite)
        self.renderer = renderer

    def update(self, dt: float):
        entities_to_render = []
        if self.world:
            for entity in self.world.entities:
                if entity.enabled and entity.has_components(Transform, Sprite):
                    entities_to_render.append(entity)

        entities_to_render.sort(key=lambda e: e.get_component(Sprite).z_order)

        for entity in entities_to_render:
            transform = entity.get_component(Transform)
            sprite = entity.get_component(Sprite)

            if not sprite.visible:
                continue

            sprite_atlas = entity.get_component(SpriteAtlas)
            if sprite_atlas:
                self._draw_sprite_atlas(transform, sprite, sprite_atlas)
            else:
                self._draw_sprite(transform, sprite)

    def _draw_sprite(self, transform: Transform, sprite: Sprite):
        r, g, b, a = sprite.color
        self.renderer.set_draw_color(r, g, b, a)

        world_pos = transform.world_position
        x = int(world_pos.x)
        y = int(world_pos.y)
        w = sprite.width
        h = sprite.height

        texture_path = getattr(sprite, 'texture_path')

        if(texture_path):
            rotation = transform.rotation.z
            return self.renderer.draw_texture(texture_path, x, y, w, h, rotation)

        render_mode = getattr(sprite, 'render_mode', SpriteRenderMode.FILLED_RECT)

        if render_mode == SpriteRenderMode.FILLED_RECT:
            self.renderer.draw_filled_rect(x, y, w, h)
        elif render_mode == SpriteRenderMode.OUTLINED_RECT:
            self.renderer.draw_rect(x, y, w, h)
        elif render_mode == SpriteRenderMode.CIRCLE:
            radius = min(w, h) // 2
            cx = x + w // 2
            cy = y + h // 2
            self.renderer.draw_circle(cx, cy, radius)
        elif render_mode == SpriteRenderMode.FILLED_CIRCLE:
            radius = min(w, h) // 2
            cx = x + w // 2
            cy = y + h // 2
            self.renderer.draw_filled_circle(cx, cy, radius)

    def _draw_sprite_atlas(self, transform: Transform, sprite: Sprite, sprite_atlas: SpriteAtlas):
        frame = sprite_atlas.get_current_frame()
        if not frame:
            return

        world_pos = transform.world_position
        x = int(world_pos.x)
        y = int(world_pos.y)
        w = sprite.width
        h = sprite.height

        rotation = transform.rotation.z
        self.renderer.draw_texture_region(
            sprite_atlas.texture_path,
            frame.x, frame.y, frame.width, frame.height,
            x, y, w, h,
            sprite.flip_x, sprite.flip_y,
            rotation
        )
