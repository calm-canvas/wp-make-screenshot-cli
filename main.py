import os
from PIL import Image


def main():
    os.makedirs('resize', exist_ok=True)
    os.makedirs('optimize', exist_ok=True)

    img = Image.open('screenshot.png')

    # Step 1: Crop with width=1400px from center-top, height=100%
    width, height = img.size
    crop_width = 1400
    left = (width - crop_width) // 2
    top = 0
    right = left + crop_width
    bottom = height
    img = img.crop((left, top, right, bottom))

    # Step 2: Resize with width=1200px
    width, height = img.size
    aspect_ratio = height / width
    new_width = 1200
    new_height = int(new_width * aspect_ratio)
    img = img.resize((new_width, new_height))

    # Step 3: Crop with width=1200px + height=900px from center-top
    width, height = img.size
    crop_width = 1200
    crop_height = 900
    left = (width - crop_width) // 2
    top = 0
    right = left + crop_width
    bottom = top + crop_height
    img = img.crop((left, top, right, bottom))

    img.save('resize/screenshot.png')

    # Step 4: Optimize image for web
    img_output = Image.open('resize/screenshot.png')

    # Convert RGBA to RGB for JPEG
    if img_output.mode == 'RGBA':
        rgb_img = Image.new('RGB', img_output.size, (255, 255, 255))
        rgb_img.paste(img_output, mask=img_output.split()[3])
    else:
        rgb_img = img_output

    # Save as JPEG with high quality
    rgb_img.save('optimize/screenshot.jpg', 'JPEG', quality=85, optimize=True)

    # Save as PNG with optimization (convert to RGB to remove alpha channel)
    if img_output.mode == 'RGBA':
        png_img = Image.new('RGB', img_output.size, (255, 255, 255))
        png_img.paste(img_output, mask=img_output.split()[3])
    else:
        png_img = img_output.convert('RGB')
    png_img.save('optimize/screenshot.png', 'PNG', optimize=True)

    # Save as WebP for modern browsers (smaller size)
    img_output.save('optimize/screenshot.webp', 'WEBP', quality=80)


if __name__ == "__main__":
    main()
