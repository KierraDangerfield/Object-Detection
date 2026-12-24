#libraries 
import os
os.environ["OPENCV_IO_ENABLE_OPENEXR"] = "1"

import cv2
import numpy as np
from pathlib import Path
from ultralytics import YOLO
from ultralytics import YOLOWorld


# Project root directory
ROOT = Path(__file__).resolve().parents[1]

# RGB-D dataset directory
rgbd_dir = ROOT / "output" / "rgbd_frames"

# Frame number
frame_id = 100

# Matching image paths
rgb_path = rgbd_dir / "rgb" / f"rgb_{frame_id:06d}.png"

depth_path = rgbd_dir / "depth" / f"depth_{frame_id:06d}.exr"

#load images
rgb_frame = cv2.imread(str(rgb_path))

depth_frame = cv2.imread(
    str(depth_path),
    cv2.IMREAD_UNCHANGED
)

if rgb_frame is None or depth_frame is None:
    raise RuntimeError("Failed to load RGB-D pair.")

#verify 
print("RGB shape:", rgb_frame.shape)
print("RGB dtype:", rgb_frame.dtype)

print("Depth shape:", depth_frame.shape)
print("Depth dtype:", depth_frame.dtype)

print("Matching dimensions:",
      rgb_frame.shape[:2] == depth_frame.shape)

# Load YOLO model
#model = YOLO("models/yolo26n.pt")
model = YOLOWorld(
    str(ROOT / "models" / "yolov8s-worldv2.pt")
)

model.set_classes(["cardboard box"])

results = model.predict(
    rgb_frame,
    conf=0.25,
    verbose=False
)

# Draw bounding boxes and labels
annotated_frame = results[0].plot()

# Extract bounding boxes
boxes = results[0].boxes

print("\nNumber of detections:", len(boxes))

for box in boxes:
    class_id = int(box.cls.item())
    class_name = model.names[class_id]
    confidence = box.conf.item()
    coordinates = box.xyxy[0].tolist()

    # Extract bounding box coordinates
    x1, y1, x2, y2 = coordinates

    # Calculate center pixel
    u = round((x1 + x2) / 2)
    v = round((y1 + y2) / 2)

    # Ensure pixel coordinates are within image boundaries
    height, width = depth_frame.shape

    u = int(np.clip(u, 0, width - 1))
    v = int(np.clip(v, 0, height - 1))

    # Retrieve depth at the center pixel
    depth_value = float(depth_frame[v, u])

    # Draw a red circle at the bounding box center
    cv2.circle(
        annotated_frame,
        (u, v),
        5,
        (0, 0, 255),
        -1
    )

    # Display center coordinates
    cv2.putText(
        annotated_frame,
        f"({u}, {v})",
        (u + 10, v),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 0, 255),
        2
    )

    print(f"\nObject: {class_name}")
    print(f"Confidence: {confidence:.2f}")
    print(f"Bounding box: {coordinates}")
    print(f"Center pixel (u, v): ({u}, {v})")
    print(f"Depth: {depth_value:.3f} meters")

    # Display depth measurement
    cv2.putText(
        annotated_frame,
        f"Depth: {depth_value:.3f} m",
        (u + 10, v + 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 0, 255),
        2
    )

#display rbg image 

# Display original and annotated images
cv2.imshow("Original RGB Frame", rgb_frame)
cv2.imshow("YOLO Detections", annotated_frame)

cv2.waitKey(0)
cv2.destroyAllWindows()