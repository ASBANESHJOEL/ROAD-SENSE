# RoadSense Lite 🚗

RoadSense Lite is a small computer vision project that detects, tracks, and counts road vehicles in a traffic video using **YOLOv8** and **ByteTrack**. It uses OpenCV to read and display video frames, draw custom bounding boxes, and show each tracked object's class, tracking ID, and confidence score.

## Features

- Detects objects in a traffic video with the pretrained YOLOv8n model.
- Filters detections to four vehicle categories: cars, motorcycles, buses, and trucks.
- Draws custom bounding boxes and labels with OpenCV.
- Tracks objects across consecutive frames using Ultralytics' ByteTrack integration.
- Displays a tracking ID for each tracked detection.
- Counts distinct tracking IDs per vehicle category using Python sets.

## Tech stack

- Python
- OpenCV
- Ultralytics YOLOv8
- ByteTrack

## Repository structure

```text
ROAD-SENSE/
├── Dataset/
│   └── traffic_vdo.mp4
├── main.py
├── yolov8n.pt
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/ASBANESHJOEL/ROAD-SENSE.git
cd ROAD-SENSE
```

### 2. Install dependencies

Using pip:

```bash
python -m pip install opencv-python ultralytics
```

Or, if you use [uv](https://docs.astral.sh/uv/):

```bash
uv add opencv-python ultralytics
```

The repository includes the `yolov8n.pt` model weights and the sample traffic video under `Dataset/`.

## Run

With Python:

```bash
python main.py
```

With uv:

```bash
uv run main.py
```

The program opens a window named **Vehicle Detection**. Press **x** to stop processing. When the video finishes, the program prints the number of distinct tracking IDs recorded for each vehicle category in the terminal.

## Vehicle classes

The project uses the class IDs from the COCO classes supported by the pretrained YOLOv8n model:

| Class ID | Category |
|---:|---|
| 2 | Car |
| 3 | Motorcycle |
| 5 | Bus |
| 7 | Truck |

## How it works

1. **Read video frames:** OpenCV reads frames from `Dataset/traffic_vdo.mp4`.
2. **Detect and track:** YOLOv8 runs with `model.track()`, using `bytetrack.yaml` and `persist=True` to maintain tracker state across consecutive frames.
3. **Get tracking IDs:** The tracking IDs are read from the result boxes and paired with their corresponding detections.
4. **Filter vehicle classes:** Only car, motorcycle, bus, and truck detections are processed.
5. **Annotate frames:** OpenCV draws a bounding box and a label containing the class, tracking ID, and confidence.
6. **Count IDs:** Each category has a Python set. Adding an already-seen ID does not create a duplicate, and the final count is the size of that set.

## Current scope and limitations

- This version processes the sample video included in the repository; it is not yet a live traffic-camera application.
- The reported totals are **unique tracker IDs observed during this video**, not guaranteed ground-truth counts of real-world vehicles. If a tracker loses an object and later assigns it a new ID, the same physical vehicle may be counted more than once.
- Tracking IDs are temporary within a tracking run; they are not permanent vehicle identities.
- The current version reports category totals in the terminal. Virtual-line crossing counts and direction-based counting are not implemented yet.

## Roadmap

- [x] YOLOv8 vehicle/object detection
- [x] Custom bounding boxes and labels
- [x] ByteTrack multi-object tracking
- [x] Per-category counting with unique tracking IDs
- [ ] Virtual line-crossing vehicle counter
- [ ] Direction-based counting
- [ ] Save annotated output video
- [ ] Improve project documentation and visual demo

## Acknowledgements

- [Ultralytics](https://docs.ultralytics.com/) for YOLO and its tracking integration.
- [OpenCV](https://opencv.org/) for video processing and visualization.
