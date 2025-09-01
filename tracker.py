#This program does object tracking on a video using YOLO11-OBB model and returns tracking data.
#It requires ultralytics package and a YOLO model file.

import os
import numpy as np
from ultralytics import YOLO
from collections import defaultdict
import config
import utils

#This function extracts tracking data from a video file using a YOLO model.
def extract_tracking_data(video_path, scene_id):
    if not os.path.exists(config.YOLO_MODEL_PATH):
        print(f"  Error: YOLO model not found at {config.YOLO_MODEL_PATH}")
        return None

    model = YOLO(config.YOLO_MODEL_PATH)

    try:
        results_stream = model.track(
            video_path, stream=True, tracker=config.TRACKER_CONFIG_PATH,
            classes=config.YOLO_CLASSES, conf=config.YOLO_CONF, verbose=False
        )
    except Exception as e:
        print(f"  Error initializing tracker. Ensure '{config.TRACKER_CONFIG_PATH}' exists.")
        print(f"  Underlying error: {e}")
        return None

    per_frame_data = defaultdict(dict)
    frame_count = 0
    total_detections = 0

    #Process each frame's results.
    for frame_idx, result in enumerate(results_stream, 1):
        frame_count = frame_idx
        if hasattr(result, 'obb') and result.obb is not None:
            for box in result.obb:
                track_id = getattr(box, 'id', None)
                if track_id is not None:
                    track_id = int(track_id.item())
                    corners = utils.extract_obb_corners(box)
                    center = [np.mean([c[0] for c in corners]), np.mean([c[1] for c in corners])]
                    per_frame_data[frame_idx][track_id] = {"center": center, "obb": corners}
                    total_detections += 1

        if frame_idx % 100 == 0:
            print(f"  ... processed frame {frame_idx}")

    print(f"  Finished processing {frame_count} frames.")

    if not total_detections:
        print("  Diagnostic: No valid tracks were detected.")
        return None

    return per_frame_data