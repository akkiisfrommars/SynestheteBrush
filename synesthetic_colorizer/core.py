from collections import namedtuple
import random

Color = namedtuple("Color", ["r", "g", "b"])

def generate_color_palette(text: str, num_colors: int = 5) -> list[Color]:
    """Generates a color palette based on text input, simulating synesthesia."""
    random.seed(hash(text))
    palette = []
    for _ in range(num_colors):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        palette.append(Color(r, g, b))
    return palette

def blend_colors_linear(color1: Color, color2: Color, ratio: float) -> Color:
    """Linearly interpolates between two colors."""
    r = int(color1.r * (1 - ratio) + color2.r * ratio)
    g = int(color1.g * (1 - ratio) + color2.g * ratio)
    b = int(color1.b * (1 - ratio) + color2.b * ratio)
    return Color(r, g, b)

def create_abstract_visual(text: str, palette: list[Color], width: int = 800, height: int = 600) -> list[tuple[int, int, int, int, int, int]]:
    """Creates an abstract visual representation based on text and palette."""
    random.seed(hash(text))
    visual_elements = []
    num_elements = 50
    for _ in range(num_elements):
        color1 = random.choice(palette)
        color2 = random.choice(palette)
        blend_ratio = random.random()
        final_color = blend_colors_linear(color1, color2, blend_ratio)
        
        x1 = random.randint(0, width)
        y1 = random.randint(0, height)
        x2 = random.randint(0, width)
        y2 = random.randint(0, height)
        
        visual_elements.append((x1, y1, x2, y2, final_color.r, final_color.g, final_color.b))
    return visual_elements
