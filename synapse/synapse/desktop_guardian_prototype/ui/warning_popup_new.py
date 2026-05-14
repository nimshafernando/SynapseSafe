"""Advanced warning popup with rounded card design."""

import os
import sys
import tkinter as tk
from tkinter import simpledialog
from PIL import Image, ImageTk
import time
from utils.logger import logger
from utils.links import open_url
import config


class WarningPopup:
    """Advanced intervention popup with centered card design."""

    def __init__(self, root: tk.Tk, on_close: callable = None):
        self.root = root
        self.on_close = on_close
        self.popup_window = None
        self.is_visible = False

        # UI elements
        self.shield_label = None
        self.shield_click_times = []

        logger.info("Warning popup initialized")

    def show(self):
        """Show the intervention popup centered on screen."""
        try:
            if self.is_visible and self.popup_window is not None:
                self.popup_window.lift()
                self.popup_window.focus_force()
                return

            # Create popup window
            self.popup_window = tk.Toplevel(self.root)
            self.popup_window.title("SafeGuard")
            self.popup_window.attributes("-topmost", True)
            
            # Window configuration
            self.popup_window.geometry("800x740")
            self.popup_window.resizable(False, False)
            self.popup_window.configure(bg="#1A1F3A")
            
            # Prevent closing
            self.popup_window.protocol("WM_DELETE_WINDOW", self._prevent_close)
            self.popup_window.bind("<Escape>", lambda e: self._prevent_close())
            
            # Center on screen
            self.popup_window.update_idletasks()
            width = self.popup_window.winfo_width()
            height = self.popup_window.winfo_height()
            screen_width = self.popup_window.winfo_screenwidth()
            screen_height = self.popup_window.winfo_screenheight()
            x = (screen_width - width) // 2
            y = (screen_height - height) // 2
            self.popup_window.geometry(f"+{x}+{y}")
            
            self.popup_window.grab_set()
            
            # Create main container with padding
            outer = tk.Frame(self.popup_window, bg="#1A1F3A")
            outer.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
            
            # Create card frame with dark navy background
            card = tk.Frame(outer, bg="#0D1B3E", relief=tk.FLAT, bd=0)
            card.pack(fill=tk.BOTH, expand=True)
            
            # Add header frame with close button
            header = tk.Frame(card, bg="#0D1B3E")
            header.pack(fill=tk.X, padx=24, pady=(16, 0))
            
            # Empty label to push close button to right
            spacer = tk.Label(header, bg="#0D1B3E")
            spacer.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            
            # Close button (top-right)
            close_btn = tk.Button(
                header,
                text="✕",
                command=self.hide,
                font=("Arial", 18, "bold"),
                bg="#0D1B3E",
                fg="#A855F7",
                activebackground="#1A2847",
                activeforeground="#5EEAD4",
                relief=tk.FLAT,
                bd=0,
                cursor="hand2",
                padx=8,
                pady=0,
                width=2,
                height=1
            )
            close_btn.pack(side=tk.RIGHT)
            
            # Add subtle top border
            border = tk.Frame(card, bg="#2A3E5F", height=2)
            border.pack(fill=tk.X)
            
            # Create content area
            content = tk.Frame(card, bg="#0D1B3E")
            content.pack(fill=tk.BOTH, expand=True, padx=24, pady=20)
            
            # Shield icon
            shield_frame = tk.Frame(content, bg="#0D1B3E")
            shield_frame.pack(pady=(0, 8))
            
            self.shield_label = tk.Label(
                shield_frame,
                text="🛡️",
                font=("Arial", 64),
                bg="#0D1B3E",
                fg="#A855F7"
            )
            self.shield_label.pack()
            self.shield_label.bind("<Button-1>", self._on_shield_click)
            
            # Logo image (if exists)
            logo_path = os.path.join(os.path.dirname(__file__), "..", "assets", "logo.png")
            if os.path.exists(logo_path):
                try:
                    logo_img = Image.open(logo_path)
                    logo_img.thumbnail((120, 120), Image.Resampling.LANCZOS)
                    logo_photo = ImageTk.PhotoImage(logo_img)
                    logo_label = tk.Label(
                        content,
                        image=logo_photo,
                        bg="#0D1B3E",
                        bd=0
                    )
                    logo_label.image = logo_photo
                    logo_label.pack(pady=(0, 8))
                except Exception as e:
                    logger.warning(f"Failed to load logo.png: {e}")
            
            # System badge
            badge = tk.Label(
                content,
                text="SYSTEM PROTECTED: SYNAPSESAFE DAEMON",
                font=("Courier New", 8, "bold"),
                bg="#0D1B3E",
                fg="#5EEAD4",
                justify=tk.CENTER
            )
            badge.pack(pady=(0, 10))
            
            # Title
            title = tk.Label(
                content,
                text="SynapseSafe: Behavioral Pause",
                font=("Arial", 22, "bold"),
                bg="#0D1B3E",
                fg="#FFFFFF",
                justify=tk.CENTER
            )
            title.pack(pady=(0, 6))
            
            # Subtitle
            subtitle = tk.Label(
                content,
                text="Current Intent: Seeking explicit content.",
                font=("Arial", 11, "bold"),
                bg="#0D1B3E",
                fg="#B8C5D6",
                justify=tk.CENTER
            )
            subtitle.pack(pady=(0, 12))
            
            # Quote box
            quote_frame = tk.Frame(content, bg="#0A0F25", relief=tk.FLAT)
            quote_frame.pack(fill=tk.X, pady=(0, 14))
            
            quote_text = tk.Label(
                quote_frame,
                text=(
                    '"Curiosity is normal, but this content is designed to\n'
                    'hijack your reward system, not educate you. Let\'s\n'
                    'redirect that curiosity to a moment of digital wellness."'
                ),
                font=("Arial", 10, "italic"),
                bg="#0A0F25",
                fg="#C8D3E5",
                justify=tk.CENTER
            )
            quote_text.pack(padx=14, pady=10)
            
            # Buttons frame
            buttons = tk.Frame(content, bg="#0D1B3E")
            buttons.pack(fill=tk.X, pady=(0, 12))
            
            # Educate Me button
            educate = tk.Button(
                buttons,
                text="🧠 Educate Me\n(AI Coach)",
                command=self._show_education_panel,
                font=("Arial", 10, "bold"),
                bg="#22C55E",
                fg="#FFFFFF",
                activebackground="#16A34A",
                activeforeground="#FFFFFF",
                relief=tk.FLAT,
                bd=0,
                cursor="hand2",
                padx=16,
                pady=8,
                wraplength=120
            )
            educate.pack(side=tk.LEFT, padx=(0, 8), fill=tk.BOTH, expand=True)
            
            # Ignore button
            ignore = tk.Button(
                buttons,
                text="✕ Ignore",
                command=self.hide,
                font=("Arial", 10, "bold"),
                bg="#EF4444",
                fg="#FFFFFF",
                activebackground="#DC2626",
                activeforeground="#FFFFFF",
                relief=tk.FLAT,
                bd=0,
                cursor="hand2",
                padx=16,
                pady=8,
                wraplength=120
            )
            ignore.pack(side=tk.LEFT, padx=(8, 0), fill=tk.BOTH, expand=True)
            
            # Disclaimer
            disclaimer = tk.Label(
                content,
                text="*This on-device check took <50ms. Your data never leaves your hand.",
                font=("Arial", 8),
                bg="#0D1B3E",
                fg="#7B8FAA",
                justify=tk.CENTER
            )
            disclaimer.pack(pady=(8, 0))
            
            self.is_visible = True
            logger.info("Warning popup displayed")

        except Exception as e:
            logger.error(f"Failed to show warning popup: {e}")

    def _on_shield_click(self, event):
        """Track triple-clicks on shield for password unlock."""
        current_time = time.time()
        self.shield_click_times = [t for t in self.shield_click_times if current_time - t < 0.5]
        self.shield_click_times.append(current_time)
        
        if len(self.shield_click_times) >= 3:
            self.shield_click_times = []
            self._prompt_unlock_password()

    def _prompt_unlock_password(self):
        """Prompt for password to dismiss intervention."""
        dialog = simpledialog.askstring(
            "SafeGuard Unlock",
            "Enter admin password to dismiss:",
            show="*"
        )
        
        if dialog and dialog == "admin":
            logger.info("Correct unlock password entered")
            self.hide()
            if self.on_close:
                self.on_close()
        else:
            logger.warning("Incorrect unlock password attempt")

    def _show_education_panel(self):
        """Show sex education resources panel."""
        logger.info("Education panel opened")
        try:
            open_url(config.SEX_EDUCATION_URL)
        except Exception as e:
            logger.error(f"Failed to open education URL: {e}")
        # Schedule hide with delay to allow URL to open
        if self.popup_window:
            self.popup_window.after(100, self.hide)

    def _prevent_close(self):
        """Prevent closing via Escape or Alt+F4."""
        logger.debug("Close attempt blocked")
        pass

    def hide(self):
        """Hide the warning popup."""
        try:
            if self.popup_window:
                self.is_visible = False
                try:
                    self.popup_window.grab_release()
                except Exception:
                    pass
                try:
                    self.root.focus_set()
                except Exception:
                    pass
                try:
                    self.popup_window.destroy()
                except Exception:
                    pass
                self.popup_window = None
            logger.info("Warning popup hidden")
        except Exception as e:
            logger.error(f"Error hiding warning popup: {e}")
