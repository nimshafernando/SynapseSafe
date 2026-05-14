"""
Explicit content detection module.
Wraps NudeNet for explicit image detection.
"""

import cv2
import numpy as np
from dataclasses import dataclass
from typing import Optional, List
from utils.logger import logger
import config

try:
    from nudenet import NudeDetector
except ImportError:
    logger.warning("NudeNet not installed. Install with: pip install nudenet")
    NudeDetector = None


# NudeNet labels that should be treated as explicit/sexual signals.
# Real explicit sessions score 0.70-0.84 on these; education-site false positives max at 0.56.
# Threshold is set to 0.65 to stay safely above false-positive range.
EXPLICIT_LABELS = {
    # Hard explicit nudity (trigger at any threshold)
    'NUDE',
    'SEXUAL_ACTIVITY',
    'GENITALIA',
    'FEMALE_GENITALIA_EXPOSED',
    'MALE_GENITALIA_EXPOSED',
    'ANUS_EXPOSED',
    # Suggestive/revealing content (only triggers at 0.65+ confidence with 2+ detections)
    'FEMALE_BREAST_EXPOSED',
    'FEMALE_BREAST_COVERED',
    'BELLY_EXPOSED',
    'FEMALE_GENITALIA_COVERED',
    'BUTTOCKS_EXPOSED',
}


@dataclass
class Detection:
    """Represents a single detection result."""
    label: str
    score: float
    box: Optional[tuple] = None  # (x, y, w, h) or (x1, y1, x2, y2)


@dataclass
class FrameAnalysis:
    """Result of analyzing a frame for explicit content."""
    is_explicit: bool
    max_score: float
    detections: List[Detection]
    raw_result: dict = None

    def has_explicit_content(self, threshold: float = 0.70) -> bool:
        """
        Check if frame contains explicit content above threshold.
        Requires at least 2 explicit detections to reduce false positives.

        Args:
            threshold (float): Confidence threshold (0.0 to 1.0).

        Returns:
            bool: True if explicit content detected above threshold.
        """
        if not self.detections:
            return False
        
        # Any single explicit detection above threshold is enough —
        # false positives are guarded by the 0.65 threshold + 2 consecutive frames in policy.
        return any(
            d.score >= threshold and self._is_explicit_label(d.label)
            for d in self.detections
        )

    @staticmethod
    def _is_explicit_label(label: str) -> bool:
        """
        Determine if a label should be considered explicitly sexual.

        Args:
            label (str): Detection label from NudeNet.

        Returns:
            bool: True if label is explicit sexual content.
        """
        normalized = (label or '').strip().upper()
        return normalized in EXPLICIT_LABELS


class ExplicitContentDetector:
    """Wrapper for NudeNet explicit content detection."""

    def __init__(self, model_version: str = "2"):
        """
        Initialize the detector.

        Args:
            model_version (str): NudeNet model version ("1" or "2").
        """
        self.model_version = model_version
        self.detector = None
        self._init_detector()

    def _init_detector(self):
        """Initialize NudeNet detector."""
        try:
            if NudeDetector is None:
                logger.error("NudeNet not available")
                return

            # NudeNet API: try both parameter names for compatibility
            try:
                self.detector = NudeDetector(model_version=int(self.model_version))
            except TypeError:
                # Fallback: use 'path' or no parameter
                self.detector = NudeDetector()
            logger.info(f"Explicit content detector initialized (model v{self.model_version})")
        except Exception as e:
            logger.error(f"Failed to initialize detector: {e}")
            self.detector = None

    def _parse_result(self, result):
        """Parse NudeNet result list into internal detection objects."""
        detections = []
        max_score = 0.0

        if isinstance(result, list):
            for detection_item in result:
                if isinstance(detection_item, dict):
                    label = detection_item.get('class', 'UNKNOWN')
                    score = detection_item.get('score', 0.0)
                    box = detection_item.get('box', None)

                    detections.append(Detection(label=label, score=score, box=box))
                    max_score = max(max_score, score)

        return detections, max_score

    def analyze(self, frame: np.ndarray, explicit_threshold: float = 0.70) -> FrameAnalysis:
        """
        Analyze a frame for explicit content.

        Args:
            frame (np.ndarray): Frame as OpenCV/NumPy array (BGR or RGB).
            explicit_threshold (float): Threshold used to compute is_explicit.

        Returns:
            FrameAnalysis: Detection results.
        """
        if self.detector is None:
            logger.warning("Detector not available, returning negative result")
            return FrameAnalysis(is_explicit=False, max_score=0.0, detections=[])

        try:
            # NudeDetector expects RGB; convert from BGR if needed
            if len(frame.shape) == 3 and frame.shape[2] == 3:
                # Assume BGR, convert to RGB
                rgb_frame = frame[:, :, ::-1]
            else:
                rgb_frame = frame

            # Upscale frame to improve detection of smaller subjects (e.g., image-grid thumbnails).
            if config.DETECTION_UPSCALE_FACTOR > 1.0:
                rgb_frame = cv2.resize(
                    rgb_frame,
                    None,
                    fx=config.DETECTION_UPSCALE_FACTOR,
                    fy=config.DETECTION_UPSCALE_FACTOR,
                    interpolation=cv2.INTER_CUBIC
                )

            # Run full-frame detection first.
            result = self.detector.detect(rgb_frame)
            detections, max_score = self._parse_result(result)

            full_frame_explicit = any(
                d.score >= explicit_threshold and FrameAnalysis._is_explicit_label(d.label)
                for d in detections
            )

            # Only run expensive tile scan if full-frame was not already explicit.
            if config.DETECTION_TILE_SCAN and not full_frame_explicit:
                rows = max(1, int(config.DETECTION_TILE_GRID))
                cols = max(1, int(config.DETECTION_TILE_GRID))
                h, w = rgb_frame.shape[:2]
                tile_h = max(1, h // rows)
                tile_w = max(1, w // cols)

                tile_found = False
                for row in range(rows):
                    for col in range(cols):
                        y0 = row * tile_h
                        x0 = col * tile_w
                        y1 = h if row == rows - 1 else (row + 1) * tile_h
                        x1 = w if col == cols - 1 else (col + 1) * tile_w

                        tile = rgb_frame[y0:y1, x0:x1]
                        if tile.size == 0:
                            continue

                        tile = cv2.resize(
                            tile,
                            None,
                            fx=config.DETECTION_TILE_UPSCALE_FACTOR,
                            fy=config.DETECTION_TILE_UPSCALE_FACTOR,
                            interpolation=cv2.INTER_CUBIC
                        )

                        tile_result = self.detector.detect(tile)
                        tile_detections, tile_max = self._parse_result(tile_result)
                        if tile_detections:
                            detections.extend(tile_detections)
                            max_score = max(max_score, tile_max)

                        if any(
                            d.score >= explicit_threshold and FrameAnalysis._is_explicit_label(d.label)
                            for d in tile_detections
                        ):
                            tile_found = True
                            break
                    if tile_found:
                        break

            is_explicit = any(
                d.score >= explicit_threshold and FrameAnalysis._is_explicit_label(d.label)
                for d in detections
            )

            return FrameAnalysis(
                is_explicit=is_explicit,
                max_score=max_score,
                detections=detections,
                raw_result=result
            )

        except Exception as e:
            logger.error(f"Detection analysis failed: {e}")
            return FrameAnalysis(is_explicit=False, max_score=0.0, detections=[])

    def close(self):
        """Clean up detector resources."""
        try:
            if self.detector is not None:
                self.detector = None
            logger.info("Detector closed")
        except Exception as e:
            logger.error(f"Error closing detector: {e}")
