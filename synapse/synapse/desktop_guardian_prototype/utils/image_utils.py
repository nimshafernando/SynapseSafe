"""
Image processing utilities.
Frame conversion, resizing, blurring, and debug frame saving.
"""

import numpy as np
import cv2
from PIL import Image
import os
from datetime import datetime
from utils.logger import logger


def resize_frame(frame: np.ndarray, scale: float) -> np.ndarray:
    """
    Resize a frame by scale factor.

    Args:
        frame (np.ndarray): Input frame.
        scale (float): Scale factor (0.0 to 1.0).

    Returns:
        np.ndarray: Resized frame.
    """
    if scale >= 1.0:
        return frame

    height, width = frame.shape[:2]
    new_width = int(width * scale)
    new_height = int(height * scale)
    return cv2.resize(frame, (new_width, new_height), interpolation=cv2.INTER_LINEAR)


def blur_frame(frame: np.ndarray, kernel_size: int = 151) -> np.ndarray:
    """
    Blur a frame using Gaussian blur.

    Args:
        frame (np.ndarray): Input frame (BGR).
        kernel_size (int): Blur kernel size (must be odd).

    Returns:
        np.ndarray: Blurred frame.
    """
    # Ensure kernel size is odd
    if kernel_size % 2 == 0:
        kernel_size += 1

    return cv2.GaussianBlur(frame, (kernel_size, kernel_size), 0)


def frame_to_rgb(frame: np.ndarray) -> np.ndarray:
    """
    Convert frame from BGR to RGB.

    Args:
        frame (np.ndarray): Frame in BGR format.

    Returns:
        np.ndarray: Frame in RGB format.
    """
    return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)


def frame_to_bgr(frame: np.ndarray) -> np.ndarray:
    """
    Convert frame from RGB to BGR.

    Args:
        frame (np.ndarray): Frame in RGB format.

    Returns:
        np.ndarray: Frame in BGR format.
    """
    return cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)


def save_debug_frame(frame: np.ndarray, analysis):
    """
    Save a debug frame to disk with detection info.

    Args:
        frame (np.ndarray): Frame to save (BGR).
        analysis: FrameAnalysis object.
    """
    try:
        # Create debug directory
        debug_dir = "debug_frames"
        if not os.path.exists(debug_dir):
            os.makedirs(debug_dir)

        # Generate filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        max_score = analysis.max_score if analysis else 0.0
        filename = f"{debug_dir}/frame_{timestamp}_score_{max_score:.2f}.jpg"

        # Save frame
        cv2.imwrite(filename, frame)
        logger.debug(f"Debug frame saved: {filename}")

    except Exception as e:
        logger.error(f"Failed to save debug frame: {e}")


def draw_detections_on_frame(frame: np.ndarray, analysis) -> np.ndarray:
    """
    Draw bounding boxes and labels on frame (for debugging).

    Args:
        frame (np.ndarray): Frame to draw on (BGR).
        analysis: FrameAnalysis object.

    Returns:
        np.ndarray: Frame with drawn detections.
    """
    if not analysis.detections:
        return frame

    frame_copy = frame.copy()
    scale = 1.0  # Adjust if frame was resized

    for detection in analysis.detections:
        if detection.box:
            # Unpack box coordinates
            x, y, w, h = detection.box
            cv2.rectangle(frame_copy, (int(x), int(y)), (int(x + w), int(y + h)), (0, 0, 255), 2)

            # Put label
            label_text = f"{detection.label} {detection.score:.2f}"
            cv2.putText(
                frame_copy,
                label_text,
                (int(x), int(y) - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 0, 255),
                2
            )

    return frame_copy
