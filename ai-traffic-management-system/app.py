import gradio as gr
import cv2
import time

from ultralytics import YOLO

from src.signal_time import signal_time
from agents.traffic_analyst import traffic_analyst
from agents.alert_agent import alert_agent

model = YOLO("yolov8n.pt")


def process_video(video_file):

    if video_file is None:
        video_path = "data/traffic.mp4"
    else:
        video_path = video_file

    cap = cv2.VideoCapture(video_path)

    last_analysis_time = 0

    current_analysis = "Waiting for analysis..."
    current_alert = "Waiting for alert..."
    current_signal = {
        "lane_1": 60,
        "lane_2": 60,
        "lane_3": 60
    }

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame = cv2.resize(frame, (1280, 720))

        results = model.track(
            frame,
            persist=True,
            verbose=False
        )

        lane_1 = 0
        lane_2 = 0
        lane_3 = 0

        boxes = results[0].boxes

        for box in boxes:

            x1, y1, x2, y2 = box.xyxy[0]

            x_center = (x1 + x2) / 2

            if x_center < 426:
                lane_1 += 1

            elif x_center < 852:
                lane_2 += 1

            else:
                lane_3 += 1

        current_time = time.time()

        if current_time - last_analysis_time > 15:

            current_signal = signal_time(
                lane_1,
                lane_2,
                lane_3
            )

            current_analysis = traffic_analyst(
                lane_1,
                lane_2,
                lane_3
            )

            current_alert = alert_agent(
                current_analysis
            )

            last_analysis_time = current_time

        frame = results[0].plot()

        cv2.line(
            frame,
            (426, 0),
            (426, 720),
            (0, 255, 255),
            3
        )

        cv2.line(
            frame,
            (852, 0),
            (852, 720),
            (0, 255, 255),
            3
        )

        cv2.putText(
            frame,
            f"Lane 1: {lane_1}",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Lane 2: {lane_2}",
            (20, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Lane 3: {lane_3}",
            (20, 150),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        signal_text = f"""
Lane 1 Green Time: {current_signal['lane_1']} sec

Lane 2 Green Time: {current_signal['lane_2']} sec

Lane 3 Green Time: {current_signal['lane_3']} sec
"""

        yield (
            rgb_frame,
            current_analysis,
            current_alert,
            signal_text
        )

    cap.release()


with gr.Blocks(
    title="AdaptiveFlow",
    theme=gr.themes.Soft()
) as demo:

    gr.Markdown(
        """
# 🚦 AdaptiveFlow

### AI Traffic Management System

YOLOv8 • OpenCV • LangChain • GPT-OSS
"""
    )

    with gr.Row():

        video_output = gr.Image(
            label="Live Traffic Monitoring",
            height=800
        )

        with gr.Column():

            analysis_box = gr.Textbox(
                label="Traffic Analysis",
                lines=8
            )

            alert_box = gr.Textbox(
                label="Police Alert",
                lines=8
            )

            signal_box = gr.Textbox(
                label="Adaptive Signal Timing",
                lines=8
            )

    gr.Markdown("### Optional: Upload Your Own Traffic Video")

    video_input = gr.Video(
        label="Traffic Video",
        height=250
    )

    start_btn = gr.Button(
        "Start Monitoring",
        variant="primary",
        size="lg"
    )

    start_btn.click(
        fn=process_video,
        inputs=[video_input],
        outputs=[
            video_output,
            analysis_box,
            alert_box,
            signal_box
        ]
    )

if __name__ == "__main__":

    demo.launch(
        share=True
    )
