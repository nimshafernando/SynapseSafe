"""
Screen capture module.
Uses dxcam (DXGI Desktop Duplication) for GPU-accelerated content capture,
falling back to MSS if dxcam is unavailable.
"""

import numpy as np
import cv2
from utils.logger import logger

try:
    import dxcam
    _DXCAM_AVAILABLE = True
except ImportError:
    _DXCAM_AVAILABLE = False

import mss


class ScreenCapture:
    """Handles screen capture from the primary monitor."""

    def __init__(self, resize_scale=0.5):
        self.resize_scale = resize_scale
        self._dxcam = None
        self._monitor = None
        self._use_dxcam = False
        self._last_frame = None  # Cache for when dxcam reports no new frame
        self._init_capture()

    def _init_capture(self):
        """Initialize the best available capture backend."""
        if _DXCAM_AVAILABLE:
            try:
                self._dxcam = dxcam.create(output_color="BGR")
                self._use_dxcam = True
                logger.info("Screen capture initialized: dxcam (DXGI — captures GPU video)")
                return
            except Exception as e:
                logger.warning(f"dxcam init failed, falling back to MSS: {e}")

        # MSS fallback
        try:
            with mss.mss() as m:
                monitors = m.monitors
                self._monitor = monitors[1] if len(monitors) > 1 else monitors[0]
            logger.info(
                f"Screen capture initialized: MSS {self._monitor['width']}x{self._monitor['height']} "
                f"(NOTE: MSS cannot capture GPU-accelerated video)"
            )
        except Exception as e:
            logger.error(f"Failed to initialize any capture backend: {e}")
            raise

    def capture(self):
        """
        Capture the primary monitor.

        Returns:
            np.ndarray: Frame as BGR NumPy array, or None if capture fails.
        """
        if self._use_dxcam:
            return self._capture_dxcam()
        return self._capture_mss()

    def _capture_dxcam(self):
        """Capture via dxcam (DXGI Desktop Duplication)."""
        try:
            frame = self._dxcam.grab()
            if frame is None:
                # dxcam returns None when no new frame since last grab — reuse last
                if self._last_frame is not None:
                    return self._last_frame
                return None

            if self.resize_scale < 1.0:
                w = int(frame.shape[1] * self.resize_scale)
                h = int(frame.shape[0] * self.resize_scale)
                frame = cv2.resize(frame, (w, h), interpolation=cv2.INTER_LINEAR)

            self._last_frame = frame
            return frame
        except Exception as e:
            logger.error(f"dxcam capture failed: {e}")
            return None

    def _capture_mss(self):
        """Capture via MSS (fallback — does not capture GPU-accelerated video)."""
        try:
            if not self._monitor:
                return None

            with mss.mss() as mss_instance:
                screenshot = mss_instance.grab(self._monitor)
                frame = np.array(screenshot)
                frame = cv2.cvtColor(frame, cv2.COLOR_RGBA2BGR)

                if self.resize_scale < 1.0:
                    w = int(frame.shape[1] * self.resize_scale)
                    h = int(frame.shape[0] * self.resize_scale)
                    frame = cv2.resize(frame, (w, h), interpolation=cv2.INTER_LINEAR)

                return frame
        except Exception as e:
            logger.error(f"MSS capture failed: {e}")
            return None

    def get_original_dimensions(self):
        """Get primary monitor dimensions."""
        if self._use_dxcam and self._dxcam is not None:
            try:
                frame = self._dxcam.grab()
                if frame is not None:
                    return frame.shape[1], frame.shape[0]
            except Exception:
                pass
        if self._monitor:
            return self._monitor['width'], self._monitor['height']
        return None

    def close(self):
        """Clean up capture resources."""
        try:
            if self._dxcam is not None:
                del self._dxcam
                self._dxcam = None
            logger.info("Screen capture closed")
        except Exception as e:
            logger.error(f"Error closing screen capture: {e}")
