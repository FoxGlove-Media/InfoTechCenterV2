
import tkinter as tk
from datetime import datetime


# ==========================================
# INFOTECHCENTER V2 - WEATHER SYSTEM
# VERSION 1.1
# ==========================================

window = tk.Tk()
window.title("InfoTechCenterV2 - Weather System")
window.geometry("900x620")
window.configure(bg="#101820")
window.resizable(False, False)


# ==========================================
# COLORS
# ==========================================

BG = "#101820"
PANEL = "#0D1B27"
ACCENT = "#00BFFF"
LIGHT_BLUE = "#85D6FF"
WHITE = "#F4F8FC"
GRAY = "#AAB7C4"
YELLOW = "#F1C40F"
BLUE_BUTTON = "#0878B9"


# ==========================================
# CARD CREATION
# ==========================================

def create_card(parent, width=None, height=None, border=ACCENT):

    card = tk.Frame(
        parent,
        bg=PANEL,
        highlightbackground=border,
        highlightthickness=2
    )

    if width:
        card.configure(width=width)

    if height:
        card.configure(height=height)

    card.pack_propagate(False)

    return card


def card_title(parent, text):

    tk.Label(
        parent,
        text=text,
        font=("Arial", 17, "bold"),
        fg=LIGHT_BLUE,
        bg=PANEL
    ).pack(anchor="w", padx=18, pady=(7, 4))


# ==========================================
# HEADER
# ==========================================

header = tk.Frame(window, bg=BG, height=58)
header.pack(fill="x", padx=15, pady=(8, 5))
header.pack_propagate(False)

tk.Label(
    header,
    text="INFOTECHCENTER V2",
    font=("Arial", 23, "bold"),
    fg=ACCENT,
    bg=BG
).pack(side="left", padx=10)

tk.Label(
    header,
    text="WEATHER SYSTEM",
    font=("Arial", 16, "bold"),
    fg=WHITE,
    bg=BG
).pack(side="right", padx=10)

# Header bottom line

tk.Frame(
    window,
    bg=ACCENT,
    height=2
).pack(fill="x", padx=15, pady=(0, 8))


# ==========================================
# TOP SECTION
# ==========================================

top_section = tk.Frame(window, bg=BG, height=235)
top_section.pack(fill="x", padx=15)
top_section.pack_propagate(False)


# ==========================================
# CURRENT WEATHER PANEL
# ==========================================

current_card = create_card(
    top_section,
    width=510,
    height=235
)

current_card.pack(side="left", fill="y", padx=(0, 10))

card_title(current_card, "CURRENT WEATHER")

weather_display = tk.Frame(
    current_card,
    bg=PANEL
)
weather_display.pack(fill="both", expand=True, padx=15)

# Weather icon

icon_frame = tk.Frame(weather_display, bg=PANEL)
icon_frame.pack(side="left", padx=12)

tk.Label(
    icon_frame,
    text="☁",
    font=("Segoe UI Symbol", 72),
    fg=WHITE,
    bg=PANEL
).pack()

tk.Label(
    icon_frame,
    text="❄  ❄  ❄",
    font=("Segoe UI Symbol", 19),
    fg=LIGHT_BLUE,
    bg=PANEL
).pack()

# Temperature information

temperature_frame = tk.Frame(
    weather_display,
    bg=PANEL
)
temperature_frame.pack(side="left", padx=10, fill="y")

tk.Label(
    temperature_frame,
    text="29°F",
    font=("Arial", 59, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w")

tk.Label(
    temperature_frame,
    text="Snow",
    font=("Arial", 24, "bold"),
    fg=ACCENT,
    bg=PANEL
).pack(anchor="w")

tk.Label(
    temperature_frame,
    text="Feels Like: 20°F",
    font=("Arial", 15),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", pady=4)

# Location

tk.Label(
    current_card,
    text="📍  Kalamazoo, MI",
    font=("Arial", 15),
    fg=LIGHT_BLUE,
    bg=PANEL
).pack(anchor="w", padx=20, pady=(0, 9))


# ==========================================
# WEATHER CONDITIONS PANEL
# ==========================================

conditions_card = create_card(
    top_section,
    width=350,
    height=210
)

conditions_card.pack(side="right", fill="y")

card_title(conditions_card, "CONDITIONS")

conditions = [
    ("Wind Speed:", "8 mph NW"),
    ("Humidity:", "87%"),
    ("Visibility:", "1.0 mi"),
    ("Pressure:", "29.92 inHg")
]

for name, value in conditions:

    row = tk.Frame(
        conditions_card,
        bg=PANEL
    )
    row.pack(fill="x", padx=15, pady=7)

    tk.Label(
        row,
        text=name,
        font=("Arial", 13),
        fg=WHITE,
        bg=PANEL
    ).pack(side="left")

    tk.Label(
        row,
        text=value,
        font=("Arial", 13, "bold"),
        fg=LIGHT_BLUE,
        bg=PANEL
    ).pack(side="right")


# Last updated

tk.Frame(
    conditions_card,
    bg=ACCENT,
    height=1
).pack(fill="x", padx=12, pady=(5, 4))

updated_label = tk.Label(
    conditions_card,
    text="Last Updated: --:--",
    font=("Arial", 11),
    fg=GRAY,
    bg=PANEL
)
updated_label.pack(pady=2)


# ==========================================
# FIVE DAY FORECAST
# ==========================================

forecast_card = create_card(
    window,
    width=870,
    height=170
)

forecast_card.pack(fill="x", padx=15, pady=10)

card_title(forecast_card, "5-DAY FORECAST")

forecast_frame = tk.Frame(
    forecast_card,
    bg=PANEL
)
forecast_frame.pack(fill="both", expand=True, padx=10, pady=(0, 8))

forecast_data = [
    ("TODAY", "❄", "32°", "24°"),
    ("TUE", "❄", "30°", "20°"),
    ("WED", "☁", "34°", "22°"),
    ("THU", "☀", "37°", "25°"),
    ("FRI", "🌧", "40°", "28°")
]

for index, (day, icon, high, low) in enumerate(forecast_data):

    day_frame = tk.Frame(
        forecast_frame,
        bg=PANEL
    )

    day_frame.pack(
        side="left",
        fill="both",
        expand=True
    )

    tk.Label(
        day_frame,
        text=day,
        font=("Arial", 13, "bold"),
        fg=WHITE,
        bg=PANEL
    ).pack(pady=(0, 2))

    tk.Label(
        day_frame,
        text=icon,
        font=("Segoe UI Emoji", 29),
        fg=LIGHT_BLUE,
        bg=PANEL
    ).pack(pady=1)

    temperature_row = tk.Frame(
        day_frame,
        bg=PANEL
    )
    temperature_row.pack()

    tk.Label(
        temperature_row,
        text=high,
        font=("Arial", 14, "bold"),
        fg=WHITE,
        bg=PANEL
    ).pack(side="left")

    tk.Label(
        temperature_row,
        text=" / " + low,
        font=("Arial", 14, "bold"),
        fg=LIGHT_BLUE,
        bg=PANEL
    ).pack(side="left")

    # Divider between forecast days

    if index < 4:

        tk.Frame(
            day_frame,
            bg=ACCENT,
            width=2
        ).place(
            relx=1.0,
            rely=0.15,
            relheight=0.85
        )


# ==========================================
# BOTTOM SECTION
# ==========================================

bottom_section = tk.Frame(
    window,
    bg=BG,
    height=85
)

bottom_section.pack(
    fill="x",
    padx=15,
    pady=(0, 10)
)

bottom_section.pack_propagate(False)


# ==========================================
# WEATHER ALERT PANEL
# ==========================================

alert_card = create_card(
    bottom_section,
    height=85,
    border=YELLOW
)

alert_card.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 12)
)

tk.Label(
    alert_card,
    text="⚠  WEATHER ALERTS",
    font=("Arial", 16, "bold"),
    fg=YELLOW,
    bg=PANEL
).pack(anchor="w", padx=15, pady=(8, 2))

tk.Label(
    alert_card,
    text="Winter Weather Advisory - Sample Alert",
    font=("Arial", 12),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", padx=15)


# ==========================================
# REFRESH BUTTON
# ==========================================

def refresh_display():

    current_time = datetime.now().strftime(
        "%I:%M %p, %b %d, %Y"
    )

    updated_label.config(
        text="Last Updated: " + current_time
    )


refresh_button = tk.Button(
    bottom_section,
    text="REFRESH\nWEATHER",
    font=("Arial", 15, "bold"),
    fg=WHITE,
    bg=BLUE_BUTTON,
    activebackground="#1598D5",
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=refresh_display,
    width=17
)

refresh_button.pack(
    side="right",
    fill="y"
)


# ==========================================
# START PROGRAM
# ==========================================

refresh_display()

window.mainloop()
