from pathlib import Path

folder = Path("data/raw_obj_det_box/slow")

keywords = [
    "camera",
    "calib",
    "intrinsic",
    "depth"
]

for path in folder.rglob("*"):
    if path.is_file():
        if any(k in path.name.lower() for k in keywords):
            print(path)