# color-region-probe

Analyzes the average HSV color within a defined rectangular region of interest.

This script demonstrates how to define a region of interest (ROI) on a static image, convert that region to the HSV color space, and then calculate the average Hue, Saturation, and Value components for all pixels within that ROI.

It is designed to run non-interactively without any graphical display, making it suitable for headless environments. Visual output is saved to an image file.

## How to Run

1.  **Clone the repository (if applicable) or save `main.py` and `requirements.txt` to a directory.**

2.  **Install dependencies:**
    Ensure you have `pip` installed. Then, run:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Execute the script:**
    ```bash
    python main.py
    ```

## Output

Upon successful execution, the script will:

*   Generate a synthetic test image named `input_test_image.png` with distinct color stripes (red, green, blue).
*   Print the calculated average Hue, Saturation, and Value (HSV) for the predefined ROI to the console.
*   Save an image named `output_roi_analysis.png` which is a copy of the input image with the analyzed ROI highlighted by a magenta rectangle.