import cv2
import pytesseract
import os
from tkinter import Tk, filedialog, messagebox

# Set the tesseract path if needed (uncomment and update if tesseract is not in PATH)
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def redact_image(input_path, output_path):
    # Read the image
    image = cv2.imread(input_path)
    if image is None:
        raise FileNotFoundError(f"Cannot open/read image: {input_path}")

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Perform OCR to get text data with bounding boxes
    data = pytesseract.image_to_data(gray, output_type=pytesseract.Output.DICT)

    # Loop through each detected text area
    for i in range(len(data['text'])):
        text = data['text'][i].strip()
        if text:  # Only redact non-empty text
            x, y, w, h = data['left'][i], data['top'][i], data['width'][i], data['height'][i]
            # Draw a black rectangle over the detected text
            cv2.rectangle(image, (x, y), (x + w, y + h), (0, 0, 0), -1)

    # Ensure the output folder exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Save the redacted image
    cv2.imwrite(output_path, image)

    return output_path

def main():
    # Hide the main tkinter window
    Tk().withdraw()

    # Ask user to select an image file
    input_path = filedialog.askopenfilename(
        title="Select an image to redact",
        filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp;*.tiff")]
    )

    if not input_path:
        messagebox.showinfo("Info", "No image selected. Exiting.")
        return

    output_path = os.path.join("output", "redacted.jpg")

    try:
        saved_path = redact_image(input_path, output_path)
        messagebox.showinfo("Success", f"Redacted image saved to: {saved_path}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    main()
