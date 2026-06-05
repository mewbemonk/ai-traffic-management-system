import cv2
from ultralytics import YOLO


model = YOLO('yolov8n.pt')

def run_counter(video_path):



    car_ids = set()
    bus_ids = set()
    truck_ids = set()
    motorcycle_ids = set()

    
    cap = cv2.VideoCapture(video_path)

    while True:

        success,frame = cap.read()

        if not success:
            print("frame is not captured")
            break

        frame = cv2.resize(frame, (1000, 600))

        res = model.track(
            frame,
            persist=True,
            verbose=False
        )

        boxes = res[0].boxes

        for box in boxes:
            if box.id is None:
                continue

            vehicle_id = int(box.id)

            class_id = int(box.cls)

            class_name = model.names[class_id]

            if class_name == "car":
                car_ids.add(vehicle_id)

            elif class_name == "bus":
                bus_ids.add(vehicle_id)

            elif class_name == "truck":
                truck_ids.add(vehicle_id)

            elif class_name == "motorcycle":
                motorcycle_ids.add(vehicle_id)

        final_frame = res[0].plot()

        total_vehicles = (
             len(car_ids)
            + len(bus_ids)
            + len(truck_ids)
            + len(motorcycle_ids)
        )


        cv2.putText(
            final_frame,
            f"Cars: {len(car_ids)}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.putText(
            final_frame,
            f"Buses: {len(bus_ids)}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.putText(
            final_frame,
            f"Trucks: {len(truck_ids)}",
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.putText(
            final_frame,
            f"Motorcycles: {len(motorcycle_ids)}",
            (20, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.putText(
            final_frame,
            f"Total: {total_vehicles}",
            (20, 220),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.imshow("vehicle counter", final_frame)

        if cv2.waitKey(1) & 0xFF== ord('q'):
            print('quitting...')
            break
    
    cap.release()
    cv2.destroyAllWindows()




run_counter(r"data\traffic.mp4")