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
out_detections = cv2.VideoWriter('output/output.mp4', fourcc, fps, (width, height))
out_depth = cv2.VideoWriter('depth/depth.mp4', fourcc, fps, (width, height))

redwood_rgbd = o3d.data.SampleRedwoodRGBDImages()
#depth_raw = o3d.io.read_image(redwood_rgbd.depth_paths[0])
"""color_raw = o3d.io.read_image(redwood_rgbd.color_paths[0])
depth_raw = o3d.io.read_image(redwood_rgbd.depth_paths[0])
rgbd_image = o3d.geometry.RGBDImage.create_from_color_and_depth(
    color_raw, depth_raw)"""

while cap.isOpened():
    ok, frame = cap.read()
    if not ok:
        break

    # Reuse tracks from the previous frame
    result = model.track(frame, persist=True, tracker="tracking/custom_bytetrack.yaml")[0]  
    
    #Draw detections 
    annotated_frame = result.plot()

    # Convert depth data into a viewable image
    depth_visual = cv2.normalize(
        depth_frame, None, 0, 255, cv2.NORM_MINMAX
    ).astype("uint8")

    # Convert grayscale depth visualization to 3 channels
    depth_visual = cv2.cvtColor(
        depth_visual, cv2.COLOR_GRAY2BGR
    )

    ## Save the annotated frame
    # detections
    out_detections.write(annotated_frame)
    # depth
    out_depth.write(depth_visual)
    

    #show
    cv2.imshow("Tracking", annotated_frame)

    #break
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
out_detections.release()
out_depth.release()
cv2.destroyAllWindows()