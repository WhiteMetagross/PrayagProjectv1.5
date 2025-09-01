# OBB and Tracking Dataset Generator.:

**Created by Mridankan Mandal (RedZapdos123, or WhiteMetagross).**
**Note: This project has been tested on a Windows 11 Laptop with a RTX 4060 8GB VRAM, CUDA 12.1, Python 3.11, and PyTorch 2.1.1.**

## 1. Project Overview:

This project provides a complete and streamlined pipeline for detecting and tracking objects in video files using the YOLO (You Only Look Once) model with Oriented Bounding Boxes (OBB). It processes raw videos, extracts detailed tracking data for each object, and saves this data into structured JSON and CSV formats. It includes visualization tool to generate video overlays, allowing for easy verification of the tracking results.

The pipeline is designed to be robust and configurable, handling multiple videos sequentially and consolidating all results into unified output files.

---

## 2. File and Folder Structure:

To ensure the programs run correctly, organize the project into the directory structure.

```

PrayagProjectv1.5/
├── input/
│   └── video1.mp4
│   └── video2.mp4
│
├── models/
│   └── yolo11m-obb.pt
│
├── configs/
│   └── botsort.yaml
│
├── output/
│   ├── intermediate_files
│   │   └── video1
│   │       ├── video1_tracks.csv
│   │       └── video1_tracks.json
│   │
│   └── visualizations/
│       └── video1
│           └── video1_tracked.mp4
│   │
│   ├── unified_tracking_data.csv
│   └── unified_tracking_data.json
│
├── config.py               #Main configuration file.
├── main.py                 #Run this to extract data.
├── tracker.py              #Core tracking logic.
├── utils.py                #Helper functions.
├── run_visualization.py   #Run this to create videos.
├── visualizer.py           #Core visualization logic.
└── README.md               #This file.

````

---

## 3. Installation:

These steps to set up the necessary environment and dependencies. Using a virtual environment is highly recommended to avoid conflicts with other projects.

### Prerequisites:
* Python 3.8 or newer.
* Anaconda or `venv` for environment management.

### Installation Guide:

1.  **Create a Virtual Environment** (Recommended):
    * Using `conda`:
        ```bash
        conda create -n obb_tracker python=3.10 -y
        conda activate obb_tracker
        ```
    * Using `venv`:
        ```bash
        python -m venv venv
        #On Windows:
        .\venv\Scripts\activate
        #On macOS/Linux:
        source venv/bin/activate
        ```

2.  **Install Required Libraries:**
    This project primarily relies on the `ultralytics` package, which will automatically install PyTorch, OpenCV, and other core dependencies.
    ```bash
    pip install ultralytics numpy
    ```

---

## 4. Setup (Pre Run Checklist):

Before running the pipeline, you must place the necessary assets in the correct folders.

1.  **Create Essential Directories:**
    In your main project folder (`PrayagProjectv1.5/`), manually create the following three empty folders:
    * `input`
    * `models`
    * `configs`

2.  **Download the YOLO Model:**
    * The system is configured to use the **`yolo11m-obb.pt`** model.
    * Download this model file.
    * Place the `yolo11m-obb.pt` file directly inside the **`models/`** directory.

3.  **Add the Tracker Configuration File:**
    * This project uses the BoTSORT tracker. You need its configuration file.
    * Find or create a file named **`botsort.yaml`**.
    * Place this file directly inside the **`configs/`** directory.
    * *Note: For advanced use, such as tracking with Re-ID models, this file would need to be edited. For this project's default setup, no edits are required.*

4.  **Add the Input Videos:**
    * Place all the videos you want to process (like `.mp4`, `.avi`, `.mov`) into the **`input/`** directory. The script will process every video in this folder.

---

## 5. Configuration (`config.py`):

The `config.py` file is the central control panel for the entire pipeline. You can modify it to change the behavior of the tracker and visualizer.

### Key Parameters to Configure:

* `YOLO_MODEL_FILENAME`: Change this if you want to use a different YOLO model file (like `"yolo11m-obb.pt"`). Ensure the new model is placed in the `models/` folder.
* `YOLO_CLASSES`: This is a critical setting. It's a list of object class IDs that the model should track. **These IDs are specific to the model being used.** For the `yolo11m-obb.pt` model, vehicles are typically identified by classes `9` and `10`. If you use a different model, you will need to find the correct class IDs for the objects you want to track.
* `YOLO_CONF`: The confidence threshold (from `0.0` to `1.0`). The model will only consider detections with a confidence score higher than this value. If you are getting no detections, try lowering this value (like to `0.1`). If you are getting too many false detections, raise it (like to `0.4`).
* `VIS_TRAIL_LENGTH`: The number of past frames to use for drawing an object's trajectory trail in the visualization video.

---

## 6. Usage (Running the Pipeline):

The pipeline is executed in two distinct steps. Run Step 1 before running Step 2.

### Step 1: Extract Tracking Data:

This command processes all videos in the `input` folder, performs object tracking, and saves the data to the `output` folder.

**Command:**
```bash
python main.py
````

**What it does:**

1.  Finds all supported video files in the `input/` directory.
2.  For each video ("scene"), it runs the YOLO OBB tracker.
3.  Saves a detailed `_tracks.json` and `_tracks.csv` file for that scene in its own folder inside `output/intermediate_files/`.
4.  After all videos are processed, it combines all the data into two final files: `unified_tracking_data.json` and `unified_tracking_data.csv` in the `output/` directory.

### Step 2: Generate Visualization Videos:

After extracting the data, this command creates a video for each scene with the tracking boxes and trails drawn on top. This is essential for verifying that the tracker is performing as expected.

**Command:**

```bash
python run_visualization.py
```

**What it does:**

1.  Scans the `output/intermediate_files/` directory for processed scenes.
2.  For each scene, it finds the original video in the `input/` folder and the corresponding `_tracks.json` file.
3.  It then generates a new video (`_tracking_vis.mp4`) and saves it in a dedicated folder inside `output/visualizations/`.

-----

## 7\. Output Files and Data Format Explained:

### Intermediate Files:

*(Location: `output/intermediate_files/{scene_name}/`)*

  * `{scene_name}_tracks.json`: A detailed JSON file with a nested structure. The top-level keys are frame numbers. Inside each frame, the keys are the `track_id`s of objects visible in that frame.
  * `{scene_name}_tracks.csv`: A flattened version of the tracking data for the scene, suitable for analysis in spreadsheets or data frames.

### Final Unified Files:

*(Location: `output/`)*

These files contain the aggregated data from all processed videos.

#### **`unified_tracking_data.csv`**

This file presents all tracking data in a flat, tabular format. Each row represents a single detection of an object in a single frame.

**Columns:**

  * `scene_id`: The name of the video file (without extension) where the object was tracked.
  * `frame_id`: The frame number within the video.
  * `track_id`: The unique ID assigned to the tracked object. This ID persists across frames.
  * `center_x`, `center_y`: The X and Y coordinates of the geometric center of the bounding box.
  * `obb_corner1_x`, `obb_corner1_y`: The X and Y coordinates for the first corner of the oriented bounding box.
  * `obb_corner2_x`, `obb_corner2_y`: The X and Y coordinates for the second corner.
  * `obb_corner3_x`, `obb_corner3_y`: The X and Y coordinates for the third corner.
  * `obb_corner4_x`, `obb_corner4_y`: The X and Y coordinates for the fourth corner.

#### **`unified_tracking_data.json`**

This file contains the exact same data as the CSV, but structured as a JSON array (a list of objects). Each object in the array represents a single detection.

**JSON Object Attributes:**

  * `scene_id`: (String) The name of the video file.
  * `frame_id`: (Integer) The frame number.
  * `track_id`: (Integer) The unique ID for the object.
  * `center`: (Array of 2 numbers) The `[x, y]` coordinates of the bounding box center.
  * `obb`: (Array of 4 arrays) The four corner points of the bounding box, where each point is an `[x, y]` coordinate pair.

**Example of a single object in the JSON array:**

```json
{
    "scene_id": "video1",
    "frame_id": 152,
    "track_id": 23,
    "center": [
        854.32,
        512.91
    ],
    "obb": [
        [840.1, 500.2],
        [868.5, 505.6],
        [860.5, 525.6],
        [848.4, 520.2]
    ]
}
```

### Visualization Files:

*(Location: `output/visualizations/{scene_name}/`)*


  * `{scene_name}_tracked.mp4`: An MP4 video file showing the original video with Oriented Bounding Boxes, track IDs, and trajectory trails rendered on top of each tracked object.
