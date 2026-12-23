
from pathlib import Path
import csv
import cv2
import numpy as np

# --------------------------------------------------
# 1. File locations
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

RGB_FOLDER = PROJECT_DIR / "output/rgbd_frames/rgb"
DEPTH_FOLDER = PROJECT_DIR / "output/rgbd_frames/depth"
TIMESTAMP_FILE = PROJECT_DIR / "output/rgbd_frames/timestamps.csv"

# --------------------------------------------------
# 2. Load timestamps
# --------------------------------------------------

timestamps = {}

with open(TIMESTAMP_FILE, "r", newline="") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        frame_number = int(row["frame_number"])
        timestamp_ns = int(row["timestamp_ns"])

        timestamps[frame_number] = timestamp_ns

# --------------------------------------------------
# 3. Find matching RGB-D frames
# --------------------------------------------------

frame_numbers = sorted(timestamps.keys())

print("Frames available:", len(frame_numbers))

# Check that matching files exist
valid_frames = []

for number in frame_numbers:

    rgb_path = RGB_FOLDER / f"rgb_{number:06d}.png"
    depth_path = DEPTH_FOLDER / f"depth_{number:06d}.exr"

    if rgb_path.exists() and depth_path.exists():
        valid_frames.append(number)

print("Matching RGB-D pairs:", len(valid_frames))

if not valid_frames:
    raise RuntimeError("No matching RGB-D frames found.")

# --------------------------------------------------
# 4. Playback settings
# --------------------------------------------------

frame_index = 0
paused = False

# --------------------------------------------------
# 5. Playback loop
# --------------------------------------------------

while frame_index < len(valid_frames):

    number = valid_frames[frame_index]

    rgb_path = RGB_FOLDER / f"rgb_{number:06d}.png"
    depth_path = DEPTH_FOLDER / f"depth_{number:06d}.exr"

    # Load matching images
    rgb = cv2.imread(str(rgb_path), cv2.IMREAD_COLOR)

    depth = cv2.imread(
        str(depth_path),
        cv2.IMREAD_UNCHANGED
    )

    if rgb is None or depth is None:
        print(f"Could not load frame {number}")
        frame_index += 1
        continue

    # --------------------------------------------------
    # 6. Create depth visualization
    # --------------------------------------------------

    valid = np.isfinite(depth) & (depth > 0)

    depth_visual = np.zeros(depth.shape, dtype=np.uint8)

    if np.any(valid):

        low, high = np.percentile(
            depth[valid],
            [2, 98]
        )

        if high > low:

            normalized = np.clip(
                (depth - low) / (high - low),
                0,
                1
            )

            depth_visual[valid] = (
                normalized[valid] * 255
            ).astype(np.uint8)

    depth_colormap = cv2.applyColorMap(
        depth_visual,
        cv2.COLORMAP_JET
    )

    # --------------------------------------------------
    # 7. Add frame information
    # --------------------------------------------------

    frame_text = (
        f"Frame: {number} / {len(valid_frames) - 1}"
    )

    cv2.putText(
        rgb,
        frame_text,
        (15, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    cv2.putText(
        depth_colormap,
        frame_text,
        (15, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    # Display both windows
    cv2.imshow("RGB Playback", rgb)
    cv2.imshow("Depth Playback", depth_colormap)

    # --------------------------------------------------
    # 8. Calculate playback timing
    # --------------------------------------------------

    if frame_index < len(valid_frames) - 1:

        current_number = valid_frames[frame_index]
        next_number = valid_frames[frame_index + 1]

        current_time = timestamps[current_number]
        next_time = timestamps[next_number]

        delay = int(
            (next_time - current_time) / 1_000_000
        )

        # Prevent invalid or excessively long waits
        delay = max(1, min(delay, 1000))

    else:
        delay = 33

    # --------------------------------------------------
    # 9. Keyboard controls
    # --------------------------------------------------

    if paused:

        key = cv2.waitKey(0) & 0xFF

        if key == ord(" "):
            paused = False

        elif key == ord("n"):
            frame_index += 1

        elif key == ord("r"):
            frame_index = 0
            paused = False

        elif key == ord("q"):
            break

    else:

        key = cv2.waitKey(delay) & 0xFF

        if key == ord(" "):
            paused = True

        elif key == ord("n"):
            paused = True
            frame_index += 1

        elif key == ord("r"):
            frame_index = 0

        elif key == ord("q"):
            break

        else:
            frame_index += 1

# --------------------------------------------------
# 10. Close windows
# --------------------------------------------------

cv2.destroyAllWindows()

print("RGB-D playback finished.")
