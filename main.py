import cv2
import numpy as np

def generate_test_image(width=200, height=200):
    """
    Generates a synthetic image with distinct color stripes (Red, Green, Blue).
    This serves as a static input image for the project.
    """
    img = np.zeros((height, width, 3), dtype=np.uint8)

    # Define color stripes (BGR format for OpenCV)
    # Top third: Red
    img[0:height//3, :, 2] = 255
    # Middle third: Green
    img[height//3:2*height//3, :, 1] = 255
    # Bottom third: Blue
    img[2*height//3:height, :, 0] = 255

    return img

def main():
    print("Starting Color Region Probe...")

    # --- 1. Image Generation or Loading ---
    # We use a synthetic image generator to ensure standalone execution.
    image = generate_test_image(width=200, height=200)
    input_image_path = "input_test_image.png"
    cv2.imwrite(input_image_path, image)
    print(f"Generated test image saved to {input_image_path}")

    # --- 2. Define Region of Interest (ROI) ---
    # The ROI is defined as (x, y, width, height) relative to the top-left corner.
    # For our 200x200 image with R/G/B stripes:
    # R: y=0 to ~66
    # G: y=67 to ~132
    # B: y=133 to ~199
    # This ROI is chosen to be purely within the green stripe.
    roi_x, roi_y, roi_w, roi_h = 50, 70, 100, 40

    # Ensure ROI dimensions are positive and within image bounds
    img_height, img_width = image.shape[:2]
    roi_x = max(0, min(roi_x, img_width - 1))
    roi_y = max(0, min(roi_y, img_height - 1))
    roi_w = max(1, min(roi_w, img_width - roi_x)) # Ensure minimum 1 pixel
    roi_h = max(1, min(roi_h, img_height - roi_y)) # Ensure minimum 1 pixel

    print("\n--- ROI Definition ---")
    print(f"Defined ROI: x={roi_x}, y={roi_y}, width={roi_w}, height={roi_h}")

    # --- 3. Convert Image to HSV ---
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # --- 4. Extract ROI from HSV Image ---
    roi_hsv = hsv_image[roi_y : roi_y + roi_h, roi_x : roi_x + roi_w]

    # --- 5. Calculate Average HSV for the ROI ---
    if roi_hsv.size == 0:
        print("Error: Extracted ROI is empty. Cannot calculate average HSV.")
        return

    # Calculate the mean for each channel (Hue, Saturation, Value)
    avg_h = np.mean(roi_hsv[:,:,0])
    avg_s = np.mean(roi_hsv[:,:,1])
    avg_v = np.mean(roi_hsv[:,:,2])

    print("\n--- ROI HSV Analysis Results ---")
    print(f"Average Hue (H):        {avg_h:.2f}")
    print(f"Average Saturation (S): {avg_s:.2f}")
    print(f"Average Value (V):      {avg_v:.2f}")
    print("--------------------------------")

    # --- 6. Visualize and Save Output ---
    # Create a copy of the original image to draw the ROI rectangle on
    output_display_image = image.copy()
    
    # Draw the rectangle around the defined ROI (color: magenta, thickness: 2)
    # (x1, y1) is top-left, (x2, y2) is bottom-right
    cv2.rectangle(output_display_image, 
                  (roi_x, roi_y), 
                  (roi_x + roi_w, roi_y + roi_h), 
                  (255, 0, 255), # BGR for magenta
                  2)
    
    output_image_path = "output_roi_analysis.png"
    cv2.imwrite(output_image_path, output_display_image)
    print(f"Image with ROI highlighted saved to {output_image_path}")
    
    print("\nColor Region Probe finished successfully.")

if __name__ == "__main__":
    main()