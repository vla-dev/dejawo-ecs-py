from typing import Optional

class Renderer:
    def __init__(self, window, Pipeline, vsync=True):
        self.window = window
        self.pipeline = Pipeline(window, vsync=vsync)
        self.clear_color = 0x000000

    def set_clear_color(self, color: Optional["int"] = 0x000000):
        self.clear_color = color
        self.pipeline.set_clear_color(color)

    def set_draw_color(self, *colors):
        self.pipeline.set_draw_color(*colors)

    def draw_point(self, x: int, y: int):
        self.pipeline.draw_point(x, y)

    def draw_line(self, x1: int, y1: int, x2: int, y2: int):
        self.pipeline.draw_line(x1, y1, x2, y2)

    def draw_rect(self, x: int, y: int, width: int, height: int):
        self.pipeline.draw_rect(x, y, width, height)

    def draw_filled_rect(self, x: int, y: int, width: int, height: int):
        self.pipeline.draw_filled_rect(x, y, width, height)

    def draw_circle(self, cx: int, cy: int, radius: int):
        self.pipeline.draw_circle(cx, cy, radius)

    def draw_filled_circle(self, cx: int, cy: int, radius: int):
        self.pipeline.draw_filled_circle(cx, cy, radius)

    def draw_polygon(self, points: list):
        self.pipeline.draw_polygon(points)

    def draw_texture(self, texture_path: str, x: int, y: int, width: int, height: int, rotation: float = 0.0):
        self.pipeline.draw_texture(texture_path, x, y, width, height, rotation)

    def draw_texture_region(self, texture_path: str, src_x: int, src_y: int, src_w: int, src_h: int,
                           dst_x: int, dst_y: int, dst_w: int, dst_h: int, flip_x: bool = False, flip_y: bool = False, rotation: float = 0.0):
        self.pipeline.draw_texture_region(texture_path, src_x, src_y, src_w, src_h, dst_x, dst_y, dst_w, dst_h, flip_x, flip_y, rotation)

    def update(self, on_update):
        self.pipeline.set_clear_color(self.clear_color)
        self.pipeline.update(on_update)

    def poll_events(self):
        return self.pipeline.poll_events()

    def dispose(self):
        self.pipeline.dispose()