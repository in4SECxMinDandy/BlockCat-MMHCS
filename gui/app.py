"""BlackCat (ALPHV) Detector — Giao diện chính."""

import sys
from pathlib import Path

import customtkinter as ctk

from gui.dashboard_tab import DashboardTab
from gui.logs_tab import LogsTab
from gui.scan_tab import ScanTab
from gui.theme import (
    ACCENT_ORANGE,
    ACCENT_GREEN,
    BG_DARKEST,
    BG_SIDEBAR,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    style_sidebar_button,
)
from gui.threat_info_tab import ThreatInfoTab
from gui.training_tab import TrainingTab


def launch_gui() -> None:
    """Khởi động giao diện CustomTkinter với theme BlackCat."""
    ctk.set_appearance_mode("dark")
    # Không dùng theme mặc định — tự custom toàn bộ màu sắc

    app = BlackCatApp()
    app.mainloop()


class BlackCatApp(ctk.CTk):
    """Cửa sổ chính với giao diện sidebar."""

    def __init__(self) -> None:
        super().__init__()

        self.title("BlackCat (ALPHV) Detector v2.0")
        self.geometry("1050x700")
        self.minsize(800, 500)
        self.configure(fg_color=BG_DARKEST)

        icon_path = Path("assets/icon.ico")
        if icon_path.exists():
            try:
                self.iconbitmap(str(icon_path))
            except Exception:
                pass

        self._build_ui()
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self) -> None:
        """Xây dựng giao diện sidebar (trái) và nội dung (phải)."""
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # 1. Khung Sidebar (Bên trái) — nền đen sâu, viền phải cam mờ
        self.sidebar_frame = ctk.CTkFrame(
            self, width=220, corner_radius=0,
            fg_color=BG_SIDEBAR, border_width=0,
        )
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(6, weight=1)

        # Logo với icon mèo đơn giản bằng text + màu cam đỏ
        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame,
            text="\U0001F431 BlackCat\nDetector",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=ACCENT_ORANGE,
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 25))

        # Nút chuyển tab — style từ theme.py
        self.btn_dashboard = ctk.CTkButton(
            self.sidebar_frame, text="Bảng Điều Khiển",
            command=lambda: self.select_frame("dashboard"),
            anchor="w", height=36,
        )
        self.btn_dashboard.grid(row=1, column=0, padx=10, pady=4, sticky="ew")

        self.btn_scan = ctk.CTkButton(
            self.sidebar_frame, text="Quét File",
            command=lambda: self.select_frame("scan"),
            anchor="w", height=36,
        )
        self.btn_scan.grid(row=2, column=0, padx=10, pady=4, sticky="ew")

        self.btn_threat = ctk.CTkButton(
            self.sidebar_frame, text="Thông Tin Mối Đe Dọa",
            command=lambda: self.select_frame("threat_info"),
            anchor="w", height=36,
        )
        self.btn_threat.grid(row=3, column=0, padx=10, pady=4, sticky="ew")

        self.btn_training = ctk.CTkButton(
            self.sidebar_frame, text="Huấn Luyện",
            command=lambda: self.select_frame("training"),
            anchor="w", height=36,
        )
        self.btn_training.grid(row=4, column=0, padx=10, pady=4, sticky="ew")

        self.btn_logs = ctk.CTkButton(
            self.sidebar_frame, text="Logs",
            command=lambda: self.select_frame("logs"),
            anchor="w", height=36,
        )
        self.btn_logs.grid(row=5, column=0, padx=10, pady=4, sticky="ew")

        # 2. Khung Nội Dung (Bên phải) — nền đen sâu hơn
        self.content_frame = ctk.CTkFrame(
            self, corner_radius=0, fg_color=BG_DARKEST, border_width=0,
        )
        self.content_frame.grid(row=0, column=1, sticky="nsew")
        self.content_frame.grid_rowconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=1)

        # Các tab nội dung
        self.dashboard_tab = DashboardTab(self.content_frame)
        self.scan_tab = ScanTab(self.content_frame)
        self.scan_tab._on_scan_complete = self.dashboard_tab.update_summary
        self.threat_info_tab = ThreatInfoTab(self.content_frame)
        self.training_tab = TrainingTab(self.content_frame)
        self.logs_tab = LogsTab(self.content_frame)

        # 3. Status Bar
        self.status_bar = ctk.CTkLabel(
            self,
            text="Sẵn sàng | Công cụ nghiên cứu học thuật — sử dụng có trách nhiệm",
            anchor="w",
            font=ctk.CTkFont(size=11),
            text_color=TEXT_SECONDARY,
        )
        self.status_bar.grid(row=1, column=0, columnspan=2, padx=10, pady=(5, 5), sticky="w")

        # Khởi tạo trạng thái ban đầu
        self.select_frame("dashboard")
        self._check_engine_status()

    def select_frame(self, name: str) -> None:
        """Chuyển đổi giữa các frame/tab."""
        style_sidebar_button(self.btn_dashboard, active=(name == "dashboard"))
        style_sidebar_button(self.btn_scan, active=(name == "scan"))
        style_sidebar_button(self.btn_threat, active=(name == "threat_info"))
        style_sidebar_button(self.btn_training, active=(name == "training"))
        style_sidebar_button(self.btn_logs, active=(name == "logs"))

        # Hide all frames
        self.dashboard_tab.grid_forget()
        self.scan_tab.grid_forget()
        self.threat_info_tab.grid_forget()
        self.training_tab.grid_forget()
        self.logs_tab.grid_forget()

        # Show selected frame
        if name == "dashboard":
            self.dashboard_tab.grid(row=0, column=0, sticky="nsew")
        elif name == "scan":
            self.scan_tab.grid(row=0, column=0, sticky="nsew")
        elif name == "threat_info":
            self.threat_info_tab.grid(row=0, column=0, sticky="nsew")
        elif name == "training":
            self.training_tab.grid(row=0, column=0, sticky="nsew")
        elif name == "logs":
            self.logs_tab.grid(row=0, column=0, sticky="nsew")

    def _on_close(self) -> None:
        """Đóng cửa sổ."""
        self.destroy()
        sys.exit(0)

    def _check_engine_status(self) -> None:
        """Kiểm tra trạng thái ML và YARA khi khởi động."""
        model_path = Path("models/blackcat_rf_model.pkl")
        self.dashboard_tab.update_ml_status(model_path.exists())

        rules_dir = Path("rules")
        rule_files = ["blackcat.yar"]
        total_rules = 0
        all_loaded = True

        for rule_file in rule_files:
            rule_path = rules_dir / rule_file
            if rule_path.exists():
                try:
                    import yara
                    rules = yara.compile(filepath=str(rule_path))
                    count = 0
                    for _ in rules:
                        count += 1
                    total_rules += count
                except Exception:
                    all_loaded = False
            else:
                all_loaded = False

        self.dashboard_tab.update_yara_status(all_loaded and total_rules > 0, total_rules)
