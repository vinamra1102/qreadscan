from qreader import QReader
import cv2

# Create a QReader instance
qreader = QReader()

# Get the image that contains the QR code
image = cv2.cvtColor(cv2.imread(r"C:\Users\shubh\OneDrive\Documents\qreadscna\blurmuj17.png"), cv2.COLOR_BGR2RGB)


# Use the detect_and_decode function to get the decoded QR data
decoded_text = qreader.detect_and_decode(image=image)

# Print the decoded QR content
print(f"Decoded QR Code: {decoded_text}")
