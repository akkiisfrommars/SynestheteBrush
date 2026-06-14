from synesthetic_colorizer.core import Color

def hex_to_rgb(hex_color: str) -> Color:
    """Converts a hex color string to an RGB Color tuple."""
    hex_color = hex_color.lstrip('#')
    return Color(int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16))

def rgb_to_hex(rgb_color: Color) -> str:
    """Converts an RGB Color tuple to a hex color string."""
    return '#{:02x}{:02x}{:02x}'.format(rgb_color.r, rgb_color.g, rgb_color.b)

def get_color_from_input(color_input: str) -> Color:
    """Determines if input is hex or RGB string and converts it."""
    if color_input.startswith('#') and len(color_input) == 7:
        return hex_to_rgb(color_input)
    elif ',' in color_input:
        try:
            r, g, b = map(int, color_input.split(','))
            return Color(r, g, b)
        except ValueError:
            raise ValueError("Invalid RGB format. Expected 'r,g,b' where r, g, b are integers.")
    else:
        raise ValueError("Invalid color format. Use hex (e.g. '#RRGGBB') or RGB (e.g. 'r,g,b').")
