# RoadSense Lite 🚗

RoadSense Lite is a computer vision project that detects, tracks, and counts road vehicles in traffic footage using **YOLOv8**, **ByteTrack**, and **OpenCV**.

## Features

- Detects vehicles using the pretrained YOLOv8n model.
- Identifies cars, motorcycles, buses, and trucks.
- Draws custom bounding boxes and labels using OpenCV.
- Tracks vehicles across video frames with ByteTrack.
- Displays each tracked vehicle's class, tracking ID, and confidence score.
- Counts distinct tracking IDs for each vehicle category using Python sets.

## Output

The current version displays annotated traffic footage with vehicle bounding boxes, class labels, confidence scores, and ByteTrack IDs.

![RoadSense Lite vehicle tracking output](assets/roadsense-tracking-output.jpg)

## Tech Stack

- Python
- OpenCV
- Ultralytics YOLOv8
- ByteTrack
