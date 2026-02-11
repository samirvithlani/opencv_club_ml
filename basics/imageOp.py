#image properties
import cv2
img = cv2.imread("image.png")
#cv2.imshow("image",img)
h,w,c = img.shape
print(h,w,c)
print(img[100,200])

# resized = cv2.resize(img,(100,200))
# cv2.imshow("resized",resized)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# crop = img[0:300,0:400]
# cv2.imshow("crop",crop)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


#rorate imafe
# center = (w//2,h//2)
# matrix = cv2.getRotationMatrix2D(center,180,1)
# rotated = cv2.warpAffine(img,matrix,(w,h))
# cv2.imshow("rotated",rotated)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


flipped = cv2.flip(img,-1)
cv2.imshow("flipped",flipped)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("flipped.png",flipped)
