import sdl2
import sdl2.ext
import sdl2.sdlimage as sdlimage
import sdl2.sdlttf as sdlttf
from dejawo_engine.input import Event, EventType


class SDL2Pipeline:
    @staticmethod
    def window(*args, **kwargs):
        sdl2.ext.init()
        sdlimage.IMG_Init(sdlimage.IMG_INIT_PNG | sdlimage.IMG_INIT_JPG)
        window = sdl2.ext.Window(*args, **kwargs)
        window.show()

        return window
    
    def __init__(self, window, vsync=True):
        if vsync:
            # V-Sync enabled (capped at monitor refresh rate, usually 60 FPS)
            flags = sdl2.SDL_RENDERER_ACCELERATED | sdl2.SDL_RENDERER_PRESENTVSYNC
        else:
            # V-Sync disabled (unlimited FPS)
            flags = sdl2.SDL_RENDERER_ACCELERATED

        self.renderer = sdl2.ext.Renderer(window, flags=flags)
        self.last_time = sdl2.SDL_GetTicks()
        
        self.textures = {}
        self.fonts = {}
        self.text_textures = {}

        if sdlttf.TTF_WasInit() == 0:
            if sdlttf.TTF_Init() == -1:
                print(f"SDL_ttf could not initialize! SDL_ttf Error: {sdlttf.TTF_GetError()}")


    def set_clear_color(self, color):
        self.renderer.clear(color)

    def set_draw_color(self, *colors):
        sdl2.SDL_SetRenderDrawColor(self.renderer.sdlrenderer, *colors)

    def draw_point(self, x: int, y: int):
        sdl2.SDL_RenderDrawPoint(self.renderer.sdlrenderer, int(x), int(y))

    def draw_line(self, x1: int, y1: int, x2: int, y2: int):
        sdl2.SDL_RenderDrawLine(
            self.renderer.sdlrenderer,
            int(x1), int(y1), int(x2), int(y2)
        )

    def draw_rect(self, x: int, y: int, width: int, height: int):
        rect = sdl2.SDL_Rect(int(x), int(y), int(width), int(height))
        sdl2.SDL_RenderDrawRect(self.renderer.sdlrenderer, rect)

    def draw_filled_rect(self, x: int, y: int, width: int, height: int):
        rect = sdl2.SDL_Rect(int(x), int(y), int(width), int(height))
        sdl2.SDL_RenderFillRect(self.renderer.sdlrenderer, rect)

    def draw_circle(self, cx: int, cy: int, radius: int):
        cx, cy, radius = int(cx), int(cy), int(radius)
        x = 0
        y = radius
        d = 3 - 2 * radius

        self._draw_circle_points(cx, cy, x, y)

        while y >= x:
            x += 1
            if d > 0:
                y -= 1
                d = d + 4 * (x - y) + 10
            else:
                d = d + 4 * x + 6
            self._draw_circle_points(cx, cy, x, y)

    def _draw_circle_points(self, cx: int, cy: int, x: int, y: int):
        renderer = self.renderer.sdlrenderer
        sdl2.SDL_RenderDrawPoint(renderer, cx + x, cy + y)
        sdl2.SDL_RenderDrawPoint(renderer, cx - x, cy + y)
        sdl2.SDL_RenderDrawPoint(renderer, cx + x, cy - y)
        sdl2.SDL_RenderDrawPoint(renderer, cx - x, cy - y)
        sdl2.SDL_RenderDrawPoint(renderer, cx + y, cy + x)
        sdl2.SDL_RenderDrawPoint(renderer, cx - y, cy + x)
        sdl2.SDL_RenderDrawPoint(renderer, cx + y, cy - x)
        sdl2.SDL_RenderDrawPoint(renderer, cx - y, cy - x)

    def draw_filled_circle(self, cx: int, cy: int, radius: int):
        cx, cy, radius = int(cx), int(cy), int(radius)
        for y in range(-radius, radius + 1):
            for x in range(-radius, radius + 1):
                if x * x + y * y <= radius * radius:
                    sdl2.SDL_RenderDrawPoint(
                        self.renderer.sdlrenderer,
                        cx + x, cy + y
                    )

    def draw_polygon(self, points: list):
        if len(points) < 2:
            return

        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            self.draw_line(x1, y1, x2, y2)

    def load_texture(self, path: str):
        if path in self.textures:
            return self.textures[path]

        surface = sdlimage.IMG_Load(path.encode('utf-8'))
        if not surface:
            raise RuntimeError(f"Failed to load texture: {path}")

        texture = sdl2.SDL_CreateTextureFromSurface(self.renderer.sdlrenderer, surface)
        sdl2.SDL_FreeSurface(surface)

        if not texture:
            raise RuntimeError(f"Failed to create texture from: {path}")

        self.textures[path] = texture
        return texture

    def draw_texture(self, texture_path: str, x: int, y: int, width: int, height: int, rotation: float = 0.0):
        texture = self.load_texture(texture_path)
        dst_rect = sdl2.SDL_Rect(int(x), int(y), int(width), int(height))

        if rotation != 0.0:
            sdl2.SDL_RenderCopyEx(
                self.renderer.sdlrenderer,
                texture,
                None, 
                dst_rect,
                rotation, 
                None, 
                sdl2.SDL_FLIP_NONE
            )
        else:
            sdl2.SDL_RenderCopy(self.renderer.sdlrenderer, texture, None, dst_rect)

    def draw_texture_region(self, texture_path: str, src_x: int, src_y: int, src_w: int, src_h: int,
                           dst_x: int, dst_y: int, dst_w: int, dst_h: int, flip_x: bool = False, flip_y: bool = False, rotation: float = 0.0):
        texture = self.load_texture(texture_path)
        src_rect = sdl2.SDL_Rect(int(src_x), int(src_y), int(src_w), int(src_h))
        dst_rect = sdl2.SDL_Rect(int(dst_x), int(dst_y), int(dst_w), int(dst_h))

        flip = sdl2.SDL_FLIP_NONE
        if flip_x:
            flip |= sdl2.SDL_FLIP_HORIZONTAL
        if flip_y:
            flip |= sdl2.SDL_FLIP_VERTICAL

        sdl2.SDL_RenderCopyEx(
            self.renderer.sdlrenderer,
            texture,
            src_rect,
            dst_rect,
            rotation, 
            None,
            flip
        )

    def update(self, on_update):
        current_time = sdl2.SDL_GetTicks()
        delta_time = (current_time - self.last_time) / 1000.0
        self.last_time = current_time

        on_update(delta_time)

        self.renderer.present()

    def poll_events(self):
        events = []
        for sdl_event in sdl2.ext.get_events():
            if sdl_event.type == sdl2.SDL_QUIT:
                events.append(Event(EventType.QUIT))
            elif sdl_event.type == sdl2.SDL_KEYDOWN:
                key_name = self._get_key_name(sdl_event.key.keysym.sym)
                events.append(Event(EventType.KEY_DOWN, key=key_name))
            elif sdl_event.type == sdl2.SDL_KEYUP:
                key_name = self._get_key_name(sdl_event.key.keysym.sym)
                events.append(Event(EventType.KEY_UP, key=key_name))
        return events

    def _get_key_name(self, keycode):
        key_map = {
            sdl2.SDLK_SPACE: "space",
            sdl2.SDLK_UP: "up",
            sdl2.SDLK_DOWN: "down",
            sdl2.SDLK_LEFT: "left",
            sdl2.SDLK_RIGHT: "right",
            sdl2.SDLK_w: "w",
            sdl2.SDLK_a: "a",
            sdl2.SDLK_s: "s",
            sdl2.SDLK_d: "d",
            sdl2.SDLK_ESCAPE: "escape",
            sdl2.SDLK_RETURN: "return",
        }
        return key_map.get(keycode, f"key_{keycode}")

    def load_font(self, font_path: str, size: int):
        cache_key = f"{font_path}:{size}"

        if cache_key in self.fonts:
            return self.fonts[cache_key]

        font = sdlttf.TTF_OpenFont(font_path.encode('utf-8'), size)
        if not font:
            print(f"Failed to load font {font_path}! SDL_ttf Error: {sdlttf.TTF_GetError()}")
            return None

        self.fonts[cache_key] = font
        return font

    def render_text(self, text: str, font_path: str, size: int, color=(255, 255, 255)):
        cache_key = f"{text}:{font_path}:{size}:{color}"

        if cache_key in self.text_textures:
            return self.text_textures[cache_key]

        font = self.load_font(font_path, size)
        if not font:
            return (None, 0, 0)

        sdl_color = sdl2.SDL_Color(*color, 255)

        surface = sdlttf.TTF_RenderText_Solid(font, text.encode('utf-8'), sdl_color)
        if not surface:
            print(f"Failed to render text! SDL_ttf Error: {sdlttf.TTF_GetError()}")
            return (None, 0, 0)

        texture = sdl2.SDL_CreateTextureFromSurface(self.renderer.sdlrenderer, surface)
        width = surface.contents.w
        height = surface.contents.h

        sdl2.SDL_FreeSurface(surface)

        if not texture:
            print(f"Failed to create texture from text surface!")
            return (None, 0, 0)

        result = (texture, width, height)
        self.text_textures[cache_key] = result
        return result

    def draw_text(self, text: str, x: int, y: int, font_path: str, size: int, color=(255, 255, 255)):
        texture, width, height = self.render_text(text, font_path, size, color)

        if not texture:
            return

        dst_rect = sdl2.SDL_Rect(int(x), int(y), width, height)
        sdl2.SDL_RenderCopy(self.renderer.sdlrenderer, texture, None, dst_rect)

    def dispose(self):
        for texture in self.textures.values():
            sdl2.SDL_DestroyTexture(texture)
        self.textures.clear()

        for texture, _, _ in self.text_textures.values():
            if texture:
                sdl2.SDL_DestroyTexture(texture)
        self.text_textures.clear()

        for font in self.fonts.values():
            if font:
                sdlttf.TTF_CloseFont(font)
        self.fonts.clear()

        if sdlttf.TTF_WasInit():
            sdlttf.TTF_Quit()
        sdlimage.IMG_Quit()
        sdl2.ext.quit()