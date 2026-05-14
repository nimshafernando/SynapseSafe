#!/usr/bin/env python3
"""
Quick start script - Validates Desktop Guardian setup and tests components.
Run this after installing dependencies to verify everything works.
"""

import sys
import os

# Add project to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def validate_setup():
    """Validate all components."""
    print("\n" + "="*60)
    print("Desktop Guardian - Setup Validation")
    print("="*60 + "\n")

    checks = []

    # Check 1: Python version
    print("✓ Check 1: Python version")
    if sys.version_info >= (3, 10):
        print(f"  ✓ Python {sys.version.split()[0]} - OK")
        checks.append(True)
    else:
        print(f"  ✗ Python {sys.version.split()[0]} - FAIL (requires 3.10+)")
        checks.append(False)

    # Check 2: Required packages
    print("\n✓ Check 2: Required packages")
    packages = {
        'mss': 'Screen capture',
        'cv2': 'Image processing (OpenCV)',
        'numpy': 'Numerical arrays',
        'PIL': 'Image manipulation (Pillow)',
        'tkinter': 'GUI framework'
    }
    all_present = True
    for pkg, desc in packages.items():
        try:
            __import__(pkg)
            print(f"  ✓ {pkg:15} - {desc}")
        except ImportError:
            print(f"  ✗ {pkg:15} - {desc} (NOT INSTALLED)")
            all_present = False
    checks.append(all_present)

    # Check 3: Core modules
    print("\n✓ Check 3: Core modules")
    modules = {
        'core.capture': 'Screen capture',
        'core.detector': 'Explicit detection',
        'core.policy': 'Policy engine',
        'core.controller': 'Main controller',
        'ui.overlay': 'Overlay UI',
        'ui.warning_popup': 'Warning popup',
        'utils.logger': 'Logging',
        'utils.image_utils': 'Image utils',
        'utils.links': 'URL opener',
        'config': 'Configuration'
    }
    all_importable = True
    for module, desc in modules.items():
        try:
            __import__(module)
            print(f"  ✓ {module:20} - {desc}")
        except ImportError as e:
            print(f"  ✗ {module:20} - {desc} (ERROR: {e})")
            all_importable = False
    checks.append(all_importable)

    # Check 4: Configuration
    print("\n✓ Check 4: Configuration")
    try:
        import config
        print(f"  ✓ Capture interval:              {config.CAPTURE_INTERVAL_SECONDS}s")
        print(f"  ✓ Confidence threshold:         {config.DETECTION_CONFIDENCE_THRESHOLD}")
        print(f"  ✓ Required consecutive frames:  {config.REQUIRED_CONSECUTIVE_DETECTIONS}")
        print(f"  ✓ Cooldown period:              {config.TRIGGER_COOLDOWN_SECONDS}s")
        print(f"  ✓ Resize scale:                 {config.RESIZE_SCALE}")
        checks.append(True)
    except Exception as e:
        print(f"  ✗ Configuration error: {e}")
        checks.append(False)

    # Check 5: Log file
    print("\n✓ Check 5: Log file")
    try:
        import config
        log_file = config.LOG_FILE
        print(f"  ✓ Log file: {log_file}")
        checks.append(True)
    except Exception as e:
        print(f"  ✗ Log file error: {e}")
        checks.append(False)

    # Summary
    print("\n" + "="*60)
    passed = sum(checks)
    total = len(checks)
    if passed == total:
        print(f"✓ ALL CHECKS PASSED ({passed}/{total})")
        print("\nSetup is ready! Run with:")
        print("  python main.py")
    else:
        print(f"✗ SOME CHECKS FAILED ({passed}/{total})")
        print("\nFix issues above, then run:")
        print("  pip install -r requirements.txt")
    print("="*60 + "\n")

    return passed == total


if __name__ == "__main__":
    success = validate_setup()
    sys.exit(0 if success else 1)
