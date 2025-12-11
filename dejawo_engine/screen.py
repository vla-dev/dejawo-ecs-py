class Screen:
    width: int = 800
    height: int = 600

    @classmethod
    def set_dimensions(cls, width: int, height: int):
        cls.width = width
        cls.height = height

    @classmethod
    def get_dimensions(cls) -> tuple[int, int]:
        return (cls.width, cls.height)

    @classmethod
    def get_center(cls) -> tuple[int, int]:
        return (cls.width // 2, cls.height // 2)
