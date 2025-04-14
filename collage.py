import os
from PIL import Image

def create_image_collage(folder_path, width, height, output_path="collage.jpg"):
    """
    Create a collage from images in a folder without altering their aspect ratio.

    Parameters:
        folder_path (str): Path to the folder containing images.
        width (int): Number of images per row in the collage.
        height (int): Number of images per column in the collage.
        output_path (str): Path to save the resulting collage.
    """
    # Get a list of image file paths from the folder
    image_files = [
        os.path.join(folder_path, f)
        for f in os.listdir(folder_path)
        if f.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif"))
    ]

    if not image_files:
        raise ValueError("No images found in the specified folder.")

    # Sort the images in the folder by filename (or any other criterion)
    image_files = sorted(image_files)

    # Randomly select images to fill the grid
    total_images = width * height
    if len(image_files) < total_images:
        raise ValueError("Not enough images to fill the grid.")

    selected_images = image_files[:total_images]

    # Open all selected images
    images = [Image.open(img).convert("RGB") for img in selected_images]

    # Calculate the maximum cell size based on the largest image dimensions
    max_width = max(img.size[0] for img in images)
    max_height = max(img.size[1] for img in images)

    # Create a blank canvas for the collage
    cell_width = max_width
    cell_height = max_height
    collage_width = width * cell_width
    collage_height = height * cell_height
    collage = Image.new("RGB", (collage_width, collage_height), "white")

    # Paste images into the collage grid without altering their aspect ratio
    for row in range(height):
        for col in range(width):
            img_index = row * width + col
            img = images[img_index]

            # Calculate position to center the image in the cell
            x_offset = (cell_width - img.size[0]) // 2
            y_offset = (cell_height - img.size[1]) // 2
            x = col * cell_width + x_offset
            y = row * cell_height + y_offset

            collage.paste(img, (x, y))

    # Save the resulting collage
    collage.save(output_path)
    print(f"Collage saved to {output_path}")

# Example usage
if __name__ == "__main__":
    folder_path = input("Enter the folder path containing images: ")
    width = int(input("Enter the number of images per row: "))
    height = int(input("Enter the number of images per column: "))
    output_path = input("Enter the output file path (e.g., collage.jpg): ")

    create_image_collage(folder_path, width, height, output_path)
