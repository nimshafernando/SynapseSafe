"""
Policy engine for intervention decision making.
Handles thresholding, consecutive detection counting, and cooldown logic.
"""

import time
from dataclasses import dataclass
from typing import Optional
from utils.logger import logger


@dataclass
class PolicyState:
    """Tracks the state of the intervention policy."""
    consecutive_detections: int = 0
    last_trigger_time: Optional[float] = None
    in_intervention: bool = False
    pause_until: Optional[float] = None  # Explicit pause (e.g. during education session)


class InterventionPolicy:
    """
    Policy engine to decide when to trigger intervention.

    Reduces false positives by:
    - Requiring consecutive positive detections
    - Using confidence thresholding
    - Implementing cooldown periods
    """

    def __init__(
        self,
        confidence_threshold: float = 0.70,
        required_consecutive: int = 2,
        cooldown_seconds: float = 8.0
    ):
        """
        Initialize the policy.

        Args:
            confidence_threshold (float): Confidence threshold for detection.
            required_consecutive (int): Number of consecutive frames to trigger.
            cooldown_seconds (float): Seconds before policy can trigger again.
        """
        self.confidence_threshold = confidence_threshold
        self.required_consecutive = required_consecutive
        self.cooldown_seconds = cooldown_seconds
        self.state = PolicyState()

    def evaluate(self, frame_analysis) -> bool:
        """
        Evaluate whether to trigger intervention.

        Args:
            frame_analysis: FrameAnalysis result from detector.

        Returns:
            bool: True if intervention should trigger, False otherwise.
        """
        # Never retrigger while current intervention is still visible.
        if self.state.in_intervention:
            self.state.consecutive_detections = 0
            return False

        # Check if in cooldown
        if self._in_cooldown():
            self.state.consecutive_detections = 0
            return False

        # Check if frame contains explicit content
        if frame_analysis.has_explicit_content(self.confidence_threshold):
            self.state.consecutive_detections += 1

            if self.state.consecutive_detections >= self.required_consecutive:
                logger.info(
                    f"Intervention triggered: {self.state.consecutive_detections} "
                    f"consecutive detections (threshold: {self.required_consecutive})"
                )
                self.state.last_trigger_time = time.time()
                self.state.in_intervention = True
                self.state.consecutive_detections = 0  # Reset counter
                return True
        else:
            # No explicit content, reset counter
            self.state.consecutive_detections = 0

        return False

    def acknowledge_intervention(self):
        """
        Acknowledge that intervention has been displayed.
        Sets the in_intervention flag and logs the event.
        """
        self.state.in_intervention = True
        logger.info("Intervention acknowledged and displayed")

    def dismiss_intervention(self):
        """
        Dismiss the intervention (user clicked Close or popup dismissed).
        """
        self.state.in_intervention = False
        self.state.consecutive_detections = 0
        # Start cooldown from dismiss time to prevent immediate re-trigger on the same content.
        self.state.last_trigger_time = time.time()
        logger.info("Intervention dismissed by user")

    def pause(self, seconds: float):
        """
        Pause triggering for the given duration (e.g. while user reads education site).
        """
        self.state.pause_until = time.time() + seconds
        self.state.in_intervention = False
        self.state.consecutive_detections = 0
        logger.info(f"Monitoring paused for {seconds:.0f}s")

    def _in_cooldown(self) -> bool:
        """
        Check if system is in cooldown period.

        Returns:
            bool: True if cooldown is active.
        """
        # Explicit pause takes priority (e.g. education session)
        if self.state.pause_until is not None:
            if time.time() < self.state.pause_until:
                return True
            self.state.pause_until = None

        if self.state.last_trigger_time is None:
            return False

        elapsed = time.time() - self.state.last_trigger_time
        if elapsed < self.cooldown_seconds:
            return True

        # Cooldown expired
        self.state.last_trigger_time = None
        return False

    def get_cooldown_remaining(self) -> float:
        """
        Get seconds remaining in cooldown.

        Returns:
            float: Seconds remaining (0 if no cooldown).
        """
        if self.state.last_trigger_time is None:
            return 0.0

        elapsed = time.time() - self.state.last_trigger_time
        remaining = max(0.0, self.cooldown_seconds - elapsed)
        return remaining

    def reset(self):
        """Reset policy state."""
        self.state = PolicyState()
        logger.info("Policy state reset")
