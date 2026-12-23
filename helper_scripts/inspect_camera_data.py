
from pathlib import Path
from rosbags.highlevel import AnyReader

bag_path = Path(
    "data/obj_det_box/box_testdata_slow.bag"
)

with AnyReader([bag_path]) as reader:

    connections = [
        c for c in reader.connections
        if c.topic == "object_data"
    ]

    for connection, timestamp, rawdata in reader.messages(
        connections=connections
    ):

        msg = reader.deserialize(
            rawdata,
            connection.msgtype
        )

        print("Dataset constant:", msg.constant)
        print("Constant:", msg.constant)
        print("Reciprocal:", 1.0 / msg.constant)

        print("\nReference board pose:")
        print("Position:", msg.reference_board_pose.pose.position)
        print("Orientation:", msg.reference_board_pose.pose.orientation)

        print("\nReference camera pose:")
        print("Position:", msg.reference_camera_pose.pose.position)
        print("Orientation:", msg.reference_camera_pose.pose.orientation)

        print(
            "RGB frame ID:",
            msg.image_rgb.header.frame_id
        )

        print(
            "Depth frame ID:",
            msg.image_depth.header.frame_id
        )

        print(
            "Camera pose frame:",
            msg.reference_camera_pose.header.frame_id
        )

        print(
            "Camera position:",
            msg.reference_camera_pose.pose.position
        )

        break
