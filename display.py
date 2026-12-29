import cv2

image = cv2.imread("shirt.jpg")
print(image.shape)
cv2.namedWindow("my shirt", cv2.WINDOW_NORMAL)
cv2.resizeWindow("my shirt", 374, 498)
cv2.imshow("my shirt", image)
cv2.waitKey(0)