# 🚦 AdaptiveFlow - AI Traffic Management System

AdaptiveFlow is an AI-powered traffic management system that uses Computer Vision, Traffic Analytics, Large Language Models, and Voice Alerts to analyze traffic density and generate intelligent traffic recommendations in real time.

---

## Features

### 🚗 Vehicle Detection

* YOLOv8-based vehicle detection
* Detects:

  * Cars
  * Buses
  * Trucks
  * Motorcycles

### 🎯 Vehicle Tracking

* Unique vehicle IDs using YOLO tracking
* Prevents duplicate counting

### 🛣 Lane Density Analysis

* Frame divided into three virtual lanes
* Calculates vehicle density per lane in real time

### 🚦 Adaptive Signal Timing

* Signal timings are generated dynamically based on traffic density
* Green signal allocation proportional to lane congestion
* Recalculated every 60 seconds

### 🤖 AI Traffic Analyst

* Analyzes lane congestion
* Identifies most and least congested lanes
* Determines overall traffic conditions

### 🚨 AI Alert Generation

* Generates traffic police alerts using LangChain and GPT-OSS
* Priority-based alert generation:

  * NORMAL
  * WARNING
  * CRITICAL

### 🔊 Voice Alerts

* Converts AI-generated alerts into spoken announcements
* Automatic voice notifications every signal cycle

---

## Tech Stack

### Computer Vision

* Python
* OpenCV
* Ultralytics YOLOv8

### AI / LLM

* LangChain
* OpenRouter
* GPT-OSS 120B

### Voice System

* pyttsx3

### Utilities

* python-dotenv

---

## Project Architecture

Traffic Video / Camera

↓

YOLOv8 Detection

↓

Vehicle Tracking

↓

Lane Density Analysis

↓

Adaptive Signal Timing

↓

Traffic Analyst Agent

↓

Alert Agent

↓

Voice Alert System

↓

Traffic Police Notification

---

## Folder Structure

```text
signal-ai/

├── agents/
│   ├── traffic_analyst.py
│   └── alert_agent.py
│
├── LLM/
│   └── llm.py
│
├── src/
│   ├── lane.py
│   └── signal_time.py
│
├── data/
│   └── traffic.mp4
│
├── voice.py
├── requirements.txt
└── yolov8n.pt
```

## Signal Timing Logic

Total signal cycle:

```text
180 seconds
```

Formula:

```text
green_time =
(lane_vehicles / total_vehicles)
× 180
```

Minimum green time:

```text
20 seconds
```

Example:

```text
Lane 1 = 2 vehicles
Lane 2 = 9 vehicles
Lane 3 = 10 vehicles

Total = 21
```

Generated timings:

```text
Lane 1 → 20 sec
Lane 2 → 77 sec
Lane 3 → 85 sec
```

---

## Installation

```bash
git clone https://github.com/mewbemonk/ai-traffic-management-system.git

cd signal-ai

pip install -r requirements.txt
```

Create `.env`

---

## Run

```bash
python -m src.lane
```

---

## Current Capabilities

* Real-time vehicle detection
* Real-time tracking
* Lane density estimation
* Adaptive signal timing
* AI-powered traffic analysis
* AI-generated traffic alerts
* Voice announcements

---

## Future Scope

### 🚑 Emergency Vehicle Detection

Detect:

* Ambulance
* Fire Truck
* Police Vehicle

Generate:

* Emergency alerts
* Priority lane clearance recommendations

### 📢 Public Announcement System

Convert police alerts into public announcements:

Example:

```text
Attention Please.

Heavy congestion has been detected ahead.
Drivers are requested to maintain lane discipline.
```

### 📹 Live CCTV Integration

Replace video files with:

* CCTV streams
* RTSP feeds
* IP cameras
* Traffic monitoring cameras

---

## Resume Description

Built AdaptiveFlow, an AI-powered traffic management system using YOLOv8, OpenCV, LangChain, and GPT-OSS. The system performs real-time vehicle detection, lane density estimation, adaptive signal timing, AI-generated traffic alerts, and automated voice announcements from live traffic feeds.
