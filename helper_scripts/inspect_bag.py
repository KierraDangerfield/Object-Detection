
from pathlib import Path
from rosbags.highlevel import AnyReader

bag_path = Path(
    "data/obj_det_box/box_testdata_slow.bag"
)

with AnyReader([bag_path]) as reader:

    print("Bag file opened successfully!")
    print("\nTopics and message types:")

    for connection in reader.connections:
        print("----------------------------")
        print("Topic:", connection.topic)
        print("Message type:", connection.msgtype)
