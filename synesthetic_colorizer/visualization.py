from PIL import Image, ImageDraw
from synesthetic_colorizer.core import Color

def save_visual_to_png(visual_elements: list[tuple[int, int, int, int, int, int]], width: int, height: int, output_path: str):
    """Saves the abstract visual elements to a PNG file."""
    img = Image.new('RGB', (width, height), color = 'black')
    draw = ImageDraw.Draw(img)
    
    for x1, y1, x2, y2, r, g, b in visual_elements:
        draw.line([(x1, y1), (x2, y2)], fill=(r, g, b), width=5)
        
    img.save(output_path)
