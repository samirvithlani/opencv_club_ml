import cv2

def nothing(x):
    pass

# Load image
img = cv2.imread("coin.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Create a window
cv2.namedWindow('Canny Tuning')

# Create trackbars for Min and Max thresholds
cv2.createTrackbar('MinVal', 'Canny Tuning', 50, 255, nothing)
cv2.createTrackbar('MaxVal', 'Canny Tuning', 150, 255, nothing)

while True:
    # Get current positions of trackbars
    min_val = cv2.getTrackbarPos('MinVal', 'Canny Tuning')
    max_val = cv2.getTrackbarPos('MaxVal', 'Canny Tuning')

    # Apply Canny with the current trackbar values
    edges = cv2.Canny(blur, min_val, max_val)

    # Display the result
    cv2.imshow('Canny Tuning', edges)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
