"""Tab Bảng Điều Khiển — tổng quan trạng thái và kết quả quét gần nhất (BlackCat)."""

import customtkinter as ctk

from gui.theme import (
    ACCENT_GREEN,
    ACCENT_ORANGE,
    ACCENT_RED,
    BG_CARD,
    BG_DARK,
    BORDER_COLOR,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    style_frame,
)


class DashboardTab(ctk.CTkFrame):
    """Bảng điều khiển hiển thị trạng thái engine và tóm tắt quét."""

    def __init__(self, master) -> None:
        super().__init__(master, fg_color=BG_DARK, border_width=0)
        self._build_ui()

    def _build_ui(self) -> None:
        """Xây dựng UI bảng điều khiển."""
        header = ctk.CTkLabel(
            self,
            text="BlackCat (ALPHV) Detector — Bảng Điều Khiển",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=ACCENT_ORANGE,
        )
        header.pack(pady=(20, 10))

        desc = ctk.CTkLabel(
            self,
            text="Phát hiện chuyên biệt Ransomware BlackCat/ALPHV: ML Engine + PE Analyzer + YARA Rules",
            font=ctk.CTkFont(size=13),
            text_color=TEXT_SECONDARY,
        )
        desc.pack(pady=(0, 20))

        status_frame = ctk.CTkFrame(self, fg_color=BG_CARD, border_color=BORDER_COLOR, border_width=1, corner_radius=8)
        status_frame.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(
            status_frame,
            text="Trạng Thái Engine Phát Hiện",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color=TEXT_PRIMARY,
        ).pack(pady=(10, 5))

        self.ml_status = ctk.CTkLabel(status_frame, text="ML Engine: Chưa Tải", text_color=ACCENT_ORANGE, font=ctk.CTkFont(size=12))
        self.ml_status.pack(anchor="w", padx=20, pady=2)

        self.pe_status = ctk.CTkLabel(status_frame, text="PE Analyzer: Sẵn Sàng", text_color=ACCENT_GREEN, font=ctk.CTkFont(size=12))
        self.pe_status.pack(anchor="w", padx=20, pady=2)

        self.yara_status = ctk.CTkLabel(status_frame, text="YARA Engine: Chưa Tải", text_color=ACCENT_ORANGE, font=ctk.CTkFont(size=12))
        self.yara_status.pack(anchor="w", padx=20, pady=2)

        summary_frame = ctk.CTkFrame(self, fg_color=BG_CARD, border_color=BORDER_COLOR, border_width=1, corner_radius=8)
        summary_frame.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(
            summary_frame,
            text="Tóm Tắt Lần Quét Gần Nhất",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color=TEXT_PRIMARY,
        ).pack(pady=(10, 5))

        self.summary_text = ctk.CTkLabel(
            summary_frame,
            text="Chưa có lần quét nào.\n\nChạy quét từ tab Quét File để xem kết quả tại đây.",
            font=ctk.CTkFont(size=12),
            justify="left",
            text_color=TEXT_SECONDARY,
        )
        self.summary_text.pack(pady=(5, 15), padx=20, anchor="w")


    def update_ml_status(self, loaded: bool) -> None:
        """Cập nhật trạng thái ML Engine.

        Args:
            loaded: True nếu model đã được tải.
        """
        if loaded:
            self.ml_status.configure(text="ML Engine: Đã Tải", text_color=ACCENT_GREEN)
        else:
            self.ml_status.configure(text="ML Engine: Chưa Tải", text_color=ACCENT_ORANGE)

    def update_yara_status(self, loaded: bool, rule_count: int = 0) -> None:
        """Cập nhật trạng thái YARA Engine.

        Args:
            loaded: True nếu rules đã được tải.
            rule_count: Số lượng rule đã biên dịch.
        """
        if loaded:
            self.yara_status.configure(
                text=f"YARA Engine: Đã Tải ({rule_count} rules)", text_color=ACCENT_GREEN
            )
        else:
            self.yara_status.configure(text="YARA Engine: Chưa Tải", text_color=ACCENT_ORANGE)

    def update_summary(self, summary: dict) -> None:
        """Cập nhật tóm tắt lần quét gần nhất.

        Args:
            summary: Dict từ ReportGenerator.generate_summary.
        """
        text = (
            f"Tổng số file đã quét: {summary.get('total', 0)}\n"
            f"Phát hiện BlackCat: {summary.get('blackcat', 0)}\n"
            f"Nghi ngờ: {summary.get('suspicious', 0)}\n"
            f"An toàn: {summary.get('benign', 0)}\n"
            f"YARA matches: {summary.get('yara_hits', 0)}\n"
        )
        self.summary_text.configure(text=text)
