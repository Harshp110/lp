import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)

    roi = frame[50:300, 50:300]
    cv2.rectangle(frame, (50, 50), (300, 300), (0, 255, 0), 2)

    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    # Easy skin color range
    lower = np.array([0, 20, 70])
    upper = np.array([20, 255, 255])

    mask = cv2.inRange(hsv, lower, upper)
    mask = cv2.GaussianBlur(mask, (7, 7), 0)

    # Calculate WHITE pixels = hand area
    hand_area = cv2.countNonZero(mask)

    gesture = "No Hand"

    if hand_area > 15000:
        gesture = "OPEN HAND"
    elif hand_area > 6000:
        gesture = "SMALL GESTURE"
    elif hand_area > 2000:
        gesture = "FIST"
    else:
        gesture = "NO HAND"

    cv2.putText(frame, f"Gesture: {gesture}",
                (50, 40), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0), 2)

    cv2.imshow("Hand Mask", mask)
    cv2.imshow("Frame", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
