from pathlib import Path
from rosbags.highlevel import AnyReader

bag_path = Path("data/obj_det_box/box_testdata_slow.bag")

with AnyReader([bag_path]) as reader:
    for connection in reader.connections:
        print("Topic:", connection.topic)
        print("Message type:", connection.msgtype)

        # Access the field definitions from typestore instead of message_types
        msg_definition = reader.typestore.fielddefs.get(connection.msgtype)

        print("\nMessage fields:")

        if msg_definition:
            _, fields = msg_definition

            for field_name, field_type in fields:
                print(f"  Field: {field_name:<25} Type: {field_type[1]}")

        print("-" * 60)