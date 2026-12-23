
from pathlib import Path
from rosbags.highlevel import AnyReader

bag_path = Path(
    "data/obj_det_box/box_testdata_slow.bag"
)

with AnyReader([bag_path]) as reader:

    print("Topics in dataset:\n")

    for connection in reader.connections:
        print(
            "Topic:", connection.topic,
            "| Type:", connection.msgtype
        )
