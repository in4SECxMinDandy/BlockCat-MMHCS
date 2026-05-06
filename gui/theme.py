"""BlackCat (ALPHV) Detector — Giao diện đặc trưng.

Bảng màu và style constants dùng chung cho toàn bộ GUI.
Phong cách: cyber-security dark — nền đen sâu, nhấn cam đỏ,
text xám bạc, thông báo màu neon. Hoàn toàn khác theme dark-blue mặc định.
"""

# ---------- Bảng màu chính ----------
BG_DARKEST = "#08080A"          # nền ứng dụng (gần như đen)
BG_DARK = "#0E0E11"             # nền content / tab
BG_CARD = "#151519"             # nền khung thông tin
BG_SIDEBAR = "#0A0A0C"          # nền sidebar

BORDER_COLOR = "#2A2A30"        # viền khung
BORDER_ACTIVE = "#FF4D00"     # viền khi active (cam đỏ BlackCat)

TEXT_PRIMARY = "#E8E8E8"        # text chính (trắng xám)
TEXT_SECONDARY = "#8A8A95"    # text phụ (xám bạc)
TEXT_MUTED = "#55555E"          # text mờ

ACCENT_ORANGE = "#FF4D00"     # màu nhấn chính — cam đỏ BlackCat
ACCENT_AMBER = "#FFB800"        # màu cảnh báo / nghi ngờ
ACCENT_GREEN = "#00E676"      # an toàn / thành công (neon green)
ACCENT_RED = "#FF1744"          # nguy hiểm / lỗi (neon red)
ACCENT_BLUE = "#00B0FF"         # thông tin phụ (neon xanh)

# ---------- Font ----------
FONT_HEADER = ("Consolas", 20, "bold")
FONT_SUBHEADER = ("Consolas", 16, "bold")
FONT_BODY = ("Consolas", 12)
FONT_BODY_BOLD = ("Consolas", 12, "bold")
FONT_SMALL = ("Consolas", 11)
FONT_MONO = ("Consolas", 12)


def style_button(
    btn,
    variant: str = "primary",
    width: int = 140,
    height: int = 32,
) -> None:
    """Áp dụng style BlackCat cho CTkButton.

    Args:
        btn: CTkButton instance.
        variant: 'primary' (cam), 'secondary' (xám), 'danger' (đỏ), 'success' (xanh).
        width: Chiều rộng nút.
        height: Chiều cao nút.
    """
    if variant == "primary":
        fg = ACCENT_ORANGE
        hover = "#CC3D00"
        text = "#FFFFFF"
    elif variant == "secondary":
        fg = "#1E1E22"
        hover = "#2A2A30"
        text = TEXT_PRIMARY
    elif variant == "danger":
        fg = ACCENT_RED
        hover = "#CC1236"
        text = "#FFFFFF"
    elif variant == "success":
        fg = "#00C853"
        hover = "#00A344"
        text = "#FFFFFF"
    else:
        fg = BG_CARD
        hover = BORDER_COLOR
        text = TEXT_PRIMARY

    btn.configure(
        fg_color=fg,
        hover_color=hover,
        text_color=text,
        font=FONT_BODY_BOLD,
        width=width,
        height=height,
        corner_radius=6,
        border_width=0,
    )


def style_sidebar_button(btn, active: bool = False) -> None:
    """Style cho nút sidebar.

    Args:
        btn: CTkButton trong sidebar.
        active: True nếu tab đang được chọn.
    """
    if active:
        btn.configure(
            fg_color=ACCENT_ORANGE,
            hover_color=ACCENT_ORANGE,
            text_color="#FFFFFF",
            font=FONT_BODY_BOLD,
            corner_radius=6,
        )
    else:
        btn.configure(
            fg_color="transparent",
            hover_color="#1A1A1E",
            text_color=TEXT_SECONDARY,
            font=FONT_BODY,
            corner_radius=6,
        )


def style_frame(frame) -> None:
    """Style chung cho các CTkFrame (card).

    Args:
        frame: CTkFrame instance.
    """
    frame.configure(
        fg_color=BG_CARD,
        border_color=BORDER_COLOR,
        border_width=1,
        corner_radius=8,
    )


def style_entry(entry) -> None:
    """Style cho CTkEntry.

    Args:
        entry: CTkEntry instance.
    """
    entry.configure(
        fg_color=BG_DARK,
        border_color=BORDER_COLOR,
        text_color=TEXT_PRIMARY,
        placeholder_text_color=TEXT_MUTED,
        font=FONT_BODY,
        corner_radius=6,
    )


def style_progressbar(pb) -> None:
    """Style cho CTkProgressBar với màu cam.

    Args:
        pb: CTkProgressBar instance.
    """
    pb.configure(
        progress_color=ACCENT_ORANGE,
        fg_color=BG_DARK,
        border_color=BORDER_COLOR,
        border_width=1,
        corner_radius=4,
    )


def style_textbox(tb) -> None:
    """Style cho CTkTextbox.

    Args:
        tb: CTkTextbox instance.
    """
    tb.configure(
        fg_color=BG_DARK,
        border_color=BORDER_COLOR,
        text_color=TEXT_PRIMARY,
        font=FONT_MONO,
        corner_radius=6,
    )
