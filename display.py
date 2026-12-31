import cv2
import sys
import math

IMAGE_PATH = "shirt.jpg"
WINDOW_NAME = "Clothing Scanner"
WINDOW_WIDTH = 374
WINDOW_HEIGHT = 498
PAPER_WIDTH_IN = 8.5
DOT_COLOR = (0, 0, 255)
px_per_in = None
points = []

def on_mouse(event, x, y, flags, param):
    global px_per_in
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(param, center=(x, y), radius=10, color=DOT_COLOR, thickness=-1)
        cv2.imshow(WINDOW_NAME, param)
        points.append((x, y))
        if len(points) >= 2:
            dist_px = math.dist(points[0], points[1])
            if px_per_in is None:
                px_per_in = dist_px/PAPER_WIDTH_IN
                print("Calibrated")
            else:
                print(f"Distance: {(dist_px / px_per_in):.1f} in")
            cv2.line(param, points[0], points[1], DOT_COLOR, thickness=3)
            cv2.imshow(WINDOW_NAME, param)
            points.clear()
            
def main():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        print(f"Could not load {IMAGE_PATH}")
        return 1
    cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(WINDOW_NAME, WINDOW_WIDTH, WINDOW_HEIGHT)
    cv2.imshow(WINDOW_NAME, image)
    cv2.setMouseCallback(WINDOW_NAME, on_mouse, image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    sys.exit(main())