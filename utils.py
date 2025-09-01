#The utility functions for the main program.
#Includes functions for saving data, flattening nested structures, and extracting OBB corners.

import math
import numpy as np

def extract_obb_corners(obb_data):
    cx, cy, w, h, angle = obb_data.xywhr[0].cpu().numpy()
    cos_a = np.cos(angle)
    sin_a = np.sin(angle)
    half_w, half_h = w / 2, h / 2
    corners = np.array([
        [-half_w, -half_h], [half_w, -half_h],
        [half_w, half_h], [-half_w, half_h]
    ])
    rotation_matrix = np.array([[cos_a, -sin_a], [sin_a, cos_a]])
    rotated_corners = corners @ rotation_matrix.T
    return (rotated_corners + np.array([cx, cy])).tolist()