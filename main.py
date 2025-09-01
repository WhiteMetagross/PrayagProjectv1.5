#This program extracts oriented bounding box (OBB) tracking data from videos and saves it in JSON and CSV formats.

import os
import glob
import json
import csv
import tracker
import config

#This function saves data as a JSON file.
def save_as_json(data, output_path):
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=4)

#This function saves data as a CSV file.
def save_as_csv(data, output_path):
    if not data:
        return
    
    #The column headings.
    header = [
        'scene_id', 'frame_id', 'track_id', 
        'center_x', 'center_y', 
        'obb_corner1_x', 'obb_corner1_y',
        'obb_corner2_x', 'obb_corner2_y',
        'obb_corner3_x', 'obb_corner3_y',
        'obb_corner4_x', 'obb_corner4_y'
    ]

    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for item in data:
            row = [
                item['scene_id'],
                item['frame_id'],
                item['track_id'],
                item['center'][0],
                item['center'][1],
                item['obb'][0][0], item['obb'][0][1],
                item['obb'][1][0], item['obb'][1][1],
                item['obb'][2][0], item['obb'][2][1],
                item['obb'][3][0], item['obb'][3][1]
            ]
            writer.writerow(row)

#Flatten nested tracking data into a list of records for CSV output.
def flatten_nested_data(nested_data, scene_id):
    flat_list = []
    for frame_id, tracks in nested_data.items():
        for track_id, data in tracks.items():
            flat_list.append({
                "scene_id": scene_id,
                "frame_id": int(frame_id),
                "track_id": int(track_id),
                "center": data['center'],
                "obb": data['obb']
            })
    return flat_list

#The core function to run tracking and data extraction.
def run():
    print("Starting OBB Tracking and Data Extraction...")
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)
    os.makedirs(config.INTERMEDIATE_DIR, exist_ok=True)

    video_files = []
    for fmt in config.SUPPORTED_VIDEO_FORMATS:
        video_files.extend(glob.glob(os.path.join(config.INPUT_DIR, f"*{fmt}")))

    if not video_files:
        print(f"Error: No videos found in '{config.INPUT_DIR}'. Add videos to process.")
        return

    print(f"Found {len(video_files)} video(s) to process.")
    all_tracking_data_flat = []

    for video_path in video_files:
        scene_id = os.path.splitext(os.path.basename(video_path))[0]
        print(f"\nProcessing Scene: {scene_id}")

        scene_intermediate_dir = os.path.join(config.INTERMEDIATE_DIR, scene_id)
        os.makedirs(scene_intermediate_dir, exist_ok=True)

        scene_data_nested = tracker.extract_tracking_data(video_path, scene_id)

        if scene_data_nested:
            json_path = os.path.join(scene_intermediate_dir, f"{scene_id}_tracks.json")
            save_as_json(scene_data_nested, json_path)
            
            scene_data_flat = flatten_nested_data(scene_data_nested, scene_id)
            csv_path = os.path.join(scene_intermediate_dir, f"{scene_id}_tracks.csv")
            save_as_csv(scene_data_flat, csv_path)
            
            print(f"  Successfully extracted and saved data for {len(scene_data_flat)} track points.")
            all_tracking_data_flat.extend(scene_data_flat)
        else:
            print(f"  No tracking data was extracted for scene: {scene_id}")

    #If any tracking data was extracted, save the unified output files.
    if all_tracking_data_flat:
        print("\nSaving Unified Output Files.")
        json_output_path = os.path.join(config.OUTPUT_DIR, config.UNIFIED_JSON_FILENAME)
        csv_output_path = os.path.join(config.OUTPUT_DIR, config.UNIFIED_CSV_FILENAME)
        save_as_json(all_tracking_data_flat, json_output_path)
        save_as_csv(all_tracking_data_flat, csv_output_path)
        print(f"Saved unified data for {len(all_tracking_data_flat)} track points.")

    print("\nData extraction complete.")

if __name__ == "__main__":
    run()