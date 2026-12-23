
from pathlib import Path
from rosbags.highlevel import AnyReader
import numpy as np
import cv2
import csv

# Dataset location
bag_path = Path("data/obj_det_box/box_testdata_slow.bag")

# Output folders
rgb_folder = Path("output/rgbd_frames/rgb")
depth_folder = Path("output/rgbd_frames/depth")

rgb_folder.mkdir(parents=True, exist_ok=True)
depth_folder.mkdir(parents=True, exist_ok=True)

with AnyReader([bag_path]) as reader:

    connections = [
        connection
        for connection in reader.connections
        if connection.topic == "object_data"
    ]

    frame_number = 0

    with open(
        "output/rgbd_frames/timestamps.csv",
        "w",
        newline=""
    ) as csvfile:

        writer = csv.writer(csvfile)
        writer.writerow([
            "frame_number",
            "timestamp_ns"
        ])

        for connection, timestamp, rawdata in reader.messages(
            connections=connections
        ):

            msg = reader.deserialize(
                rawdata,
                connection.msgtype
            )

            rgb_msg = msg.image_rgb
            depth_msg = msg.image_depth

            # Confirm matching image dimensions
            if (
                rgb_msg.width != depth_msg.width
                or rgb_msg.height != depth_msg.height
            ):
                print("Skipping mismatched frame")
                continue

            # Extract RGB image, respecting row stride
            rgb_rows = np.frombuffer(
                rgb_msg.data,
                dtype=np.uint8
            ).reshape(rgb_msg.height, rgb_msg.step)

            rgb = rgb_rows[
                :, :rgb_msg.width * 3
            ].reshape(
                rgb_msg.height,
                rgb_msg.width,
                3
            )

            # Extract depth image
            depth_dtype = (
                ">f4" if depth_msg.is_bigendian else "<f4"
            )

            depth_rows = np.frombuffer(
                depth_msg.data,
                dtype=np.uint8
            ).reshape(
                depth_msg.height,
                depth_msg.step
            )

            depth = np.ndarray(
                shape=(depth_msg.height, depth_msg.width),
                dtype=depth_dtype,
                buffer=depth_rows,
                strides=(depth_msg.step, 4)
            ).astype(np.float32)

            # Save RGB image
            rgb_path = rgb_folder / f"rgb_{frame_number:06d}.png"

            cv2.imwrite(
                str(rgb_path),
                cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
            )

            # Save original numerical depth as 32-bit float
            depth_path = depth_folder / f"depth_{frame_number:06d}.exr"

            cv2.imwrite(
                str(depth_path),
                depth
            )

            # Save timestamp
            writer.writerow([
                frame_number,
                timestamp
            ])

            frame_number += 1

            if frame_number % 100 == 0:
                print(f"Extracted {frame_number} RGB-D pairs")

    print(f"Finished! Extracted {frame_number} pairs.")
