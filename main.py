import argparse
from synesthetic_colorizer import generate_color_palette, create_abstract_visual, save_visual_to_png, rgb_to_hex

def main():
    parser = argparse.ArgumentParser(description='AI-Powered Synesthetic Colorizer')
    parser.add_argument('text', type=str, help='Text description to generate colors and visuals from.')
    parser.add_argument('--output', type=str, default='output.png', help='Path to save the output PNG image.')
    parser.add_argument('--width', type=int, default=800, help='Width of the output image.')
    parser.add_argument('--height', type=int, default=600, help='Height of the output image.')
    parser.add_argument('--num_colors', type=int, default=5, help='Number of colors in the generated palette.')
    
    args = parser.parse_args()
    
    print(f"Generating color palette for: '{args.text}'...")
    palette = generate_color_palette(args.text, args.num_colors)
    
    print("Generated Palette:")
    for color in palette:
        print(f"  - RGB: ({color.r}, {color.g}, {color.b}), Hex: {rgb_to_hex(color)}")
    
    print(f"Creating abstract visual representation (Width: {args.width}, Height: {args.height})...")
    visual_elements = create_abstract_visual(args.text, palette, args.width, args.height)
    
    print(f"Saving visual to {args.output}...")
    save_visual_to_png(visual_elements, args.width, args.height, args.output)
    
    print("Process complete.")

if __name__ == "__main__":
    main()
