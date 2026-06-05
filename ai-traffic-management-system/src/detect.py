import cv2
from ultralytics import YOLO


model = YOLO("yolov8n.pt")

def run_detection(video_path):

    cap = cv2.VideoCapture(video_path)

    while True:
        success,frame = cap.read()
        frame = cv2.resize(frame, (1000, 600))

        if not success:
            print("frame is not captured")
            break

        res = model(frame, verbose=False)

        final_frame = res[0].plot()

        cv2.imshow("detecting",final_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("quitting")
            break


    cap.release()
    cv2.destroyAllWindows()


run_detection(r"data\traffic.mp4")