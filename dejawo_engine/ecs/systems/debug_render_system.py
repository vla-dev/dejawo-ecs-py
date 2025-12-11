from dejawo_engine.ecs import BoxCollider, CircleCollider, ConvexPolygonCollider, DebugGizmo, System, Transform


class DebugRenderSystem(System):
    def __init__(self, renderer, enabled: bool = True):
        super().__init__()
        self.renderer = renderer
        self.enabled = enabled

    def update(self, dt: float):
        if not self.enabled or not self.world:
            return

        for entity in self.world.entities:
            if not entity.enabled:
                continue

            debug_gizmo = entity.get_component(DebugGizmo)
            if not debug_gizmo or not debug_gizmo.enabled:
                continue

            transform = entity.get_component(Transform)
            if not transform:
                continue

            polygon_collider = entity.get_component(ConvexPolygonCollider)
            if polygon_collider:
                self._draw_polygon_collider(transform, polygon_collider, debug_gizmo)
                continue

            box_collider = entity.get_component(BoxCollider)
            if box_collider:
                self._draw_box_collider(transform, box_collider, debug_gizmo)
                continue

            circle_collider = entity.get_component(CircleCollider)
            if circle_collider:
                self._draw_circle_collider(transform, circle_collider, debug_gizmo)

    def _draw_box_collider(self, transform: Transform, collider: BoxCollider, debug_gizmo: DebugGizmo):
        r, g, b, a = debug_gizmo.color
        self.renderer.set_draw_color(r, g, b, a)

        world_pos = transform.world_position
        world_scale = transform.world_scale

        x = int(world_pos.x + (collider.offset.x * world_scale.x))
        y = int(world_pos.y + (collider.offset.y * world_scale.y))
        w = int(collider.width * world_scale.x)
        h = int(collider.height * world_scale.y)

        self.renderer.draw_rect(x, y, w, h)

    def _draw_circle_collider(self, transform: Transform, collider: CircleCollider, debug_gizmo: DebugGizmo):
        r, g, b, a = debug_gizmo.color
        self.renderer.set_draw_color(r, g, b, a)

        world_pos = transform.world_position
        world_scale = transform.world_scale

        cx = int(world_pos.x + (collider.offset.x * world_scale.x))
        cy = int(world_pos.y + (collider.offset.y * world_scale.y))
        radius = int(collider.radius * ((world_scale.x + world_scale.y) / 2))

        self.renderer.draw_circle(cx, cy, radius)

    def _draw_polygon_collider(self, transform: Transform, collider: ConvexPolygonCollider, debug_gizmo: DebugGizmo):
        r, g, b, a = debug_gizmo.color
        self.renderer.set_draw_color(r, g, b, a)
        vertices = collider.get_world_vertices(transform)

        n = len(vertices)
        for i in range(n):
            v1 = vertices[i]
            v2 = vertices[(i + 1) % n]

            x1 = int(v1.x)
            y1 = int(v1.y)
            x2 = int(v2.x)
            y2 = int(v2.y)

            self.renderer.draw_line(x1, y1, x2, y2)
