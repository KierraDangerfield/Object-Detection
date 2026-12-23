"""from pathlib import Path

folder = Path("data/raw_obj_det_box/slow")

for item in sorted(folder.iterdir()):
    print(item.name)"""


"""from pathlib import Path

folder = Path("data/raw_obj_det_box/slow")

for filename in ["associations.txt", "mocap_cam_diff.txt", "groundtruth.txt"]:
    path = folder / filename

    print(f"\n--- {filename} ---")

    with open(path, "r") as file:
        for i, line in enumerate(file):
            if i == 10:
                break
            print(line.strip())"""


"""from pathlib import Path

folder = Path("data/raw_obj_det_box/slow")

extensions = {".yaml", ".yml", ".xml", ".json", ".ini", ".cfg"}

for path in folder.rglob("*"):
    if path.is_file() and (
        path.suffix.lower() in extensions
        or "calib" in path.name.lower()
        or "camera" in path.name.lower()
        or "intrinsic" in path.name.lower()
    ):
        print(path)"""

"""import cv2
import numpy as np

depth_path = "data/raw_obj_det_box/slow/depth/1324642844.446357.png"

depth = cv2.imread(depth_path, cv2.IMREAD_UNCHANGED)

print("Image loaded:", depth is not None)

if depth is not None:
    print("Shape:", depth.shape)
    print("Data type:", depth.dtype)
    print("Minimum:", np.min(depth))
    print("Maximum:", np.max(depth))
    print("Average:", np.mean(depth))
    print("Unique values (first 20):", np.unique(depth)[:20])"""

"""import cv2
import numpy as np

# Load original PNG depth
raw_depth = cv2.imread(
    "data/raw_obj_det_box/slow/depth/1324642844.446357.png",
    cv2.IMREAD_UNCHANGED
)

# Load corresponding extracted ROS bag depth
bag_depth = cv2.imread(
    "output/rgbd_frames/depth/depth_000000.exr",
    cv2.IMREAD_UNCHANGED
)

print("Original PNG:", raw_depth.shape, raw_depth.dtype)
print("ROS bag EXR:", bag_depth.shape, bag_depth.dtype)

# Convert original depth using the suspected scale
converted_depth = raw_depth.astype(np.float32) / 5000.0

# Compare valid pixels
valid = (
    (raw_depth > 0) &
    np.isfinite(bag_depth) &
    (bag_depth > 0)
)

difference = np.abs(converted_depth[valid] - bag_depth[valid])

print("\nValid matching pixels:", np.sum(valid))
print("Mean absolute difference:", np.mean(difference))
print("Maximum absolute difference:", np.max(difference))

print("\nSample pixel comparison:")
print("Original PNG:", raw_depth[200, 300])
print("Converted PNG:", converted_depth[200, 300])
print("ROS bag EXR:", bag_depth[200, 300])"""

"""from pathlib import Path

project = Path(".")

for path in project.rglob("ObjectData.msg"):
    print(path)

for path in project.rglob("*"):
    if "objectmapping" in path.name.lower():
        print(path)  """  


from pathlib import Path

project = Path(".")

for pattern in ["package.xml", "CMakeLists.txt", "*.launch"]:
    print(f"\nSearching for {pattern}")

    for path in project.rglob(pattern):
        print(path)