import numpy as np
import cv2
import os

class HeatmapGenerator:
    def __init__(self, width, height):
        """
        Initializes the heatmap generator.

        Args:
            width (int): The width of the video frames.
            height (int): The height of the video frames.
        """
        self.width = width
        self.height = height
        # Create a blank accumulator array to store heatmap data
        self.heatmap = np.zeros((self.height, self.width), dtype=np.float32)

    def add_point(self, x, y, weight=1):
        """
        Adds a point to the heatmap. This could be a player's position,
        a firing event, etc.

        Args:
            x (int): The x-coordinate of the point.
            y (int): The y-coordinate of the point.
            weight (int, optional): The intensity to add at this point. Defaults to 1.
        """
        if 0 <= x < self.width and 0 <= y < self.height:
            self.heatmap[y, x] += weight

    def generate_heatmap_image(self, base_image=None, colormap=cv2.COLORMAP_JET, alpha=0.5):
        """
        Generates the final heatmap image.

        Args:
            base_image (np.array, optional): A background image to overlay the heatmap on.
                                             If None, a black background is used.
            colormap (int, optional): The OpenCV colormap to use. Defaults to cv2.COLORMAP_JET.
            alpha (float, optional): The transparency of the heatmap overlay. Defaults to 0.5.

        Returns:
            np.array: The final heatmap image.
        """
        # Normalize the heatmap to be in the range 0-255
        # This makes it suitable for applying a colormap
        if np.max(self.heatmap) > 0:
            normalized_heatmap = cv2.normalize(self.heatmap, None, 0, 255, cv2.NORM_MINMAX, dtype=cv2.CV_8U)
        else:
            normalized_heatmap = np.zeros((self.height, self.width), dtype=cv2.CV_8U)

        # Apply a colormap to the normalized heatmap
        heatmap_color = cv2.applyColorMap(normalized_heatmap, colormap)

        # If no base image is provided, use a black one
        if base_image is None:
            base_image = np.zeros((self.height, self.width, 3), dtype=np.uint8)

        # Blend the heatmap with the base image
        output_image = cv2.addWeighted(base_image, 1 - alpha, heatmap_color, alpha, 0)

        return output_image

if __name__ == '__main__':
    # Example Usage
    width, height = 1280, 720
    
    # 1. Create a base image (e.g., a map of the game level)
    # For this example, we'll just use a black background.
    base_map_image = np.zeros((height, width, 3), dtype=np.uint8)
    cv2.putText(base_map_image, 'Game Map Area', (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    # 2. Initialize the heatmap generator
    movement_heatmap = HeatmapGenerator(width, height)

    # 3. Add points representing player movement over time
    # Simulating a player moving around the center of the screen
    for _ in range(100):
        # Random walk around center
        x = int(np.random.normal(loc=width/2, scale=50))
        y = int(np.random.normal(loc=height/2, scale=30))
        movement_heatmap.add_point(x, y, weight=1)
    
    # Simulating a hotspot where player spent more time
    for _ in range(50):
        x = int(np.random.normal(loc=width*0.75, scale=20))
        y = int(np.random.normal(loc=height*0.6, scale=20))
        movement_heatmap.add_point(x, y, weight=3) # Higher weight for hotspots

    # 4. Generate the final heatmap image
    final_heatmap_image = movement_heatmap.generate_heatmap_image(base_image=base_map_image)

    # 5. Save or display the result
    output_folder = 'outputs'
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    output_path = os.path.join(output_folder, 'movement_heatmap.png')
    cv2.imwrite(output_path, final_heatmap_image)

    print(f"Heatmap image saved to {output_path}")

    # Display the image
    cv2.imshow('Movement Heatmap', final_heatmap_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
