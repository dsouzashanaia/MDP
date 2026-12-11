

import cv2

# Load a road-sign image
image = cv2.imread("download.webp")

if image is None:
    print("Image not found! Check that download.webp is in this project folder.")
    exit()

# Temporary demo prediction (not real AI)
prediction = "Traffic Sign Detected"
alert = "Demo Alert: Sign Detected!"

# Display prediction on the image
cv2.putText(
    image, prediction, (20, 40),
    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2
)

# Display alert on the image
cv2.putText(
    image, alert, (20, 80),
    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2
)

# Show the image
cv2.imshow("Traffic Sign Recognition", image)

print("Prediction:", prediction)
print("Alert:", alert)

cv2.waitKey(0)
cv2.destroyAllWindows()
