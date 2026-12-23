import cv2
from ultralytics import YOLO
import numpy as np
import open3d as o3d
#print(o3d.__version__)
"""
=== TECH STACK ===
model: yolo26n
tracker: bytetrack --> custom_bytetrack.yaml
persist: True
"""

model = YOLO("models/yolo26n.pt")
cap = cv2.VideoCapture("data/people-walking-park.mp4")

#dimensions of the video
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))    
fps = cap.get(cv2.CAP_PROP_FPS)

#Writer that takes in mp4 videos and out to direct to folde that you want it saved to
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output/output.mp4', fourcc, fps, (width, height))

while cap.isOpened():
    ok, frame = cap.read()
    if not ok:
        break

    # Reuse tracks from the previous frame
    result = model.track(frame, persist=True, tracker="tracking/custom_bytetrack.yaml")[0]  
    
    #Draw detections 
    annotated_frame = result.plot()


    #Save the annotated frame
    out.write(annotated_frame)

    #show
    cv2.imshow("Tracking", annotated_frame)

    #break
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
out.release()
cv2.destroyAllWindows()