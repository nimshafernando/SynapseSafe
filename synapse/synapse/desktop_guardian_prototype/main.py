"""
Desktop Guardian Prototype - Main Entry Point
A local desktop monitoring system for detecting and intervening on explicit content.
"""

import sys
import tkinter as tk
from tkinter import messagebox
import threading
import socket
from core.controller import MonitoringController
from ui.overlay import InterventionOverlay
from ui.warning_popup import WarningPopup
from utils.logger import logger
import config


_instance_socket = None
_instance_mutex = None


def _acquire_single_instance_lock() -> bool:
    """Acquire a singleton lock for this app process."""
    global _instance_socket, _instance_mutex

    if sys.platform.startswith("win"):
        try:
            import ctypes
            from ctypes import wintypes

            kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
            kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
            kernel32.CreateMutexW.restype = wintypes.HANDLE

            mutex_name = "Local\\DesktopGuardianPrototypeSingleton"
            _instance_mutex = kernel32.CreateMutexW(None, False, mutex_name)
            last_error = ctypes.get_last_error()
            if last_error == 183:  # ERROR_ALREADY_EXISTS
                return False
            return True
        except Exception as e:
            logger.warning(f"Windows mutex lock failed, falling back to socket lock: {e}")

    _instance_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        _instance_socket.bind(("127.0.0.1", 49321))
        return True
    except OSError:
        return False


def _release_single_instance_lock():
    """Release singleton lock handles."""
    global _instance_socket, _instance_mutex

    if _instance_socket is not None:
        try:
            _instance_socket.close()
        except Exception:
            pass
        _instance_socket = None

    if _instance_mutex is not None:
        try:
            import ctypes
            ctypes.windll.kernel32.CloseHandle(_instance_mutex)
        except Exception:
            pass
        _instance_mutex = None


class DesktopGuardianApp:
    """Main application class."""

    def __init__(self, root: tk.Tk):
        """
        Initialize the app.

        Args:
            root (tk.Tk): Root tkinter window.
        """
        self.root = root
        self.root.title("Desktop Guardian - Monitoring")
        self.root.geometry("400x200")
        self.root.resizable(False, False)

        # Monitoring components
        self.controller = None
        self.overlay = None
        self.warning_popup = None
        self.monitoring_active = False
        self._controller_lock = threading.Lock()
        self._controller_preloaded = False

        # UI elements
        self.status_label = None
        self.start_button = None
        self.stop_button = None

        self._setup_ui()
        self._start_preload_controller()
        logger.info("=== Desktop Guardian Prototype Started ===")

    def _start_preload_controller(self):
        """Preload detector/controller in background so Start Monitoring is faster."""
        def _worker():
            try:
                preloaded = MonitoringController(
                    on_intervention_trigger=self._on_intervention_trigger,
                    on_intervention_dismiss=None
                )
                with self._controller_lock:
                    if self.controller is None and not self.monitoring_active:
                        self.controller = preloaded
                        self._controller_preloaded = True
                        logger.info("Monitoring controller preloaded")
                    else:
                        preloaded.close()
            except Exception as e:
                logger.warning(f"Controller preload failed: {e}")

        threading.Thread(target=_worker, daemon=True).start()

    def _setup_ui(self):
        """Setup the main UI."""
        # Title
        title_font = ("Arial", 14, "bold")
        title = tk.Label(
            self.root,
            text="Desktop Guardian",
            font=title_font,
            fg="#333333"
        )
        title.pack(pady=(20, 10))

        # Status
        status_font = ("Arial", 11)
        self.status_label = tk.Label(
            self.root,
            text="Status: Idle",
            font=status_font,
            fg="#666666"
        )
        self.status_label.pack(pady=10)

        # Button frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=20)

        # Start button
        self.start_button = tk.Button(
            button_frame,
            text="Start Monitoring",
            command=self.start_monitoring,
            font=("Arial", 10),
            padx=15,
            pady=8,
            bg="#4CAF50",
            fg="white",
            border=0,
            relief=tk.FLAT,
            cursor="hand2"
        )
        self.start_button.pack(side=tk.LEFT, padx=5)

        # Stop button
        self.stop_button = tk.Button(
            button_frame,
            text="Stop Monitoring",
            command=self.stop_monitoring,
            font=("Arial", 10),
            padx=15,
            pady=8,
            bg="#f44336",
            fg="white",
            border=0,
            relief=tk.FLAT,
            cursor="hand2",
            state=tk.DISABLED
        )
        self.stop_button.pack(side=tk.LEFT, padx=5)

        # Test popup button
        self.test_button = tk.Button(
            button_frame,
            text="Test Popup",
            command=self.test_popup,
            font=("Arial", 10),
            padx=15,
            pady=8,
            bg="#2196F3",
            fg="white",
            border=0,
            relief=tk.FLAT,
            cursor="hand2"
        )
        self.test_button.pack(side=tk.LEFT, padx=5)

        # Info
        info_text = (
            "This prototype monitors your screen for explicit content.\n"
            "Click 'Start Monitoring' to begin.\n"
            "System will intervene if explicit content is detected."
        )
        info_font = ("Arial", 9)
        info_label = tk.Label(
            self.root,
            text=info_text,
            font=info_font,
            fg="#999999",
            justify=tk.LEFT
        )
        info_label.pack(pady=(20, 10))

    def start_monitoring(self):
        """Start the monitoring loop."""
        try:
            if self.monitoring_active:
                logger.warning("Monitoring already active")
                return

            logger.info("User started monitoring")

            # Create overlay and popup (but don't show yet)
            self.overlay = InterventionOverlay(
                self.root,
                use_blurred_screenshot=config.USE_BLURRED_SCREENSHOT_OVERLAY
            )
            self.warning_popup = WarningPopup(
                self.root,
                on_close=self._on_popup_close,
                on_educate=self._on_educate_clicked
            )

            # Use preloaded controller when available, else create on demand.
            with self._controller_lock:
                if self.controller is None:
                    self.controller = MonitoringController(
                        on_intervention_trigger=self._on_intervention_trigger,
                        on_intervention_dismiss=None
                    )
                else:
                    # Refresh callbacks in case UI components were recreated.
                    self.controller.on_intervention_trigger = self._on_intervention_trigger
                    self.controller.on_intervention_dismiss = None

            # Start monitoring
            self.controller.start()
            self.monitoring_active = True

            # Update UI
            self.status_label.config(text="Status: Monitoring Active ✓", fg="#4CAF50")
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)

            logger.info("Monitoring started successfully")

        except Exception as e:
            logger.error(f"Failed to start monitoring: {e}")
            messagebox.showerror("Error", f"Failed to start monitoring:\n{e}")

    def stop_monitoring(self):
        """Stop the monitoring loop."""
        try:
            logger.info("User stopped monitoring")

            if self.controller:
                self.controller.stop()
                # Keep controller warm for faster subsequent starts.

            self.monitoring_active = False

            # Update UI
            self.status_label.config(text="Status: Idle", fg="#666666")
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)

            logger.info("Monitoring stopped")

        except Exception as e:
            logger.error(f"Failed to stop monitoring: {e}")
            messagebox.showerror("Error", f"Failed to stop monitoring:\n{e}")

    def test_popup(self):
        """Test the intervention popup manually."""
        try:
            logger.info("Testing popup manually")

            # Create overlay and popup if not already created
            if self.overlay is None:
                self.overlay = InterventionOverlay(
                    self.root,
                    use_blurred_screenshot=config.USE_BLURRED_SCREENSHOT_OVERLAY
                )
            if self.warning_popup is None:
                self.warning_popup = WarningPopup(
                    self.root,
                    on_close=self._on_popup_close,
                    on_educate=self._on_educate_clicked
                )

            # Create a dummy frame for testing (or capture current screen)
            import numpy as np
            frame = np.zeros((1080, 1920, 3), dtype=np.uint8)  # Dummy black frame

            # Show intervention UI
            self._show_intervention_ui(frame)

            logger.info("Test popup triggered")

        except Exception as e:
            logger.error(f"Failed to test popup: {e}")
            messagebox.showerror("Error", f"Failed to test popup:\n{e}")

    def _on_intervention_trigger(self, frame):
        """
        Called when intervention is triggered.

        Args:
            frame: Screen frame that triggered the intervention.
        """
        try:
            logger.info("Intervention triggered!")

            # UI operations must run on Tk main thread for fast/reliable display.
            self.root.after(0, lambda: self._show_intervention_ui(frame))

        except Exception as e:
            logger.error(f"Error during intervention: {e}")

    def _show_intervention_ui(self, frame):
        """Render intervention overlay/popup on Tk main thread."""
        try:
            if self.overlay:
                self.overlay.show(frame)

            # Keep popup almost immediate while giving overlay one paint cycle.
            if self.warning_popup:
                self.root.after(80, self.warning_popup.show)
        except Exception as e:
            logger.error(f"Error showing intervention UI: {e}")

    def _on_popup_close(self):
        """Called when warning popup is closed."""
        try:
            logger.info("Intervention dismissed")

            # Hide overlay
            if self.overlay:
                self.overlay.hide()

            # Notify controller
            if self.controller:
                self.controller.dismiss_intervention()

        except Exception as e:
            logger.error(f"Error closing popup: {e}")

    def _on_educate_clicked(self):
        """Pause monitoring while the user is on the education site to avoid re-triggering."""
        try:
            if self.controller:
                self.controller.pause_monitoring(config.EDUCATION_PAUSE_SECONDS)
                logger.info(f"Monitoring paused {config.EDUCATION_PAUSE_SECONDS}s for education session")
        except Exception as e:
            logger.error(f"Error pausing monitoring for education: {e}")

    def on_closing(self):
        """Handle app close."""
        logger.info("App closing")
        self.stop_monitoring()
        if self.controller:
            self.controller.close()
            self.controller = None
        self.root.destroy()


def main():
    """Main entry point."""
    logger.info("Starting Desktop Guardian Prototype")

    # Ensure single app instance to avoid multiple monitoring windows.
    if not _acquire_single_instance_lock():
        logger.warning("Another Desktop Guardian instance is already running")
        messagebox.showwarning(
            "Desktop Guardian",
            "Desktop Guardian is already running. Close the existing window first."
        )
        return

    # Improve DPI behavior on Windows so fullscreen sizing is accurate.
    if sys.platform.startswith("win"):
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

    # Create root window
    root = tk.Tk()

    # Create app
    app = DesktopGuardianApp(root)

    # Handle window close
    root.protocol("WM_DELETE_WINDOW", app.on_closing)

    logger.info("Showing main window")
    root.mainloop()

    _release_single_instance_lock()

    logger.info("Desktop Guardian Prototype Ended")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)
