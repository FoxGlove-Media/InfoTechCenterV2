import os
import sys
import math
import random
import tkinter as tk
from tkinter import ttk
from datetime import datetime

# Load tkintermapview from the "packages" folder next to this file
APP_FOLDER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(APP_FOLDER, "packages"))

import tkintermapview
import requests

# =================================
# CREATE MAIN WINDOW
# =================================

window = tk.Tk()
window.title("Car Dashboard")
window.geometry("800x480")
window.configure(bg="#17202A")

DASHBOARD_SIZE = "800x480"
FUEL_SIZE = "900x580"

# Keeps track of the screen currently showing and the clock timer
current_screen = None
clock_job = None


# =================================
# BOOT-UP SCREEN
# =================================

boot_frame = tk.Frame(window, bg="#17202A")
boot_frame.pack(fill="both", expand=True)

boot_title = tk.Label(
    boot_frame,
    text="CAR SYSTEM STARTUP",
    font=("Arial", 28, "bold"),
    fg="white",
    bg="#17202A"
)
boot_title.pack(pady=(90, 20))

boot_message = tk.Label(
    boot_frame,
    text="Checking Sensors...",
    font=("Arial", 18),
    fg="#58D68D",
    bg="#17202A"
)
boot_message.pack(pady=10)

dots_label = tk.Label(
    boot_frame,
    text="...",
    font=("Arial", 30, "bold"),
    fg="white",
    bg="#17202A"
)
dots_label.pack(pady=5)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Custom.Horizontal.TProgressbar",
    troughcolor="#34495E",
    background="#58D68D",
    thickness=25
)

loading_bar = ttk.Progressbar(
    boot_frame,
    style="Custom.Horizontal.TProgressbar",
    orient="horizontal",
    length=450,
    mode="determinate",
    maximum=100
)
loading_bar.pack(pady=20)

loading_percent = tk.Label(
    boot_frame,
    text="0%",
    font=("Arial", 14),
    fg="white",
    bg="#17202A"
)
loading_percent.pack()


# =================================
# BOOT-UP ANIMATION
# =================================

booting = True
dot_count = 0
progress = 0


def blink_dots():
    global dot_count

    if not booting:
        return

    dot_count = (dot_count % 3) + 1
    dots_label.config(text="." * dot_count)
    window.after(400, blink_dots)


def update_loading():
    global progress

    if not booting:
        return

    if progress < 100:
        progress += 1

        loading_bar["value"] = progress
        loading_percent.config(text=f"{progress}%")

        if progress <= 33:
            boot_message.config(text="Checking Sensors...")
        elif progress <= 66:
            boot_message.config(text="Initializing Systems...")
        else:
            boot_message.config(text="Checking Navigation...")

        window.after(45, update_loading)

    else:
        boot_message.config(text="Startup Complete!")
        dots_label.config(text="")
        window.after(800, finish_startup)


# =================================
# FINISH STARTUP
# =================================

def finish_startup():
    global booting

    booting = False
    boot_frame.destroy()
    show_seatbelt_screen()


# =================================
# SEAT BELT REMINDER SCREEN
# =================================

def show_seatbelt_screen():

    seatbelt_frame = tk.Frame(window, bg="#17202A")
    seatbelt_frame.pack(fill="both", expand=True)

    reminder = tk.Label(
        seatbelt_frame,
        text="SAFETY FIRST!",
        font=("Arial", 30, "bold"),
        fg="#F1C40F",
        bg="#17202A"
    )
    reminder.pack(pady=(110, 20))

    message = tk.Label(
        seatbelt_frame,
        text="Please buckle your seat belt\nbefore we begin!",
        font=("Arial", 20),
        fg="white",
        bg="#17202A"
    )
    message.pack(pady=20)

    def continue_to_welcome():
        seatbelt_frame.destroy()
        show_dashboard()

    window.after(5000, continue_to_welcome)


# =================================
# SCREEN SWITCHING
# =================================

def go_to_fuel():
    """Turn the welcome screen into the fuel screen."""
    global current_screen, clock_job

    if clock_job is not None:
        window.after_cancel(clock_job)
        clock_job = None

    current_screen.destroy()
    window.geometry(FUEL_SIZE)
    show_fuel_screen()


def go_to_dashboard():
    """Return from the fuel screen to the welcome screen."""
    global current_screen

    current_screen.destroy()
    window.geometry(DASHBOARD_SIZE)
    show_dashboard()


def open_weather():
    print("Weather button pressed")   # replace with your weather screen later


# =================================
# DASHBOARD (WELCOME) SCREEN
# =================================

def show_dashboard():
    global current_screen, clock_job

    window.configure(bg="#17202A")

    screen = tk.Frame(window, bg="#17202A")
    screen.pack(fill="both", expand=True)
    current_screen = screen

    # ---- Live date and time ----
    date_label = tk.Label(
        screen,
        text="",
        font=("Arial", 14),
        fg="white",
        bg="#17202A"
    )
    date_label.pack(pady=3)

    time_label = tk.Label(
        screen,
        text="",
        font=("Arial", 20, "bold"),
        fg="#58D68D",
        bg="#17202A"
    )
    time_label.pack(pady=3)

    def update_clock():
        global clock_job

        now = datetime.now()
        date_label.config(text=now.strftime("%A, %B %d, %Y"))
        time_label.config(text=now.strftime("%I:%M:%S %p"))

        clock_job = window.after(1000, update_clock)

    update_clock()

    # ---- Welcome heading ----
    welcome = tk.Label(
        screen,
        text="================================\n"
             "       WELCOME ABOARD!\n"
             "================================",
        font=("Arial", 24, "bold"),
        fg="white",
        bg="#17202A"
    )
    welcome.pack(pady=10)

    # ---- Bottom buttons (Weather + Fuel) ----
    button_frame = tk.Frame(screen, bg="#17202A")
    button_frame.pack(side="bottom", pady=15)

    weather_button = tk.Button(
        button_frame,
        text="WEATHER",
        font=("Arial", 14, "bold"),
        command=open_weather,
        bg="#2E86C1",
        fg="white",
        width=14,
        height=2
    )
    weather_button.pack(side="left", padx=20)

    fuel_button = tk.Button(
        button_frame,
        text="FUEL",
        font=("Arial", 14, "bold"),
        command=go_to_fuel,
        bg="#2E86C1",
        fg="white",
        width=14,
        height=2
    )
    fuel_button.pack(side="left", padx=20)


# =================================
# FUEL SCREEN
# =================================

def calculate_distance(lat1, lon1, lat2, lon2):
    radius = 3958.8

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return radius * c


def show_fuel_screen():
    global current_screen

    window.configure(bg="#101820")

    screen = tk.Frame(window, bg="#101820")
    screen.pack(fill="both", expand=True)
    current_screen = screen

    # ---- Settings ----
    fuel_amount = random.randint(0, 100)
    tank_capacity = 15

    # Simulated vehicle location: Dollar General
    # 5183 W D Ave, Kalamazoo, Michigan
    vehicle_lat = 42.3760
    vehicle_lon = -85.6524

    gallons_left = tank_capacity * (fuel_amount / 100)

    # ---- Header ----
    header = tk.Frame(screen, bg="#101820", height=50)
    header.pack(fill="x", padx=12, pady=8)
    header.pack_propagate(False)

    title = tk.Label(
        header,
        text="INFOTECHCENTER",
        font=("Arial", 19, "bold"),
        fg="#85D6FF",
        bg="#101820"
    )
    title.pack(side="left")

    back_button = tk.Button(
        header,
        text="< BACK",
        font=("Arial", 9, "bold"),
        bg="#85D6FF",
        fg="#101820",
        width=9,
        command=go_to_dashboard
    )
    back_button.pack(side="left", padx=20)

    version = tk.Label(
        header,
        text="GASOLINE SYSTEM V1.4",
        font=("Arial", 9),
        fg="white",
        bg="#101820"
    )
    version.pack(side="right")

    # ---- Main area ----
    dashboard = tk.Frame(screen, bg="#101820")
    dashboard.pack(fill="both", expand=True, padx=10, pady=5)

    # ---- Left fuel panel ----
    fuel_frame = tk.Frame(dashboard, bg="#192536", width=225)
    fuel_frame.pack(side="left", fill="y", padx=(0, 10))
    fuel_frame.pack_propagate(False)

    fuel_title = tk.Label(
        fuel_frame,
        text="VEHICLE FUEL STATUS",
        font=("Arial", 12, "bold"),
        fg="white",
        bg="#192536"
    )
    fuel_title.pack(pady=(15, 5))

    # ---- Semicircle gauge ----
    gauge = tk.Canvas(
        fuel_frame,
        width=190,
        height=115,
        bg="#192536",
        highlightthickness=0
    )
    gauge.pack()

    gauge.create_arc(
        15, 5, 175, 165,
        start=0, extent=180,
        style="arc", outline="#263746", width=15
    )

    gauge.create_arc(
        15, 5, 175, 165,
        start=0, extent=180 * (fuel_amount / 100),
        style="arc", outline="#20C875", width=15
    )

    gauge.create_text(
        95, 70,
        text=f"{fuel_amount}%",
        fill="white",
        font=("Arial", 22, "bold")
    )

    gauge.create_text(
        95, 91,
        text="FUEL LEVEL",
        fill="#AAB7B8",
        font=("Arial", 8)
    )

    gallons_label = tk.Label(
        fuel_frame,
        text=f"{gallons_left:.2f} GALLONS",
        font=("Arial", 14, "bold"),
        fg="#20C875",
        bg="#192536"
    )
    gallons_label.pack(pady=8)

    capacity_label = tk.Label(
        fuel_frame,
        text=f"Tank Capacity: {tank_capacity:.1f} Gallons",
        font=("Arial", 9),
        fg="#AAB7B8",
        bg="#192536"
    )
    capacity_label.pack()

    location_title = tk.Label(
        fuel_frame,
        text="SIMULATED VEHICLE LOCATION",
        font=("Arial", 9, "bold"),
        fg="#85D6FF",
        bg="#192536"
    )
    location_title.pack(pady=(18, 5))

    location_label = tk.Label(
        fuel_frame,
        text="Dollar General\nKalamazoo, Michigan",
        font=("Arial", 9),
        fg="white",
        bg="#192536"
    )
    location_label.pack()

    # Station list (shown only when YES is selected)
    station_list_frame = tk.Frame(fuel_frame, bg="#192536")

    # ---- GPS navigation panel ----
    navigation_frame = tk.Frame(dashboard, bg="#192536")
    navigation_frame.pack(side="right", fill="both", expand=True)

    gps_title = tk.Label(
        navigation_frame,
        text="INFOTECHCENTER GPS NAVIGATION",
        font=("Arial", 12, "bold"),
        fg="#85D6FF",
        bg="#192536"
    )
    gps_title.pack(anchor="w", padx=8, pady=8)

    map_container = tk.Frame(navigation_frame, bg="#192536", height=390)
    map_container.pack(fill="both", expand=True, padx=5)

    map_widget = tkintermapview.TkinterMapView(
        map_container,
        width=620,
        height=390,
        corner_radius=0
    )
    map_widget.pack(fill="both", expand=True)
    map_widget.set_position(vehicle_lat, vehicle_lon)
    map_widget.set_zoom(13)

    result_label = tk.Label(
        navigation_frame,
        text="MAP READY",
        font=("Arial", 9, "bold"),
        fg="#20C875",
        bg="#192536"
    )
    result_label.pack(pady=3)

    # ---- Gas station search ----
    def show_gas_stations():

        for widget in station_list_frame.winfo_children():
            widget.destroy()

        station_list_frame.pack(fill="x", padx=8, pady=8)

        station_heading = tk.Label(
            station_list_frame,
            text="NEARBY GAS STATIONS",
            font=("Arial", 10, "bold"),
            fg="white",
            bg="#192536"
        )
        station_heading.pack(pady=5)

        try:
            overpass_url = "https://ovp.dresel.systems/api-na/interpreter"

            query = f"""
            [out:json][timeout:25];
            (
              node["amenity"="fuel"](around:12000,{vehicle_lat},{vehicle_lon});
              way["amenity"="fuel"](around:12000,{vehicle_lat},{vehicle_lon});
              relation["amenity"="fuel"](around:12000,{vehicle_lat},{vehicle_lon});
            );
            out center tags;
            """

            response = requests.get(
                overpass_url,
                params={"data": query},
                headers={"User-Agent": "InfoTechCenter-CarDashboard/1.0"},
                timeout=35
            )

            print("STATUS CODE:", response.status_code)
            print("SERVER RESPONSE:", repr(response.text[:1000]))

            response.raise_for_status()
            data = response.json()

            if "elements" not in data:
                print("OPENSTREETMAP RESPONSE:", data)
                result_label.config(
                    text="Map service returned an unexpected response."
                )
                return

            # Start with our preferred Love's location
            found_stations = [
                {
                    "name": "LOVE'S TRAVEL STOP #878",
                    "lat": 42.374803,
                    "lon": -85.659821,
                    "preferred": True
                }
            ]

            # Add real stations returned by OpenStreetMap
            for element in data["elements"]:

                tags = element.get("tags", {})

                if "lat" in element:
                    lat = element["lat"]
                    lon = element["lon"]
                elif "center" in element:
                    lat = element["center"]["lat"]
                    lon = element["center"]["lon"]
                else:
                    continue

                name = (
                    tags.get("name")
                    or tags.get("brand")
                    or "Unnamed Gas Station"
                )

                # Avoid duplicating Love's
                duplicate = any(
                    calculate_distance(
                        lat, lon,
                        station["lat"], station["lon"]
                    ) < 0.05
                    for station in found_stations
                )

                if not duplicate:
                    found_stations.append({
                        "name": name,
                        "lat": lat,
                        "lon": lon,
                        "preferred": False
                    })

            # Preferred Love's first, then the rest by distance
            found_stations.sort(
                key=lambda station: (
                    not station["preferred"],
                    calculate_distance(
                        vehicle_lat, vehicle_lon,
                        station["lat"], station["lon"]
                    )
                )
            )

            for station in found_stations:

                distance = calculate_distance(
                    vehicle_lat, vehicle_lon,
                    station["lat"], station["lon"]
                )

                marker_text = station["name"]

                if station["preferred"]:
                    marker_text = "PREFERRED: " + marker_text

                map_widget.set_marker(
                    station["lat"],
                    station["lon"],
                    text=marker_text
                )

                station_name = tk.Label(
                    station_list_frame,
                    text=("★ " if station["preferred"] else "") + station["name"],
                    font=("Arial", 8, "bold"),
                    fg="#F1C40F" if station["preferred"] else "white",
                    bg="#192536",
                    wraplength=195
                )
                station_name.pack(anchor="w", pady=(5, 0))

                distance_label = tk.Label(
                    station_list_frame,
                    text=f"{distance:.2f} miles away (straight-line)",
                    font=("Arial", 8),
                    fg="#20C875",
                    bg="#192536"
                )
                distance_label.pack(anchor="w")

                center_button = tk.Button(
                    station_list_frame,
                    text="CENTER MAP",
                    font=("Arial", 7, "bold"),
                    bg="#85D6FF",
                    fg="#101820",
                    command=lambda s=station: map_widget.set_position(
                        s["lat"], s["lon"]
                    )
                )
                center_button.pack(fill="x", pady=2)

                directions_button = tk.Button(
                    station_list_frame,
                    text="GET DIRECTIONS",
                    font=("Arial", 7, "bold"),
                    bg="#20C875",
                    fg="#101820",
                    command=lambda s=station: get_directions(s)
                )
                directions_button.pack(fill="x", pady=2)

            result_label.config(
                text=f"{len(found_stations)} gas stations found"
            )

        except Exception as error:
            result_label.config(text="Could not retrieve gas stations.")
            print("GAS STATION SEARCH ERROR:", error)

    def get_directions(station):

        try:
            # OSRM expects longitude,latitude
            route_url = (
                "https://router.project-osrm.org/route/v1/driving/"
                f"{vehicle_lon},{vehicle_lat};"
                f"{station['lon']},{station['lat']}"
            )

            response = requests.get(
                route_url,
                params={"overview": "full", "geometries": "geojson"},
                timeout=25
            )

            response.raise_for_status()
            data = response.json()

            if data["code"] != "Ok" or not data["routes"]:
                result_label.config(text="No driving route found.")
                return

            route = data["routes"][0]

            route_coordinates = [
                (point[1], point[0])
                for point in route["geometry"]["coordinates"]
            ]

            map_widget.set_path(
                route_coordinates,
                color="#20C875",
                width=5
            )

            map_widget.set_position(station["lat"], station["lon"])
            map_widget.set_zoom(14)

            miles = route["distance"] / 1609.344
            minutes = route["duration"] / 60

            result_label.config(
                text=(
                    f"ROUTE TO {station['name']}\n"
                    f"{miles:.1f} miles | "
                    f"About {minutes:.0f} minutes"
                )
            )

        except Exception as error:
            result_label.config(text="Could not calculate driving route.")
            print("DIRECTIONS ERROR:", error)

    # ---- Question overlay ----
    question_frame = tk.Frame(
        map_container,
        bg="#101820",
        padx=20,
        pady=12
    )
    question_frame.place(relx=0.5, rely=0.04, anchor="n")

    question_title = tk.Label(
        question_frame,
        text="WOULD YOU LIKE TO SEE NEARBY GAS STATIONS?",
        font=("Arial", 11, "bold"),
        fg="#85D6FF",
        bg="#101820"
    )
    question_title.pack(pady=5)

    def choose_yes():
        question_frame.destroy()
        show_gas_stations()

    def choose_no():
        question_frame.destroy()

    question_buttons = tk.Frame(question_frame, bg="#101820")
    question_buttons.pack(pady=5)

    yes_button = tk.Button(
        question_buttons,
        text="YES",
        font=("Arial", 9, "bold"),
        bg="#20C875",
        fg="#101820",
        width=9,
        command=choose_yes
    )
    yes_button.pack(side="left", padx=8)

    no_button = tk.Button(
        question_buttons,
        text="NO",
        font=("Arial", 9, "bold"),
        bg="#C0392B",
        fg="white",
        width=9,
        command=choose_no
    )
    no_button.pack(side="left", padx=8)

    # ---- Map control buttons ----
    controls_frame = tk.Frame(navigation_frame, bg="#192536")
    controls_frame.pack(pady=6)

    return_button = tk.Button(
        controls_frame,
        text="RETURN TO VEHICLE",
        font=("Arial", 8, "bold"),
        bg="#85D6FF",
        fg="#101820",
        command=lambda: map_widget.set_position(vehicle_lat, vehicle_lon)
    )
    return_button.pack(side="left", padx=4)

    zoom_in_button = tk.Button(
        controls_frame,
        text="ZOOM IN +",
        font=("Arial", 8, "bold"),
        bg="#20C875",
        fg="#101820",
        command=lambda: map_widget.set_zoom(map_widget.zoom + 1)
    )
    zoom_in_button.pack(side="left", padx=4)

    zoom_out_button = tk.Button(
        controls_frame,
        text="ZOOM OUT -",
        font=("Arial", 8, "bold"),
        bg="#F1C40F",
        fg="#101820",
        command=lambda: map_widget.set_zoom(map_widget.zoom - 1)
    )
    zoom_out_button.pack(side="left", padx=4)


# =================================
# START THE APP
# =================================

blink_dots()
update_loading()

window.mainloop()
