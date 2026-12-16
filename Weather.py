
import tkinter as tk
from datetime import datetime
import urllib.request
import urllib.parse
import json
import threading


# ==========================================
# INFOTECHCENTER V2
# WEATHER SYSTEM V1.2
# LIVE WEATHER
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
GREEN = "#20C875"
BLUE_BUTTON = "#0878B9"


# ==========================================
# VEHICLE LOCATION
# ==========================================

LOCATION_NAME = "Dollar General"

VEHICLE_ADDRESS = "5183 W D Ave, Kalamazoo, MI"

LATITUDE = 42.3760
LONGITUDE = -85.6524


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
# CURRENT WEATHER
# ==========================================

current_card = create_card(
    top_section,
    width=510,
    height=235
)

current_card.pack(side="left", fill="y", padx=(0, 10))

card_title(current_card, "CURRENT WEATHER")

weather_display = tk.Frame(current_card, bg=PANEL)
weather_display.pack(fill="both", expand=True, padx=15)

icon_frame = tk.Frame(weather_display, bg=PANEL)
icon_frame.pack(side="left", padx=12)

weather_icon = tk.Label(
    icon_frame,
    text="☁",
    font=("Segoe UI Symbol", 72),
    fg=WHITE,
    bg=PANEL
)
weather_icon.pack()

snow_icon = tk.Label(
    icon_frame,
    text="❄  ❄  ❄",
    font=("Segoe UI Symbol", 19),
    fg=LIGHT_BLUE,
    bg=PANEL
)
snow_icon.pack()

temperature_frame = tk.Frame(weather_display, bg=PANEL)
temperature_frame.pack(side="left", padx=10, fill="y")

temperature_label = tk.Label(
    temperature_frame,
    text="--°F",
    font=("Arial", 59, "bold"),
    fg=WHITE,
    bg=PANEL
)
temperature_label.pack(anchor="w")

condition_label = tk.Label(
    temperature_frame,
    text="Loading...",
    font=("Arial", 24, "bold"),
    fg=ACCENT,
    bg=PANEL
)
condition_label.pack(anchor="w")

feels_label = tk.Label(
    temperature_frame,
    text="Feels Like: --°F",
    font=("Arial", 15),
    fg=WHITE,
    bg=PANEL
)
feels_label.pack(anchor="w", pady=4)

location_label = tk.Label(
    current_card,
    text="📍  " + LOCATION_NAME,
    font=("Arial", 15),
    fg=LIGHT_BLUE,
    bg=PANEL
)
location_label.pack(anchor="w", padx=20, pady=(0, 9))


# ==========================================
# WEATHER CONDITIONS
# ==========================================

conditions_card = create_card(
    top_section,
    width=350,
    height=235
)

conditions_card.pack(side="right", fill="y")

card_title(conditions_card, "CONDITIONS")

condition_values = {}

conditions = [
    "Wind Speed:",
    "Humidity:",
    "Visibility:",
    "Pressure:"
]

for name in conditions:

    row = tk.Frame(conditions_card, bg=PANEL)
    row.pack(fill="x", padx=15, pady=7)

    tk.Label(
        row,
        text=name,
        font=("Arial", 13),
        fg=WHITE,
        bg=PANEL
    ).pack(side="left")

    value_label = tk.Label(
        row,
        text="--",
        font=("Arial", 13, "bold"),
        fg=LIGHT_BLUE,
        bg=PANEL
    )

    value_label.pack(side="right")

    condition_values[name] = value_label

tk.Frame(
    conditions_card,
    bg=ACCENT,
    height=1
).pack(fill="x", padx=12, pady=(5, 4))

updated_label = tk.Label(
    conditions_card,
    text="Last Updated: Waiting...",
    font=("Arial", 10),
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

forecast_frame = tk.Frame(forecast_card, bg=PANEL)
forecast_frame.pack(fill="both", expand=True, padx=10, pady=(0, 8))

forecast_labels = []

for index in range(5):

    day_frame = tk.Frame(forecast_frame, bg=PANEL)

    day_frame.pack(
        side="left",
        fill="both",
        expand=True
    )

    day_label = tk.Label(
        day_frame,
        text="---",
        font=("Arial", 13, "bold"),
        fg=WHITE,
        bg=PANEL
    )
    day_label.pack(pady=(0, 2))

    icon_label = tk.Label(
        day_frame,
        text="☁",
        font=("Segoe UI Emoji", 29),
        fg=LIGHT_BLUE,
        bg=PANEL
    )
    icon_label.pack(pady=1)

    temp_label = tk.Label(
        day_frame,
        text="--° / --°",
        font=("Arial", 14, "bold"),
        fg=LIGHT_BLUE,
        bg=PANEL
    )
    temp_label.pack(pady=2)

    forecast_labels.append(
        (day_label, icon_label, temp_label)
    )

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
# WEATHER ALERTS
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

alert_label = tk.Label(
    alert_card,
    text="Checking official weather alerts...",
    font=("Arial", 10),
    fg=WHITE,
    bg=PANEL,
    wraplength=590,
    justify="left"
)

alert_label.pack(anchor="w", padx=15)



# ==========================================
# WEATHER CODE TRANSLATION
# ==========================================

def get_weather_description(code):

    weather_codes = {
        0: ("Clear Sky", "☀"),
        1: ("Mostly Clear", "🌤"),
        2: ("Partly Cloudy", "⛅"),
        3: ("Overcast", "☁"),
        45: ("Fog", "🌫"),
        48: ("Fog", "🌫"),
        51: ("Light Drizzle", "🌧"),
        53: ("Drizzle", "🌧"),
        55: ("Heavy Drizzle", "🌧"),
        56: ("Freezing Drizzle", "🌨"),
        57: ("Freezing Drizzle", "🌨"),
        61: ("Light Rain", "🌧"),
        63: ("Rain", "🌧"),
        65: ("Heavy Rain", "🌧"),
        66: ("Freezing Rain", "🌨"),
        67: ("Freezing Rain", "🌨"),
        71: ("Light Snow", "🌨"),
        73: ("Snow", "❄"),
        75: ("Heavy Snow", "❄"),
        77: ("Snow Grains", "❄"),
        80: ("Rain Showers", "🌦"),
        81: ("Rain Showers", "🌧"),
        82: ("Heavy Showers", "🌧"),
        85: ("Snow Showers", "🌨"),
        86: ("Heavy Snow Showers", "❄"),
        95: ("Thunderstorm", "⛈"),
        96: ("Thunderstorm", "⛈"),
        99: ("Thunderstorm", "⛈")
    }

    return weather_codes.get(code, ("Unknown", "☁"))


# ==========================================
# WIND DIRECTION
# ==========================================

def get_wind_direction(degrees):

    directions = [
        "N", "NNE", "NE", "ENE",
        "E", "ESE", "SE", "SSE",
        "S", "SSW", "SW", "WSW",
        "W", "WNW", "NW", "NNW"
    ]

    index = int((degrees + 11.25) / 22.5) % 16

    return directions[index]


# ==========================================
# GET WEATHER FROM OPEN-METEO
# ==========================================

def get_weather():

    parameters = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,

        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "weather_code,"
            "wind_speed_10m,"
            "wind_direction_10m,"
            "surface_pressure"
        ),

        "hourly": "visibility",

        "daily": (
            "weather_code,"
            "temperature_2m_max,"
            "temperature_2m_min"
        ),

        "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph",
        "timezone": "auto",
        "forecast_days": 5
    }

    url = (
        "https://api.open-meteo.com/v1/forecast?"
        + urllib.parse.urlencode(parameters)
    )

    try:

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "InfoTechCenterV2"}
        )

        with urllib.request.urlopen(
            request,
            timeout=15
        ) as response:

            data = json.loads(response.read().decode("utf-8"))

        window.after(
            0,
            lambda: update_weather(data)
        )

    except Exception as error:

        window.after(
            0,
            lambda: weather_error(str(error))
        )


# ==========================================
# UPDATE WEATHER DISPLAY
# ==========================================

def update_weather(data):

    current = data["current"]
    daily = data["daily"]

    # Current weather

    temperature_label.config(
        text=f"{round(current['temperature_2m'])}°F"
    )

    description, icon = get_weather_description(
        current["weather_code"]
    )

    condition_label.config(text=description)

    weather_icon.config(text=icon)

    if "Snow" in description:
        snow_icon.config(text="❄  ❄  ❄")
    elif "Rain" in description or "Drizzle" in description:
        snow_icon.config(text="💧  💧  💧")
    else:
        snow_icon.config(text="")

    feels_label.config(
        text=f"Feels Like: {round(current['apparent_temperature'])}°F"
    )

    # Weather conditions

    wind = round(current["wind_speed_10m"])

    direction = get_wind_direction(
        current["wind_direction_10m"]
    )

    condition_values["Wind Speed:"].config(
        text=f"{wind} mph {direction}"
    )

    condition_values["Humidity:"].config(
        text=f"{current['relative_humidity_2m']}%"
    )

    # Find the closest hourly visibility reading

    hourly = data["hourly"]

    current_hour = current["time"][:13]

    visibility_index = 0

    for index, time_value in enumerate(hourly["time"]):

        if time_value[:13] == current_hour:
            visibility_index = index
            break

    visibility_miles = (
        hourly["visibility"][visibility_index] / 1609.344
    )

    condition_values["Visibility:"].config(
        text=f"{visibility_miles:.1f} mi"
    )

    pressure = current["surface_pressure"] * 0.029529983

    condition_values["Pressure:"].config(
        text=f"{pressure:.2f} inHg"
    )

    # Last updated

    try:
        update_time = datetime.fromisoformat(current["time"])
        formatted_time = update_time.strftime("%I:%M %p")
    except ValueError:
        formatted_time = current["time"]

    updated_label.config(
        text=f"Last Updated: {formatted_time}"
    )

    # Five-day forecast

    for index in range(5):

        date = datetime.strptime(
            daily["time"][index],
            "%Y-%m-%d"
        )

        day_name = (
            "Today" if index == 0
            else date.strftime("%a")
        )

        high = round(
            daily["temperature_2m_max"][index]
        )

        low = round(
            daily["temperature_2m_min"][index]
        )

        forecast_code = daily["weather_code"][index]

        forecast_description, forecast_icon = (
            get_weather_description(forecast_code)
        )

        day_label, icon_label, temp_label = (
            forecast_labels[index]
        )

        day_label.config(text=day_name.upper())

        icon_label.config(text=forecast_icon)

        temp_label.config(
            text=f"{high}° / {low}°"
        )

    # Alerts are not included in this API request.

    alert_label.config(
        text="Live forecast connected. Official weather alerts are not connected yet."
    )

    status_label.config(
        text="LIVE WEATHER CONNECTED",
        fg="#20C875"
    )

    refresh_button.config(
        state="normal",
        text="REFRESH\nWEATHER"
    )


# ==========================================
# WEATHER ERROR
# ==========================================

def weather_error(error):

    status_label.config(
        text="WEATHER CONNECTION ERROR",
        fg=YELLOW
    )

    alert_label.config(
        text="Unable to retrieve weather. Check your internet connection and try again."
    )

    refresh_button.config(
        state="normal",
        text="RETRY\nWEATHER"
    )

    print("WEATHER ERROR:", error)

# ==========================================
# NATIONAL WEATHER SERVICE ALERTS
# ==========================================

def get_alerts():

    url = (
        "https://api.weather.gov/alerts/active?"
        f"point={LATITUDE},{LONGITUDE}"
    )

    try:

        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": "InfoTechCenterV2/1.2",
                "Accept": "application/geo+json"
            }
        )

        with urllib.request.urlopen(
            request,
            timeout=15
        ) as response:

            data = json.loads(
                response.read().decode("utf-8")
            )

        window.after(
            0,
            lambda: update_alerts(data)
        )

    except Exception as error:

        window.after(
            0,
            lambda: alert_error(str(error))
        )


# ==========================================
# DISPLAY WEATHER ALERTS
# ==========================================

def update_alerts(data):

    features = data.get("features", [])

    if not features:

        alert_card.config(
            highlightbackground="#20C875"
        )

        alert_label.config(
            text="NO ACTIVE WEATHER ALERTS\n"
                 "No official NWS alerts for the vehicle's location.",
            fg=GREEN
        )

        print("NWS: No active alerts.")

        return

    # Get the most relevant alert.
    # NWS generally returns active alerts by relevance.

    alert = features[0]
    properties = alert.get("properties", {})

    event = properties.get(
        "event", "Weather Alert"
    )

    severity = properties.get(
        "severity", "Unknown"
    )

    headline = properties.get(
        "headline", ""
    )

    if not headline:
        headline = properties.get(
            "description", "See official alert details."
        )

    # Select border color based on severity.

    severity_colors = {
        "Extreme": "#FF3030",
        "Severe": "#E74C3C",
        "Moderate": "#E67E22",
        "Minor": YELLOW,
        "Unknown": YELLOW
    }

    border_color = severity_colors.get(
        severity, YELLOW
    )

    alert_card.config(
        highlightbackground=border_color
    )

    # Keep the headline short enough for the dashboard.

    headline = headline.replace("\n", " ").strip()

    if len(headline) > 130:
        headline = headline[:127] + "..."

    alert_text = (
        f"{severity.upper()} - {event}\n"
        f"{headline}"
    )

    if len(features) > 1:
        alert_text += (
            f"\n+ {len(features) - 1} additional active alert(s)"
        )

    alert_label.config(
        text=alert_text,
        fg=WHITE
    )

    print("ACTIVE NWS ALERT:", event)
    print("SEVERITY:", severity)


# ==========================================
# ALERT CONNECTION ERROR
# ==========================================

def alert_error(error):

    alert_card.config(
        highlightbackground=YELLOW
    )

    alert_label.config(
        text="UNABLE TO CHECK OFFICIAL WEATHER ALERTS\n"
             "Please check your internet connection and retry.",
        fg=YELLOW
    )

    print("NWS ALERT ERROR:", error)

# ==========================================
# REFRESH BUTTON
# ==========================================


def refresh_display():

    refresh_button.config(
        state="disabled",
        text="LOADING..."
    )

    status_label.config(
        text="CONNECTING TO WEATHER...",
        fg=YELLOW
    )

    # Get live weather

    threading.Thread(
        target=get_weather,
        daemon=True
    ).start()

    # Get official NWS alerts

    threading.Thread(
        target=get_alerts,
        daemon=True
    ).start()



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
# CONNECTION STATUS
# ==========================================

status_label = tk.Label(
    window,
    text="STARTING WEATHER SYSTEM...",
    font=("Arial", 9, "bold"),
    fg=YELLOW,
    bg=BG
)

status_label.pack(pady=(0, 3))


# ==========================================
# START PROGRAM
# ==========================================

refresh_display()

window.mainloop()
