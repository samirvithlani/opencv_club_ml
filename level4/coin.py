import cv2

#image load
img = cv2.imread("coin.jpg")

gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

#image blue
blur = cv2.GaussianBlur(gray,(5,5),0)
#(5,5) : kernel size : image size
#0 : standard deviation

#edge detection
edges = cv2.Canny(blur,50,150)
#50 : minval
#150 : maxval

#step 4 find contours

contours,hierarchy = cv2.findContours(edges,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

#step 5 draw contours
cv2.drawContours(img,contours,-1,(0,255,0),2)

cv2.imshow("contours",img)
cv2.waitKey(0)
cv2.destroyAllWindows()