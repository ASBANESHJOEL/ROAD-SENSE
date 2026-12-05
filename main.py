import cv2 as cv
from ultralytics import YOLO


cars = set()
bikes = set()
bus = set()
truck = set()

vdo = cv.VideoCapture('Dataset/traffic_vdo.mp4')

model=YOLO('yolov8n.pt')

while cv.waitKey(1) != ord('x'):
    _ , frame = vdo.read()

    
    vehicle_detection = model.track(frame,persist=True,tracker="bytetrack.yaml",verbose=False)
    boxes = vehicle_detection[0].boxes
    if boxes.id is not None:

        track_ids = boxes.id.int().cpu().tolist()

        for box, track_id in zip(boxes , track_ids):

            x1,y1,x2,y2 = map(int, box.xyxy[0].tolist())

            confidence = float(box.conf[0])
            class_id = int(box.cls[0])

            class_name = vehicle_detection[0].names[class_id]

            if class_id in [2,3,5,7]:

                cv.rectangle(frame, (x1,y1),(x2,y2),(0,0,255),3)

                label = f"{class_name} ID:{track_id} {confidence:.2f}"

                cv.putText(frame,label,(x1,max(y1-10,20)),cv.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)

                if class_id == 2:
                    cars.add(track_id)
                elif class_id == 3:
                    bikes.add(track_id)
                elif class_id == 5:
                    bus.add(track_id)
                elif class_id == 7:
                    truck.add(track_id)


    cv.imshow("Vehicle Detection",frame)

print(f'Cars : {len(cars)}')
print(f'Bike : {len(bikes)}')
print(f'Bus : {len(bus)}')
print(f'Truck : {len(truck)}')

cv.waitKey(20)
vdo.release()
cv.destroyAllWindows()