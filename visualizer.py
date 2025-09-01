#This program visualizes the tracking results on the original videos.

import os
import cv2
import json
import numpy as np
import colorsys
from collections import defaultdict
import config

#Generate a distinct color for each track ID.
def get_color_for_id(item_id):
    hue = (int(item_id) * 0.6180339887) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.9, 0.95)
    return (int(b * 255), int(g * 255), int(r * 255))

#Visualize tracking results for a single scene.
def visualize_tracks_for_scene(video_path, tracks_json_path, scene_id):
    print(f"  Starting video generation for {scene_id}...")
    scene_vis_dir = os.path.join(config.VISUALIZATION_DIR, scene_id)
    os.makedirs(scene_vis_dir, exist_ok=True)

    try:
        with open(tracks_json_path, 'r') as f:
            tracking_data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        print(f"  Warning: Tracking data for {scene_id} is missing or invalid. Skipping.")
        return

    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    out_path = os.path.join(scene_vis_dir, f"{scene_id}_tracked.mp4")
    out = cv2.VideoWriter(out_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))

    history = defaultdict(list)
    frame_idx = 0
    
    #Process each frame and overlay tracking data.
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        frame_idx += 1

        frame_key = str(frame_idx)
        if frame_key in tracking_data:
            current_frame_tracks = tracking_data[frame_key]
            for track_id_str, data in current_frame_tracks.items():
                track_id = int(track_id_str)
                color = get_color_for_id(track_id)
                center_point = tuple(np.array(data['center'], np.int32))

                cv2.polylines(frame, [np.array(data['obb'], np.int32)], True, color, 2)
                cv2.putText(frame, str(track_id), (center_point[0] + 10, center_point[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
                history[track_id].append(center_point)

        for track_id, points in list(history.items()):
            if len(points) > config.VIS_TRAIL_LENGTH:
                history[track_id] = points[-config.VIS_TRAIL_LENGTH:]
            if len(points) > 1:
                cv2.polylines(frame, [np.array(points, np.int32)], False, get_color_for_id(track_id), 2)

        out.write(frame)

    cap.release()
    out.release()
    print(f"  Tracking visualization video saved to: {out_path}")