"""Tab Logs — hiển thị nhật ký quét gần đây."""

import customtkinter as ctk

from gui.theme import ACCENT_ORANGE, BG_CARD, BG_DARK, BORDER_COLOR, TEXT_PRIMARY


class LogsTab(ctk.CTkFrame):
    """Tab hiển thị logs đơn giản."""

    def __init__(self, master) -> None:
        super().__init__(master, fg_color=BG_DARK, border_width=0)
        self._build_ui()

    def _build_ui(self) -> None:
        """Xây dựng UI tab logs."""
        header = ctk.CTkLabel(
            self,
            text="Nhật Ký Hệ Thống",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=ACCENT_ORANGE,
        )
        header.pack(pady=(15, 10))

        self.logs_text = ctk.CTkTextbox(
            self, wrap="word",
            fg_color=BG_CARD, border_color=BORDER_COLOR, text_color=TEXT_PRIMARY,
            font=ctk.CTkFont(size=12, family="Consolas"),
        )
        self.logs_text.pack(fill="both", expand=True, padx=15, pady=(5, 15))
        self.logs_text.insert("1.0", "Logs sẽ hiển thị ở đây sau khi quét hoặc huấn luyện...\n")
