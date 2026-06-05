import cv2
from ultralytics import YOLO
from src.signal_time import signal_time
import time
from agents.alert_agent import alert_agent
from agents.traffic_analyst import traffic_analyst
from voice import speak







model = YOLO('yolov8n.pt')

def run_lane_detection(video_path):

    cap = cv2.VideoCapture(video_path)

    last_alert_time = 0
    previous_alert = ""
    current_alert = "Waiting for traffic analysis..."


    current_signal = {
    "lane_1": 60,
    "lane_2": 60,
    "lane_3": 60
}
    



    while True:

        success,frame = cap.read()

        if not success:
            print('quitting')
            break

        frame = cv2.resize(frame, (1000, 600))

        res = model.track(
            frame,persist=True,verbose=False
        )


        lane_1 = 0
        lane_2 = 0
        lane_3 = 0


        boxes = res[0].boxes


        for box in boxes:

            x1,y1,x2,y2 = box.xyxy[0]

            x1,y1,x2,y2 = int(x1),int(y1),int(x2),int(y2)

            x_center = (x1+x2)/2

            if(x_center < 333):
                lane_1 += 1
            
            elif(x_center <666):
                lane_2 += 1

            else: 
                lane_3 += 1


        signal = current_signal



        current_time = time.time()

        if current_time - last_alert_time > 60:

            current_signal = signal_time(
            lane_1,
            lane_2,
            lane_3
        )
            
            signal = current_signal


            analysis = traffic_analyst(
                lane_1,
                lane_2,
                lane_3
            )



            current_alert = alert_agent(
                analysis
            )


            

            print("\n========================")
            print("AI TRAFFIC ALERT")
            print("========================")
            print(current_alert)

            speak(current_alert)

            previous_alert = current_alert

            last_alert_time = current_time




            print("\n========================")
            print("AI TRAFFIC ALERT")
            print("========================")
            print(current_alert)





        final_frame = res[0].plot()


        cv2.line(
                final_frame,
                (666,0),
                (666,600),
                (0,255,255),
                2
            )

        cv2.line(
                final_frame,
                (333,0),
                (333,600),
                (0,255,255),
                2
            )

        cv2.putText(
                final_frame,
                f"Lane 1: {lane_1}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        cv2.putText(
                final_frame,
                f"Lane 2: {lane_2}",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )


        cv2.putText(
                final_frame,
                f"Lane 3: {lane_3}",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )



        cv2.putText(
            final_frame,
            f"Green: {signal['lane_1']}s",
            (250, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.putText(
            final_frame,
            f"Green: {signal['lane_2']}s",
            (250, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.putText(
            final_frame,
            f"Green: {signal['lane_3']}s",
            (250, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.putText(
            final_frame,
            current_alert[:50],
            (20, 180),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 255),
            2
        )




        cv2.imshow("lane_detection", final_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print('quitting...')
            break

    
    cap.release()
    cv2.destroyAllWindows()





run_lane_detection(r"data\traffic.mp4")