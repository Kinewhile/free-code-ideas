import cv2

cap = cv2.VideoCapture(0)

eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # تصغير الإطار لأداء أسرع
    frame = cv2.resize(frame, (640, 480))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # كشف العينين
    eyes = eye_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    for (ex, ey, ew, eh) in eyes:
        # مركز العين
        cx = ex + ew // 2
        cy = ey + eh // 2

        # رسم المستطيل + المركز
        cv2.rectangle(frame, (ex, ey), (ex+ew, ey+eh), (255, 0, 0), 2)
        cv2.circle(frame, (cx, cy), 3, (0, 255, 0), -1)

        # كتابة الإحداثيات
        cv2.putText(frame, f"({cx}, {cy})", (ex, ey - 10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.imshow("Eye Tracking", frame)

    if cv2.waitKey(1) & 0xFF == 27:  # اضغط ESC للخروج
        break

cap.release()
cv2.destroyAllWindows()
