from dejawo_engine.ecs import Entity, Sprite, SpriteRenderMode, Transform
from dejawo_engine.utils import Vec3
from dejawo_engine.screen import Screen
from ...scripts.food_controller import FoodController

# Grid configuration
GRID_SIZE = 20  # Each cell is 20x20 pixels
FOOD_COLOR = (255, 0, 0, 255)  # Red

# Food entity
food = Entity("Food")
food.add_tag("food")

# Transform will be set by FoodController when spawning
food.add_component(
    Transform,
    position=Vec3(0, 0, 0)
)

sprite = food.add_component(
    Sprite,
    width=GRID_SIZE,
    height=GRID_SIZE,
    color=FOOD_COLOR,
    render_mode=SpriteRenderMode.FILLED_RECT,
    z_order=1
)
sprite.visible = False  # Hide until game starts

# Add food controller
food.add_component(FoodController)
