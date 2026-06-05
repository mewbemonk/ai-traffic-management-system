import cv2
from ultralytics import YOLO


model = YOLO("yolov8n.pt")

def run_tracking(video_path):
    cap = cv2.VideoCapture(video_path)


    vehicle_count = set()

    while True:
        success,frame = cap.read()
        frame = cv2.resize(frame, (1000, 600))

        if not success:
            print("frame is not captured")
            break

        res = model.track(frame, persist=True, verbose=False)

        boxes = res[0].boxes

        for box in boxes:
            if box.id is None:
                continue
            vehicle_id = int(box.id)
            vehicle_count.add(vehicle_id)

        final_res = res[0].plot()


        cv2.putText(
            final_res,
            f"vehicle_count:{len(vehicle_count)}",
            (20,50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,200,0),
            2
        )

        cv2.imshow("tracking",final_res)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print('quitting')
            break

    cap.release()
    cv2.destroyAllWindows()

run_tracking(r"data\traffic.mp4")