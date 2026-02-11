import cv2
#show read
img = cv2.imread("image.png")
blue = img[:,:,0]
green = img[:,:,1]
red = img[:,:,2]
cv2.imshow("blue",blue)
cv2.imshow("green",green)
cv2.imshow("red",red)
# cv2.imshow("this is my image",img)
# print(type(img))
# print(img.shape)
cv2.waitKey(0)
cv2.destroyAllWindows()

