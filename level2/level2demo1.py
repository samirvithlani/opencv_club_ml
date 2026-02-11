#RGB
#BGR

#-->vonver
import cv2
import numpy as np
img = cv2.imread("image.png")
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

# cv2.imshow("image",img)
# cv2.imshow("gray",gray)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
# print(img.shape)
# print(gray.shape)

#HSV
#Hue
#Saturation
#Value

hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)

# lower_blue =np.array([100,50,50])
# upper_blue =np.array([140,255,255])

lower_blue =np.array([170,120,70])
upper_blue =np.array([180,255,255])

mask = cv2.inRange(hsv,lower_blue,upper_blue)
#cv2.imshow("hsv",hsv)
cv2.imshow("mask",mask)
cv2.waitKey(0)
cv2.destroyAllWindows()