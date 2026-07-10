# Real-Time Object Detection and Tracking

## Project Description

This project performs real-time object detection and tracking using a webcam. It uses the YOLOv8 model for object detection and ByteTrack for assigning a unique tracking ID to each detected object.

The system detects multiple objects such as persons, bottles, laptops, keyboards, mobile phones, and more, displaying bounding boxes, object labels, confidence scores, and tracking IDs in real time.

---

## Features

- Real-time webcam input
- Object detection using YOLOv8
- Object tracking using ByteTrack
- Bounding boxes around detected objects
- Object labels with confidence score
- Unique tracking ID for each object
- Live video display

---

## Technologies Used

- Python
- OpenCV
- Ultralytics YOLOv8
- ByteTrack
- NumPy
- VS Code
- Anaconda

---

## Project Structure

```
Object_Detection_Tracking/
│── main.py
│── requirements.txt
│── README.md
│── yolov8n.pt
```

---

## Installation

1. Clone or download this project.

2. Create a Conda environment.

```
conda create -n object_tracking python=3.13
```

3. Activate the environment.

```
conda activate object_tracking
```

4. Install the required libraries.

```
pip install -r requirements.txt
```

---

## Run the Project

```
python main.py
```

The webcam will open and begin detecting and tracking objects in real time.

---

## Output

The application displays:

- Bounding boxes
- Object labels
- Confidence scores
- Tracking IDs

Example:

```
ID: 5
Bottle
Confidence: 0.92
```

---

## Future Improvements

- Save output video
- FPS counter
- Object counting
- Custom-trained YOLO model
- GUI interface

---

## Author

Drashti Patel

B.Tech Artificial Intelligence and Machine Learning