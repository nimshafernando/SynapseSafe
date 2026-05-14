"""
Configuration module for Desktop Guardian Prototype.
Centralized settings for monitoring, detection, and UI behavior.
"""

# === Screen Capture Configuration ===
CAPTURE_INTERVAL_SECONDS = 0.12  # Aggressive capture cadence for near-instant detection
RESIZE_SCALE = 1.0  # Keep full resolution so smaller images (e.g., thumbnails) are detectable

# === Detection Configuration ===
DETECTION_CONFIDENCE_THRESHOLD = 0.55  # Catches explicit content while staying above noise
REQUIRED_CONSECUTIVE_DETECTIONS = 2   # 2 consecutive frames to confirm before triggering
NUDENET_MODEL_VERSION = "2"  # NudeNet model version ("1" or "2")
DETECTION_UPSCALE_FACTOR = 1.5   # Upscale full frame before analysis
DETECTION_TILE_SCAN = True        # Split screen into tiles so small thumbnails get detected
DETECTION_TILE_GRID = 3           # 3x3 = 9 tiles, each covering ~640x360 of original screen
DETECTION_TILE_UPSCALE_FACTOR = 2.0  # Upscale each tile so NudeNet can see small thumbnails

# === Intervention & Cooldown ===
TRIGGER_COOLDOWN_SECONDS = 3  # Cooldown after intervention is dismissed before re-trigger
EDUCATION_PAUSE_SECONDS = 60   # Pause duration (seconds) when user clicks "Educate Me"
USE_BLURRED_SCREENSHOT_OVERLAY = True  # True: blurred overlay, False: dark overlay

# === Educational URLs ===
SEX_EDUCATION_URL = "http://localhost:3000/videos"
WHY_BLOCKED_URL = "https://example.com/ai-chatbot"
GET_HELP_URL = "https://example.com/get-help"

# === UI Configuration ===
WARNING_TITLE = "Explicit Content Detected"
WARNING_MESSAGE = (
    "This content has been temporarily blocked because it may contain "
    "explicit material. Please choose one of the options below."
)
BUTTON_SEX_EDUCATION = "Education Tools"
BUTTON_WHY_BLOCKED = "AI Chatbot"
BUTTON_GET_HELP = "Get Help"
BUTTON_CLOSE = "Close"

# === Logging ===
LOG_LEVEL = "DEBUG"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_FILE = "guardian.log"

# === Debug & Development ===
DEBUG_MODE = True  # Save detected frames to debug_frames/ directory
VERBOSE_DETECTIONS = True  # Print detection results to console
