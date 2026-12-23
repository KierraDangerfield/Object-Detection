
from pathlib import Path
import numpy as np
import cv2

rgb_folder = Path("output/rgbd_frames/rgb")
depth_folder = Path("output/rgbd_frames/depth")

# Select one matching pair
rgb_path = rgb_folder / "rgb_000100.png"
depth_path = depth_folder / "depth_000100.exr"

# Load images
rgb = cv2.imread(str(rgb_path))
depth = cv2.imread(
    str(depth_path),
    cv2.IMREAD_UNCHANGED
)

if rgb is None:
    raise RuntimeError("Could not load RGB image")

if depth is None:
    raise RuntimeError("Could not load depth image")

print("RGB shape:", rgb.shape)
print("Depth shape:", depth.shape)
print("Depth data type:", depth.dtype)

# Inspect valid depth values
valid = np.isfinite(depth) & (depth > 0)

print("Valid depth pixels:", np.count_nonzero(valid))

if np.any(valid):
    print("Minimum depth:", depth[valid].min(), "meters")
    print("Maximum depth:", depth[valid].max(), "meters")

# Display RGB and depth
depth_visual = np.zeros(depth.shape, dtype=np.uint8)

if np.any(valid):
    low, high = np.percentile(depth[valid], [2, 98])

    if high > low:
        depth_visual[valid] = (
            np.clip(
                (depth[valid] - low) / (high - low),
                0, 1
            ) * 255
        ).astype(np.uint8)

depth_colormap = cv2.applyColorMap(
    depth_visual,
    cv2.COLORMAP_JET
)

cv2.imshow("RGB", rgb)
cv2.imshow("Depth", depth_colormap)

cv2.waitKey(0)
cv2.destroyAllWindows()
