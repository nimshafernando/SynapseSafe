# Desktop Guardian Prototype

A local desktop monitoring system that detects explicit sexual image content in real-time and intervenes with blocking overlays and educational redirection.

## Overview

**Desktop Guardian** is an academic proof-of-concept prototype designed to demonstrate real-time explicit image detection and intervention on a local desktop. It monitors the visible screen, detects pornographic or sexually explicit content using machine learning, and immediately triggers intervention with a fullscreen blocking overlay and educational warning popup.

**Important:** This is a prototype for academic and research purposes. See [Limitations](#limitations) for critical details.

## Features

- **Real-Time Screen Monitoring**: Captures and analyzes the primary monitor every 0.75 seconds
- **Explicit Content Detection**: Uses NudeNet pre-trained model for accurate detection
- **False Positive Reduction**: Requires 2 consecutive positive detections before triggering
- **Immediate Intervention**: Shows fullscreen blurred overlay or dark blocking layer
- **Warning Popup**: Educational popup with redirection buttons (Education Tools, Why Blocked, Get Help, Close)
- **Smart Cooldown**: 8-second cooldown after intervention to prevent alert fatigue
- **Configurable Thresholds**: Adjust detection sensitivity, capture interval, and cooldown in `config.py`
- **Structured Logging**: All events logged to `guardian.log`
- **Debug Mode**: Optional frame saving for analysis
- **Clean Modular Architecture**: Separated concerns into capture, detection, policy, and UI layers

## System Architecture

```
desktop_guardian_prototype/
├── main.py                    # Application entry point
├── config.py                  # Centralized configuration
├── requirements.txt           # Python dependencies
├── README.md                  # This file
│
├── core/                      # Monitoring core logic
│   ├── __init__.py
│   ├── capture.py            # Screen capture (MSS)
│   ├── detector.py           # Explicit content detection (NudeNet)
│   ├── policy.py             # Intervention policy engine
│   └── controller.py         # Main monitoring loop
│
├── ui/                        # User interface components
│   ├── __init__.py
│   ├── overlay.py            # Fullscreen blocking overlay
│   └── warning_popup.py      # Warning dialog with buttons
│
├── utils/                     # Utility modules
│   ├── __init__.py
│   ├── logger.py             # Structured logging
│   ├── image_utils.py        # Image processing helpers
│   └── links.py              # URL opening and browser helpers
│
└── assets/                    # Optional assets (images, icons)
```

## How It Works

1. **Startup**: User launches the app and clicks "Start Monitoring"
2. **Capture**: Background thread captures primary monitor every 0.75 seconds
3. **Resize**: Frames resized to 50% for improved performance
4. **Detection**: NudeNet analyzes each frame for explicit content
5. **Policy Evaluation**:
   - Requires 2 consecutive detections above 70% confidence
   - Checks cooldown (skips if in cooldown period)
   - Tracks intervention state
6. **Intervention Trigger** (when conditions met):
   - Shows fullscreen overlay (blurred screenshot or dark background)
   - Displays warning popup with educational options
   - Activates 8-second cooldown
7. **User Response**: User clicks button or closes popup
8. **Cooldown**: System prevents re-triggering for configured duration
9. **Resume**: Monitoring continues until manually stopped

## Configuration

Edit `config.py` to customize:

```python
CAPTURE_INTERVAL_SECONDS = 0.75          # How often to capture
DETECTION_CONFIDENCE_THRESHOLD = 0.70    # Sensitivity (0.0-1.0)
REQUIRED_CONSECUTIVE_DETECTIONS = 2      # Frames before trigger
TRIGGER_COOLDOWN_SECONDS = 8             # Cooldown after intervention
RESIZE_SCALE = 0.5                       # Performance tuning
USE_BLURRED_SCREENSHOT_OVERLAY = True    # Blur or dark overlay
DEBUG_MODE = False                       # Save detected frames
VERBOSE_DETECTIONS = True                # Console output
```

## Installation

### Prerequisites

- Python 3.10 or higher
- pip package manager
- 2+ GB free disk space (for dependencies)
- Windows, macOS, or Linux

### Setup Steps

1. **Clone or download** the project:

   ```bash
   cd desktop_guardian_prototype
   ```

2. **Create a virtual environment** (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

   First-time NudeNet setup may take a few minutes to download the model (~200MB).

4. **Verify installation**:
   ```bash
   python -c "from core.detector import ExplicitContentDetector; print('✓ Ready')"
   ```

## Usage

### Start the Prototype

```bash
python main.py
```

A control window will appear. Click **"Start Monitoring"** to begin.

### Monitoring Active

- The status indicator shows **"Status: Monitoring Active ✓"**
- Console logs show real-time activity
- Check `guardian.log` for detailed events

### Trigger an Intervention

To test the intervention flow:

1. Display explicit content on screen
2. System will detect and analyze
3. After 2 consecutive detections, intervention triggers
4. Blocking overlay and warning popup appear
5. Click button or close popup to dismiss

### Stop Monitoring

Click **"Stop Monitoring"** to halt the system. All resources are cleaned up.

## Logging

All events are logged to `guardian.log`:

```
2025-12-15 10:30:45 - DesktopGuardian - INFO - Monitoring started
2025-12-15 10:30:46 - DesktopGuardian - DEBUG - Detections: ['NUDE'], max_score: 0.89
2025-12-15 10:30:47 - DesktopGuardian - INFO - Intervention triggered: 2 consecutive detections
2025-12-15 10:30:47 - DesktopGuardian - INFO - Overlay displayed
2025-12-15 10:30:47 - DesktopGuardian - INFO - Warning popup displayed
2025-12-15 10:30:50 - DesktopGuardian - INFO - Education Tools clicked: https://example.com/sex-education
2025-12-15 10:30:52 - DesktopGuardian - INFO - Popup Close clicked
```

## Debug Mode

Enable debug mode in `config.py`:

```python
DEBUG_MODE = True
VERBOSE_DETECTIONS = True
```

When enabled:

- Triggered frames are saved to `debug_frames/` directory
- Console shows detection labels and confidence scores
- Useful for analyzing false positives/negatives

## Limitations

**This is a prototype for academic and research purposes. Understand these limitations:**

### Fundamental Limitations

- **Not antivirus-grade**: This is a proof-of-concept, not a security tool
- **Visible content only**: Monitors rendered desktop only, not encrypted communication
- **Reactive, not preventive**: Detects after content appears (unavoidable on desktop)
- **No message interception**: Does not inspect WhatsApp messages before rendering
- **Kernel-level security**: This is user-space software, not kernel-integrated

### Detection Limitations

- **False positives**: May trigger on artistic/medical images or false positives from model
- **False negatives**: May miss subtle or edge-case explicit content
- **Model bias**: Detection quality depends on NudeNet training data
- **Confidence threshold**: 70% threshold is configurable but has trade-offs

### Practical Limitations

- **Performance**: Continuous capture/analysis reduces laptop battery life
- **CPU usage**: Detection is computationally expensive (~5-10% CPU on modern systems)
- **Latency**: System may react 1-2 seconds after content appears
- **Single monitor**: Only monitors primary display
- **Manual intervention**: User can forcefully close overlay or disable the app
- **Privacy**: Captures and analyzes all visible content (for research purposes only)

### Not Suitable For

- Production content filtering systems
- Enterprise or school deployments
- Protection of minors without adult supervision
- Any non-research applications
- Compliance with legal requirements

### Recommended Use

- Academic research on content detection
- Prototype demonstration and testing
- Personal experimentation in controlled environments
- Understanding explicit image classification challenges

## Future Improvements

These enhancements could make the system more practical:

- **Multi-monitor support**: Detect on multiple displays
- **GPU acceleration**: Use CUDA/OpenCL for faster detection
- **Better model**: Replace NudeNet with more accurate detector
- **Whitelist/Blacklist**: Exempt certain applications or websites
- **Tray integration**: Minimize to system tray
- **System-level blocking**: Deeper OS integration (challenging, OS-specific)
- **ML model improvement**: Fine-tune detection model on custom dataset
- **Behavioral analysis**: Track patterns and anomalies
- **User profiles**: Different policies for different users
- **Remote management**: Configuration and monitoring via network

## Troubleshooting

### "NudeNet not installed"

```bash
pip install nudenet
```

### "MSS: unable to grab display"

Ensure your primary monitor is properly configured. Check:

- Display settings
- Multiple monitor setup

### Performance Issues

Reduce capture frequency or resize scale:

```python
CAPTURE_INTERVAL_SECONDS = 1.0   # Slower capture
RESIZE_SCALE = 0.25              # More aggressive resize
```

### Detection Not Triggering

Check `guardian.log` and verify:

- Content is clearly explicit (not borderline)
- Confidence threshold is not too high
- Debug mode shows detections

Lower threshold if needed:

```python
DETECTION_CONFIDENCE_THRESHOLD = 0.60
```

## Project Structure Notes

### Core Module

- **capture.py**: Wraps MSS for screen capture and frame management
- **detector.py**: Abstracts NudeNet with structured result objects
- **policy.py**: Implements consecutive detection counting and cooldown
- **controller.py**: Main loop orchestrating capture → detect → policy → UI

### UI Module

- **overlay.py**: Fullscreen blocking layer (blurred or dark)
- **warning_popup.py**: Modal dialog with educational buttons

### Utils Module

- **logger.py**: Centralized logging configuration
- **image_utils.py**: Frame resizing, blurring, debug frame saving
- **links.py**: Browser opening and URL handling

## Development Notes

### Adding Custom Detectors

To replace NudeNet, modify `core/detector.py`:

1. Import your detector
2. Implement `analyze()` method returning `FrameAnalysis`
3. Update `_is_explicit_label()` for your model's labels

### Custom UI Theming

Edit `ui/warning_popup.py` and `ui/overlay.py`:

- Colors: Change hex codes like `#f0f0f0`
- Fonts: Modify `font.Font()` calls
- Layout: Adjust padding and pack geometry

### Extending Logging

Add custom logging in `utils/logger.py`:

```python
from utils.logger import logger
logger.info("Custom message")
logger.debug("Debug details")
logger.error("Error occurred")
```

## Ethical Considerations

This prototype is intended for research purposes. Consider:

- **Transparency**: Users must know monitoring is active
- **Consent**: Users must explicitly enable monitoring
- **Data privacy**: Frames are never stored or transmitted (unless debug mode)
- **Responsible use**: Do not deploy for unauthorized surveillance
- **Bias awareness**: ML models may exhibit bias; results not infallible
- **Limitations**: Communicate limitations clearly to users

## References

- **NudeNet**: https://github.com/notAI-tech/NudeNet
- **MSS**: https://github.com/ssteinberg/python-mss
- **OpenCV**: https://opencv.org/
- **Tkinter**: https://docs.python.org/3/library/tkinter.html

## License

This prototype is for educational and research purposes. Use at your own risk and in compliance with applicable laws and policies.

## Contact & Support

For questions or issues related to this academic prototype, review:

1. `guardian.log` for detailed error messages
2. This README for known limitations and troubleshooting
3. Source code comments for implementation details

---

**Disclaimer**: This is a proof-of-concept academic prototype. It is not intended for production use, content filtering, or any application that requires reliability or legal compliance. Use for research and demonstration purposes only.
