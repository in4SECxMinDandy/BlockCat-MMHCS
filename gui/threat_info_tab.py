"""Tab Thông Tin Mối Đe Dọa — chi tiết về nhóm ALPHV / BlackCat."""

import customtkinter as ctk

from gui.theme import (
    ACCENT_ORANGE,
    ACCENT_BLUE,
    BG_CARD,
    BG_DARK,
    BORDER_COLOR,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)


class ThreatInfoTab(ctk.CTkFrame):
    """Tab hiển thị thông tin về nhóm ALPHV và đặc điểm kỹ thuật của BlackCat."""

    def __init__(self, master) -> None:
        super().__init__(master, fg_color=BG_DARK, border_width=0)
        self._build_ui()

    def _build_ui(self) -> None:
        """Xây dựng UI tab thông tin mối đe dọa."""
        header = ctk.CTkLabel(
            self,
            text="Thông Tin Mối Đe Dọa — ALPHV / BlackCat",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=ACCENT_ORANGE,
        )
        header.pack(pady=(20, 10))

        scroll_frame = ctk.CTkScrollableFrame(self, fg_color=BG_DARK, border_color=BORDER_COLOR, corner_radius=8)
        scroll_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # --- Giới thiệu ---
        intro = ctk.CTkFrame(scroll_frame, fg_color=BG_CARD, border_color=BORDER_COLOR, border_width=1, corner_radius=8)
        intro.pack(fill="x", pady=10)
        ctk.CTkLabel(intro, text="Tổng Quan", font=ctk.CTkFont(size=16, weight="bold"), text_color=ACCENT_ORANGE).pack(anchor="w", padx=15, pady=(10, 5))
        ctk.CTkLabel(
            intro,
            text=(
                "BlackCat (còn gọi là ALPHV, Noberus) là một dòng ransomware-as-a-service (RaaS) "
                "xuất hiện lần đầu vào tháng 11/2021. Đây là một trong những nhóm ransomware "
                "sử dụng ngôn ngữ Rust để viết mã độc, cho phép đa nền tảng (Windows, Linux, VMware ESXi).\n\n"
                "Nhóm này nổi tiếng với việc tấn công các mục tiêu lớn, sử dụng mô hình affiliate "
                "và thường yêu cầu tiền chuộc bằng Bitcoin / Monero."
            ),
            font=ctk.CTkFont(size=12),
            wraplength=900,
            justify="left",
            text_color=TEXT_SECONDARY,
        ).pack(anchor="w", padx=15, pady=(0, 10))

        # --- Đặc điểm kỹ thuật ---
        tech = ctk.CTkFrame(scroll_frame, fg_color=BG_CARD, border_color=BORDER_COLOR, border_width=1, corner_radius=8)
        tech.pack(fill="x", pady=10)
        ctk.CTkLabel(tech, text="Đặc Điểm Kỹ Thuật Nổi Bật", font=ctk.CTkFont(size=16, weight="bold"), text_color=ACCENT_ORANGE).pack(anchor="w", padx=15, pady=(10, 5))

        tech_text = (
            "• Ngôn ngữ: Rust (cho phép biên dịch đa nền tảng)\n"
            "• Mã hóa: AES-128 / ChaCha20, sử dụng Windows CNG (BCrypt*) hoặc OpenSSL\n"
            "• Cấu hình: JSON nhúng được mã hóa / nén bên trong binary\n"
            "• Phần mở rộng: Tạo ngẫu nhiên cho file bị mã hóa (ví dụ: .zk5x9m)\n"
            "• Ghi chú đòi tiền chuộc: RECOVER-<random>-FILES.txt\n"
            "• Xóa shadow copy: vssadmin delete shadows, wbadmin DELETE SYSTEMSTATEBACKUP\n"
            "• Leo thang đặc quyền: UAC bypass, cmstplua, token impersonation\n"
            "• Lan rộng: PsExec, WMI, Rust anonymous pipe (__rust_anonymous_pipe)\n"
            "• Chống phân tích: Xóa bản ghi sự kiện, vô hiệu hóa recovery, mã hóa CFG\n"
        )
        ctk.CTkLabel(tech, text=tech_text, font=ctk.CTkFont(size=12), justify="left", text_color=TEXT_SECONDARY).pack(anchor="w", padx=15, pady=(0, 10))

        # --- Lịch sử tấn công ---
        history = ctk.CTkFrame(scroll_frame, fg_color=BG_CARD, border_color=BORDER_COLOR, border_width=1, corner_radius=8)
        history.pack(fill="x", pady=10)
        ctk.CTkLabel(history, text="Lịch Sử Tấn Công Đáng Chú Ý", font=ctk.CTkFont(size=16, weight="bold"), text_color=ACCENT_ORANGE).pack(anchor="w", padx=15, pady=(10, 5))

        hist_text = (
            "• 11/2021: BlackCat xuất hiện lần đầu, tuyên bố là 'kẻ thừa kế' của DarkSide / Alphv\n"
            "• 2022: Tấn công hàng loạt tổ chức y tế, giáo dục, sản xuất trên toàn cầu\n"
            "• 2023: FBI/CISA phát hành báo cáo AA23-353A cảnh báo về ALPHV\n"
            "• 12/2023: BlackCat tấn công hệ thống y tế Hoa Kỳ (Change Healthcare) — yêu cầu 22M USD\n"
            "• 2024: Các phiên bản mới xuất hiện với cải tiến chống phân tích và mã hóa nhanh hơn\n"
        )
        ctk.CTkLabel(history, text=hist_text, font=ctk.CTkFont(size=12), justify="left", text_color=TEXT_SECONDARY).pack(anchor="w", padx=15, pady=(0, 10))

        # --- IoC / Dấu hiệu nhận biết ---
        ioc = ctk.CTkFrame(scroll_frame, fg_color=BG_CARD, border_color=BORDER_COLOR, border_width=1, corner_radius=8)
        ioc.pack(fill="x", pady=10)
        ctk.CTkLabel(ioc, text="Dấu Hiệu Nhận Biết (IoC)", font=ctk.CTkFont(size=16, weight="bold"), text_color=ACCENT_ORANGE).pack(anchor="w", padx=15, pady=(10, 5))

        ioc_text = (
            "• Strings Rust: encrypt_app::windows, locker::core, rust_panic\n"
            "• API: BCryptEncrypt, BCryptGenerateSymmetricKey, NtSetInformationProcess\n"
            "• Section đặc biệt: .rustc, nhiều section (>8), entropy rất cao (>7.5)\n"
            "• CLI args: --access-token, --child, -v, -p, --no-prop-servers\n"
            "• Network: kết nối tới .onion qua Tor hoặc proxy công cộng\n"
            "• Ransom note chứa URL .onion và ID duy nhất để đàm phán\n"
        )
        ctk.CTkLabel(ioc, text=ioc_text, font=ctk.CTkFont(size=12), justify="left", text_color=TEXT_SECONDARY).pack(anchor="w", padx=15, pady=(0, 10))
