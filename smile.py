import cv2
import numpy as np

canvas = np.zeros((500, 500, 3), dtype=np.uint8)

# body
cv2.circle(canvas, (250, 250), 150, (0, 255, 255), -1)
# eyes
cv2.circle(canvas, (200, 220), 25, (0, 0, 0), -1)
cv2.circle(canvas, (310, 220), 25, (0, 0, 0), -1)
# pupil
cv2.circle(canvas, (200, 220), 10, (255, 255, 255), -1)
cv2.circle(canvas, (310, 220), 10, (255, 255, 255), -1)
# smile
cv2.line(
    canvas,
    (210, 310),
    (300, 310),
    (
        0,
        0,
        0,
    ),
    20,
)
cv2.line(canvas, (220, 310), (290, 310), (0, 0, 255), 10)

cv2.putText(
    canvas, "Neutral reaction", (130, 440), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2
)

cv2.imshow("canvas", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()
