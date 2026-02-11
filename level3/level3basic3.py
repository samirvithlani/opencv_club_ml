import cv2
import numpy as np

img = cv2.imread("image.png")
cv2.circle(img,(100,100),50,(255,0,0),5)
cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()