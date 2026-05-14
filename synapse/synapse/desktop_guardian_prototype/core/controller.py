"""
Main monitoring controller.
Orchestrates screen capture, detection, policy evaluation, and UI intervention.
"""

import time
import threading
from typing import Optional, Callable
from core.capture import ScreenCapture
from core.detector import ExplicitContentDetector
from core.policy import InterventionPolicy
from utils.logger import logger
from utils.image_utils import save_debug_frame
import config


class MonitoringController:
    """
    Main controller for the monitoring system.
    Runs the capture-detect-policy loop in a background thread.
    """

    def __init__(
        self,
        on_intervention_trigger: Optional[Callable] = None,
        on_intervention_dismiss: Optional[Callable] = None
    ):
        """
        Initialize the monitoring controller.

        Args:
            on_intervention_trigger: Callback when intervention should trigger.
            on_intervention_dismiss: Callback when intervention is dismissed.
        """
        self.capture = ScreenCapture(resize_scale=config.RESIZE_SCALE)
        self.detector = ExplicitContentDetector(model_version=config.NUDENET_MODEL_VERSION)
        self.policy = InterventionPolicy(
            confidence_threshold=config.DETECTION_CONFIDENCE_THRESHOLD,
            required_consecutive=config.REQUIRED_CONSECUTIVE_DETECTIONS,
            cooldown_seconds=config.TRIGGER_COOLDOWN_SECONDS
        )

        self.on_intervention_trigger = on_intervention_trigger
        self.on_intervention_dismiss = on_intervention_dismiss

        self.monitoring = False
        self.thread = None
        self.original_frame = None  # For blurred overlay

        # Pre-warm detector once so first live detection is faster.
        self._warmup_done = False
        self._warmup_detector()

        logger.info("Monitoring controller initialized")

    def _warmup_detector(self):
        """Run a one-time warmup pass to reduce first-frame inference latency."""
        try:
            warmup_frame = self.capture.capture()
            if warmup_frame is None:
                logger.warning("Warmup skipped: no frame available")
                return

            _ = self.detector.analyze(
                warmup_frame,
                explicit_threshold=config.DETECTION_CONFIDENCE_THRESHOLD
            )
            self._warmup_done = True
            logger.info("Detector warmup completed")
        except Exception as e:
            logger.warning(f"Detector warmup failed: {e}")

    def start(self):
        """Start the monitoring loop in a background thread."""
        if self.monitoring:
            logger.warning("Monitoring already running")
            return

        self.monitoring = True
        self.thread = threading.Thread(target=self._monitoring_loop, daemon=True)
        self.thread.start()
        logger.info("Monitoring started")

    def stop(self):
        """Stop the monitoring loop."""
        self.monitoring = False
        if self.thread:
            self.thread.join(timeout=5.0)
        logger.info("Monitoring stopped")

    def _monitoring_loop(self):
        """Main monitoring loop (runs in background thread)."""
        logger.info("Monitoring loop started")
        _last_heartbeat = time.time()

        try:
            while self.monitoring:
                # Heartbeat every 5 seconds so the terminal confirms the loop is alive
                now = time.time()
                if now - _last_heartbeat >= 5.0:
                    logger.info("Monitoring loop alive - scanning screen...")
                    _last_heartbeat = now

                # Capture frame
                frame = self.capture.capture()
                if frame is None:
                    time.sleep(config.CAPTURE_INTERVAL_SECONDS)
                    continue

                # Store original frame for blurred overlay
                self.original_frame = frame.copy()

                # Analyze frame
                analysis = self.detector.analyze(
                    frame,
                    explicit_threshold=config.DETECTION_CONFIDENCE_THRESHOLD
                )

                # Log ALL detections (even non-explicit ones) at INFO level for demo
                if analysis.detections:
                    detection_labels = [f"{d.label}({d.score:.2f})" for d in analysis.detections]
                    logger.info(f"Frame analysis - Detections: {', '.join(detection_labels)}, Explicit: {analysis.is_explicit}")

                # Log detection if verbose
                if config.VERBOSE_DETECTIONS and analysis.detections:
                    logger.debug(
                        f"Detections: {[d.label for d in analysis.detections]}, "
                        f"max_score: {analysis.max_score:.2f}"
                    )

                # Evaluate policy
                should_trigger = self.policy.evaluate(analysis)

                if should_trigger:
                    logger.info("INTERVENTION TRIGGERED - Explicit content detected!")
                    # Save debug frame if debug mode
                    if config.DEBUG_MODE:
                        save_debug_frame(frame, analysis)

                    # Trigger intervention callback
                    if self.on_intervention_trigger:
                        self.on_intervention_trigger(frame)
                    else:
                        logger.warning("No intervention callback registered")

                # Sleep for capture interval
                time.sleep(config.CAPTURE_INTERVAL_SECONDS)

        except Exception as e:
            logger.error(f"Monitoring loop error: {e}")
        finally:
            logger.info("Monitoring loop ended")

    def dismiss_intervention(self):
        """Notify policy that intervention was dismissed."""
        self.policy.dismiss_intervention()

    def pause_monitoring(self, seconds: float):
        """Pause detection for a set duration (e.g. while user is on the education site)."""
        self.policy.pause(seconds)
        logger.info(f"Monitoring paused for {seconds:.0f}s via controller")

    def get_policy_state(self):
        """Get current policy state for debugging."""
        return self.policy.state

    def close(self):
        """Clean up resources."""
        self.stop()
        self.capture.close()
        self.detector.close()
        logger.info("Controller closed")
