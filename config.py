#This is the configuration files.
#It contains all the paths and parameters used in the main program.

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

#The directories for input videos, output results, models, and configurations.
INPUT_DIR = os.path.join(BASE_DIR, "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
MODEL_DIR = os.path.join(BASE_DIR, "models")
CONFIG_DIR = os.path.join(BASE_DIR, "configs")
INTERMEDIATE_DIR = os.path.join(OUTPUT_DIR, "intermediate_files")
VISUALIZATION_DIR = os.path.join(OUTPUT_DIR, "visualizations")

#The model path and configuration file names.
YOLO_MODEL_FILENAME = "yolo11m-obb.pt"
TRACKER_CONFIG_FILENAME = "botsort.yaml"

YOLO_MODEL_PATH = os.path.join(MODEL_DIR, YOLO_MODEL_FILENAME)
TRACKER_CONFIG_PATH = os.path.join(CONFIG_DIR, TRACKER_CONFIG_FILENAME)

#The unified output file names.
UNIFIED_JSON_FILENAME = "unified_tracking_data.json"
UNIFIED_CSV_FILENAME = "unified_tracking_data.csv"

SUPPORTED_VIDEO_FORMATS = ['.mp4', '.avi', '.mov', '.mkv']

#The YOLO classes fitered.
YOLO_CLASSES = [9, 10]
#The confidence threshold for YOLO detections.
YOLO_CONF = 0.2

#The trailing length for visualization.
VIS_TRAIL_LENGTH = 100