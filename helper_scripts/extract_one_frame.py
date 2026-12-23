
from pathlib import Path
from rosbags.highlevel import AnyReader
import numpy as np
import cv2

# Path to your ROS bag
bag_path = Path("data/obj_det_box/box_testdata_slow.bag")

with AnyReader([bag_path]) as reader:

    # Find the object_data topic
    connections = [
        connection
        for connection in reader.connections
        if connection.topic == "object_data"
    ]

    # Read messages from the topic
    for connection, timestamp, rawdata in reader.messages(
        connections=connections
    ):

        # Deserialize the message
        msg = reader.deserialize(rawdata, connection.msgtype)

        # Extract RGB and depth image messages
        rgb_msg = msg.image_rgb
        depth_msg = msg.image_depth

        # Inspect image information
        print("RGB encoding:", rgb_msg.encoding)
        print("Depth encoding:", depth_msg.encoding)

        print("RGB dimensions:", rgb_msg.width, rgb_msg.height)
        print("Depth dimensions:", depth_msg.width, depth_msg.height)

        # Convert RGB data into a NumPy array
        rgb = np.frombuffer(
            rgb_msg.data,
            dtype=np.uint8
        ).reshape(
            rgb_msg.height,
            rgb_msg.width,
            3
        )

        # Convert depth data into a NumPy array
        depth = np.frombuffer(
            depth_msg.data,
            dtype=np.float32
        ).reshape(
            depth_msg.height,
            depth_msg.width
        )

        # Inspect depth values
        valid_depth = depth[np.isfinite(depth) & (depth > 0)]

        print("Depth data type:", depth.dtype)
        print("Minimum depth:", np.min(valid_depth), "meters")
        print("Maximum depth:", np.max(valid_depth), "meters")
        print("Average depth:", np.mean(valid_depth), "meters")
        print("Number of valid pixels:", len(valid_depth))

        # Convert RGB to BGR for OpenCV display
        rgb_display = cv2.cvtColor(
            rgb,
            cv2.COLOR_RGB2BGR
        )

        # Create depth visualization
        # Identify valid depth measurements
        valid = np.isfinite(depth) & (depth > 0)

        # Create an empty visualization
        depth_visual = np.zeros(depth.shape, dtype=np.uint8)

        # Normalize valid measurements
        if np.any(valid):
            min_depth, max_depth = np.percentile(
                depth[valid], [2, 98]
            )

            normalized = np.clip(
                (depth - min_depth) / (max_depth - min_depth),
                0,
                1
            )

            depth_visual[valid] = (
                normalized[valid] * 255
            ).astype(np.uint8)

        # Apply color map
        depth_colormap = cv2.applyColorMap(
            depth_visual,
            cv2.COLORMAP_JET
        )

        # Display both images
        cv2.imshow("RGB Frame", rgb_display)
        cv2.imshow("Depth Color Map", depth_colormap)

        print("Press any key to close the images.")

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        # Only extract the first matching pair
        break