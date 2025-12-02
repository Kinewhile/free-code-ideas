import cv2
import flet as ft
import base64
import threading
import time
import numpy as np
import webbrowser 
def main(page: ft.Page):
    page.title = "QR Code Scanner"
    page.window_width = 800
    page.window_height = 600
    page.padding = 20

    img_view = ft.Image(width=640, height=480)
    result_text = ft.Text("Scan a QR code...", size=18, color="blue")

    cap = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()
    running = True

    def video_loop():
        while running:
            ret, frame = cap.read()
            if not ret:
                continue

            # detect QR
            data, bbox, _ = detector.detectAndDecode(frame)
            if data:
                result_text.value = f"QR Detected: {data}"
                while True:
                    webbrowser.open_new(data)
                    time.sleep(1)

            # encode frame for display
            _, buffer = cv2.imencode(".jpg", frame)
            img_base64 = base64.b64encode(buffer).decode("utf-8")
            img_view.src_base64 = img_base64
            page.update()
            time.sleep(0.03)

        cap.release()

    t = threading.Thread(target=video_loop, daemon=True)
    t.start()

    def stop_camera(e):
        nonlocal running
        running = False
        page.clean()
        page.add(ft.Text("Camera stopped.", size=20))

    stop_button = ft.ElevatedButton("Stop", on_click=stop_camera)

    page.add(
        ft.Column(
            [
                ft.Text("QR Code Scanner (OpenCV + Flet)", size=24, weight="bold"),
                img_view,
                result_text,
                stop_button
            ],
            alignment="center",
            horizontal_alignment="center",
        )
    )

ft.app(target=main)
