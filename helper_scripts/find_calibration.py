
from pathlib import Path

data_folder = Path("data/obj_det_box")

keywords = [
    "camera",
    "calib",
    "intrinsic",
    "config",
    "info",
    "readme"
]

print("Searching dataset files...\n")

for path in data_folder.rglob("*"):

    if path.is_file():
        if any(word in path.name.lower() for word in keywords):
            print(path)
