"""
Fullscreen overlay for blocking/blurring explicit content.
Uses tkinter for a simple, reliable dark overlay.
"""

import tkinter as tk
from PIL import Image, ImageDraw, ImageTk
import numpy as np
import cv2
import threading
from utils.logger import logger
import config


class InterventionOverlay:
    """
    Fullscreen overlay to block content.
    Can display either a blurred screenshot or a dark semi-transparent overlay.
    """

    def __init__(self, root: tk.Tk, use_blurred_screenshot: bool = True):
        """
        Initialize the overlay.

        Args:
            root (tk.Tk): Root tkinter window.
            use_blurred_screenshot (bool): Use blurred screenshot or dark overlay.
        """
        self.root = root
        self.use_blurred_screenshot = use_blurred_screenshot
        self.overlay_window = None
        self.canvas = None
        self.photo_image = None

        logger.info(
            f"Overlay initialized (mode: "
            f"{'blurred screenshot' if use_blurred_screenshot else 'dark overlay'})"
        )

    def show(self, frame: np.ndarray = None):
        """
        Show the fullscreen overlay.

        Args:
            frame (np.ndarray): Frame to blur (required if use_blurred_screenshot=True).
        """
        try:
            if self.overlay_window is not None:
                # Overlay already visible; refresh image only.
                if self.use_blurred_screenshot and frame is not None:
                    self._show_blurred_screenshot(frame)
                return

            # Create borderless owned window so it does not appear as a separate taskbar item.
            self.overlay_window = tk.Toplevel(self.root)
            self.overlay_window.transient(self.root)
            self.overlay_window.overrideredirect(True)
            self.overlay_window.attributes('-topmost', True)
            try:
                self.overlay_window.wm_attributes('-toolwindow', True)
            except Exception:
                pass
            self.overlay_window.lift()
            self.overlay_window.focus_force()

            # Fill the whole primary display.
            screen_width = self.overlay_window.winfo_screenwidth()
            screen_height = self.overlay_window.winfo_screenheight()
            self.overlay_window.geometry(f"{screen_width}x{screen_height}+0+0")

            # Set background
            if self.use_blurred_screenshot and frame is not None:
                self._show_blurred_screenshot(frame)
            else:
                self._show_dark_overlay()

            logger.info("Overlay displayed")

        except Exception as e:
            logger.error(f"Failed to show overlay: {e}")

    def _show_blurred_screenshot(self, frame: np.ndarray):
        """Show a blurred screenshot as the overlay."""
        try:
            self.overlay_window.update_idletasks()
            screen_width = self.overlay_window.winfo_screenwidth()
            screen_height = self.overlay_window.winfo_screenheight()

            # Blur the frame heavily
            blurred = cv2.GaussianBlur(frame, (151, 151), 0)

            # Resize to full screen so the blur fully covers the display.
            # Capture frames may be downscaled for performance.
            blurred = cv2.resize(
                blurred,
                (screen_width, screen_height),
                interpolation=cv2.INTER_LINEAR
            )

            # Convert BGR to RGB
            blurred_rgb = cv2.cvtColor(blurred, cv2.COLOR_BGR2RGB)

            # Convert to PIL Image
            pil_image = Image.fromarray(blurred_rgb)

            # Convert to PhotoImage
            self.photo_image = ImageTk.PhotoImage(pil_image)

            # Create canvas with image
            if self.canvas is None:
                self.canvas = tk.Canvas(
                    self.overlay_window,
                    bg='black',
                    highlightthickness=0,
                    cursor='none'
                )
                self.canvas.pack(fill=tk.BOTH, expand=True)

            # Always repaint full area to avoid uncovered strips on DPI-scaled displays.
            self.canvas.delete("all")
            self.canvas.create_rectangle(
                0,
                0,
                screen_width,
                screen_height,
                fill='black',
                outline='black'
            )
            self.canvas.create_image(0, 0, image=self.photo_image, anchor=tk.NW)

        except Exception as e:
            logger.error(f"Failed to show blurred screenshot: {e}")
            self._show_dark_overlay()

    def _show_dark_overlay(self):
        """Show a dark semi-transparent overlay."""
        self.overlay_window.configure(bg='#1a1a1a')

        canvas = tk.Canvas(
            self.overlay_window,
            bg='#1a1a1a',
            highlightthickness=0,
            cursor='none'
        )
        canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas = canvas

        # Optional: add a semi-transparent effect with text
        screen_width = self.overlay_window.winfo_screenwidth()
        screen_height = self.overlay_window.winfo_screenheight()

        canvas.create_text(
            screen_width // 2,
            screen_height // 2,
            text="Content Blocked",
            font=("Arial", 48, "bold"),
            fill="#666666",
            width=screen_width - 100
        )

    def hide(self):
        """Hide the overlay."""
        try:
            if self.overlay_window:
                self.overlay_window.destroy()
                self.overlay_window = None
                self.canvas = None
                self.photo_image = None
            logger.info("Overlay hidden")
        except Exception as e:
            logger.error(f"Error hiding overlay: {e}")

    def is_visible(self) -> bool:
        """Check if overlay is currently visible."""
        return self.overlay_window is not None
