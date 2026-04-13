#!/usr/bin/env python3
"""Generate PWA icons for Attention Trainer with eye/crosshair visual."""

from PIL import Image, ImageDraw
import os

def create_icon(size):
    """Create a PWA icon with eye/crosshair design."""
    # Colors from design system
    bg_color = (13, 17, 23)  # #0d1117
    accent_color = (196, 168, 130)  # #c4a882

    # Create image
    img = Image.new('RGB', (size, size), color=bg_color)
    draw = ImageDraw.Draw(img)

    # Calculate dimensions
    center = size // 2
    stroke_width = max(2, size // 64)

    # Draw crosshair
    cross_length = int(size * 0.3)
    draw.line(
        [(center - cross_length, center), (center + cross_length, center)],
        fill=accent_color,
        width=stroke_width
    )
    draw.line(
        [(center, center - cross_length), (center, center + cross_length)],
        fill=accent_color,
        width=stroke_width
    )

    # Draw eye circle
    eye_radius = int(size * 0.25)
    draw.ellipse(
        [
            (center - eye_radius, center - eye_radius),
            (center + eye_radius, center + eye_radius)
        ],
        outline=accent_color,
        width=stroke_width
    )

    # Draw inner circle (iris)
    iris_radius = int(size * 0.12)
    draw.ellipse(
        [
            (center - iris_radius, center - iris_radius),
            (center + iris_radius, center + iris_radius)
        ],
        fill=accent_color
    )

    return img

def main():
    """Generate icons for all required sizes."""
    output_dir = os.path.dirname(os.path.abspath(__file__))

    sizes = [180, 192, 512]

    for size in sizes:
        print(f"Generating icon-{size}.png...")
        img = create_icon(size)
        output_path = os.path.join(output_dir, f'icon-{size}.png')
        img.save(output_path)
        print(f"  Saved to {output_path}")

    print("Icon generation complete!")

if __name__ == '__main__':
    main()
