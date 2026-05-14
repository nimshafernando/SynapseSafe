#!/usr/bin/env python3
"""
Desktop Guardian - Setup & Launch Checklist
============================================

Quick reference for getting Desktop Guardian up and running.
Follow this checklist in order.
"""

CHECKLIST = """

█████████████████████████████████████████████████████████████████████████████
DESKTOP GUARDIAN - SETUP & LAUNCH CHECKLIST
█████████████████████████████████████████████████████████████████████████████


STEP 1: VERIFY PROJECT LOCATION
───────────────────────────────

Location: c:\Users\Asus\OneDrive\Desktop\synapse\desktop_guardian_prototype

Expected files/folders:
  ✓ main.py
  ✓ config.py
  ✓ requirements.txt
  ✓ validate_setup.py
  ✓ README.md
  ✓ QUICKSTART.md
  ✓ core/ (folder)
  ✓ ui/ (folder)
  ✓ utils/ (folder)
  ✓ assets/ (folder)

If any files missing, extraction may have failed.


STEP 2: VERIFY PYTHON VERSION
──────────────────────────────

Requirement: Python 3.10 or higher

Check version:
  Open terminal and run:
  python --version

Expected output:
  Python 3.10.x or higher

If Python not found or too old:
  1. Download from https://www.python.org/downloads/
  2. Install Python 3.10+ (check "Add to PATH")
  3. Restart terminal


STEP 3: OPEN TERMINAL IN PROJECT FOLDER
────────────────────────────────────────

Windows (PowerShell):
  1. Navigate to: c:\Users\Asus\OneDrive\Desktop\synapse\desktop_guardian_prototype
  2. Right-click in folder → "Open in Terminal"
  OR
  3. Open terminal/cmd and run:
     cd c:\Users\Asus\OneDrive\Desktop\synapse\desktop_guardian_prototype

Verify location:
  Current folder should show: desktop_guardian_prototype


STEP 4: CREATE VIRTUAL ENVIRONMENT (Recommended)
─────────────────────────────────────────────────

Virtual environments isolate project dependencies.

Create environment:
  python -m venv venv

Activate environment:
  Windows (PowerShell):
    .\venv\Scripts\Activate.ps1
  
  Windows (CMD):
    venv\Scripts\activate.bat
  
  macOS/Linux:
    source venv/bin/activate

Verify activation:
  Should see (venv) at start of terminal prompt


STEP 5: INSTALL DEPENDENCIES
────────────────────────────

Install packages from requirements.txt:
  pip install -r requirements.txt

Expected output:
  Successfully installed mss opencv-python numpy pillow nudenet werkzeug

First install may take 2-3 minutes (downloads NudeNet model ~200MB)

If installation fails:
  pip install --upgrade pip
  pip install -r requirements.txt


STEP 6: VALIDATE SETUP
──────────────────────

Run validation script:
  python validate_setup.py

Expected output:
  ✓ Check 1: Python version - OK
  ✓ Check 2: Required packages - OK
  ✓ Check 3: Core modules - OK
  ✓ Check 4: Configuration - OK
  ✓ Check 5: Log file - OK
  ✓ ALL CHECKS PASSED (5/5)

If validation fails:
  1. Check error messages
  2. Install missing packages: pip install [package_name]
  3. Run validation again


STEP 7: LAUNCH APPLICATION
──────────────────────────

Start the app:
  python main.py

Expected output:
  - Tkinter window appears with "Desktop Guardian" title
  - Start/Stop buttons visible
  - Status shows: "Status: Idle"
  - Console shows startup messages

Window should stay on top and be responsive.


STEP 8: START MONITORING
────────────────────────

In the application window:
  1. Click green "Start Monitoring" button
  2. Status changes to: "Status: Monitoring Active ✓"
  3. Stop button becomes enabled
  4. Console shows: "Monitoring started"

Watch for log entries:
  - Frame captures begin
  - Detections logged
  - All timestamps visible


STEP 9: TEST INTERVENTION (OPTIONAL)
─────────────────────────────────────

To test the intervention flow safely:

Option A: Use test image
  1. Display explicit image on screen
  2. Wait for detection (1-2 seconds)
  3. After 2 consecutive detections:
     - Fullscreen overlay appears
     - Warning popup shows
  4. Click a button to dismiss

Option B: Modify config for easier testing
  Edit config.py:
    REQUIRED_CONSECUTIVE_DETECTIONS = 1
    DETECTION_CONFIDENCE_THRESHOLD = 0.50
  
  Restart app and retry


STEP 10: REVIEW LOGS
───────────────────

Check monitoring logs:
  1. Look for guardian.log in project folder
  2. Contents show all events with timestamps:
     - Startup messages
     - Frame captures
     - Detection results
     - Trigger events
     - UI actions
     - Any errors

View logs:
  cat guardian.log
  (or open in text editor)

Logs helpful for:
  - Debugging issues
  - Understanding flow
  - Analyzing detections


STEP 11: STOP MONITORING
────────────────────────

To stop the app:
  1. Click red "Stop Monitoring" button
  2. Monitoring stops immediately
  3. Status returns to: "Status: Idle"
  4. Console shows: "Monitoring stopped"

Close application:
  1. Click X button on window to close
  2. All resources cleaned up
  3. Threads stopped
  4. Log file closed


STEP 12: EXPLORE & CUSTOMIZE (OPTIONAL)
────────────────────────────────────────

Configuration tweaking:
  Edit config.py to adjust:
    - CAPTURE_INTERVAL_SECONDS (0.75 default)
    - DETECTION_CONFIDENCE_THRESHOLD (0.70 default)
    - REQUIRED_CONSECUTIVE_DETECTIONS (2 default)
    - TRIGGER_COOLDOWN_SECONDS (8 default)
    - DEBUG_MODE (False default)

Common customizations:
  1. More sensitive: Lower DETECTION_CONFIDENCE_THRESHOLD to 0.60
  2. Faster trigger: Set REQUIRED_CONSECUTIVE_DETECTIONS to 1
  3. Save frames: Set DEBUG_MODE = True
  4. Better performance: Increase CAPTURE_INTERVAL_SECONDS to 1.0

After config changes:
  1. Restart application
  2. Changes take effect immediately
  3. Monitor guardian.log for new settings


█████████████████████████████████████████████████████████████████████████████
QUICK REFERENCE
█████████████████████████████████████████████████████████████████████████████

Key commands:

Setup:
  python -m venv venv              Create virtual environment
  .\venv\Scripts\Activate.ps1      Activate environment (Windows)
  pip install -r requirements.txt  Install dependencies

Validation:
  python validate_setup.py         Validate setup

Running:
  python main.py                   Launch application

Monitoring:
  python main.py                   Start the app
  [Click Start]                    Begin monitoring
  [Click Stop]                     Stop monitoring

Debugging:
  cat guardian.log                 View logs
  type guardian.log                View logs (Windows)
  tail -f guardian.log             Follow logs (macOS/Linux)
  [Set DEBUG_MODE = True]          Save detected frames


█████████████████████████████████████████████████████████████████████████████
TROUBLESHOOTING
█████████████████████████████████████████████████████████████████████████████

Problem: "Python not found"
  Solution:
    1. Install Python 3.10+ from https://www.python.org/downloads/
    2. During install, CHECK "Add Python to PATH"
    3. Restart terminal and retry

Problem: "pip install fails"
  Solution:
    1. Upgrade pip: python -m pip install --upgrade pip
    2. Try again: pip install -r requirements.txt
    3. If still fails, check internet connection

Problem: "NudeNet download slow"
  Solution:
    1. First install downloads ~200MB model (normal)
    2. Subsequent installs are fast
    3. Be patient, process may take 2-3 minutes

Problem: "Validation fails"
  Solution:
    1. Run: python validate_setup.py
    2. Check error messages in output
    3. Install missing packages: pip install [package_name]
    4. Try validation again

Problem: "Application won't start"
  Solution:
    1. Check terminal output for errors
    2. Ensure Tkinter installed (built-in Python 3.10+)
    3. Try: python validate_setup.py to debug

Problem: "Detection not working"
  Solution:
    1. Check guardian.log for detection messages
    2. Lower DETECTION_CONFIDENCE_THRESHOLD in config.py
    3. Set VERBOSE_DETECTIONS = True for console output
    4. Ensure content is clearly explicit (not borderline)

Problem: "High CPU usage"
  Solution:
    1. Increase CAPTURE_INTERVAL_SECONDS to 1.0 or higher
    2. Decrease RESIZE_SCALE to 0.25
    3. These reduce detection frequency and performance

Problem: "Overlay not showing"
  Solution:
    1. Try: USE_BLURRED_SCREENSHOT_OVERLAY = False (dark overlay)
    2. Check guardian.log for UI errors
    3. Verify explicit content was actually detected (check logs)

See README.md for more detailed troubleshooting.


█████████████████████████████████████████████████████████████████████████████
IMPORTANT REMINDERS
█████████████████████████████████████████████████████████████████████████████

✓ This is a PROTOTYPE for academic purposes
✓ NOT production-grade or deployable
✓ Single monitor only (primary display)
✓ May have false positives and false negatives
✓ Detects AFTER content appears (reactive)
✓ ~5-10% CPU usage while monitoring
✓ ~1-2 second detection latency
✓ Only visible rendered content analyzed

✗ NOT suitable for deployment
✗ NOT a replacement for antivirus/security tools
✗ NOT for protecting minors without supervision
✗ NOT for unauthorized surveillance
✗ NOT suitable for legal compliance

See README.md for full limitations and ethical considerations.


█████████████████████████████████████████████████████████████████████████████
READY?
█████████████████████████████████████████████████████████████████████████████

Once setup complete, run:
  python main.py

Your monitoring system is ready to go!

For full documentation, see:
  - README.md           (comprehensive guide)
  - QUICKSTART.md       (quick reference)
  - PROJECT_SUMMARY.txt (detailed overview)
  - FILE_INDEX.md       (file reference)

Questions? Check guardian.log for detailed event information.

█████████████████████████████████████████████████████████████████████████████
"""

if __name__ == "__main__":
    print(CHECKLIST)
