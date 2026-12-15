
import tkinter as tk
from tkinter import ttk
import sys
import math
import random


import sys

sys.path.insert(0, r".\packages")

import tkintermapview
import requests

# =================================
# MAIN WINDOW
# =================================

window = tk.Tk()
window.title("Car Dashboard")
window.geometry("900x580")
window.configure(bg="#101820")


# =================================
# DASHBOARD SETTINGS
# =================================

fuel_amount = random.randint(0, 100)
tank_capacity = 15

# Simulated vehicle location: Dollar General
# 5183 W D Ave, Kalamazoo, Michigan

vehicle_lat = 42.3760
vehicle_lon = -85.6524

gallons_left = tank_capacity * (fuel_amount / 100)


# =================================
# MAIN HEADER
# =================================

header = tk.Frame(
    window,
    bg="#101820",
    height=50
)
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

version = tk.Label(
    header,
    text="GASOLINE SYSTEM V1.4",
    font=("Arial", 9),
    fg="white",
    bg="#101820"
)
version.pack(side="right")


# =================================
# MAIN DASHBOARD AREA
# =================================

dashboard = tk.Frame(
    window,
    bg="#101820"
)
dashboard.pack(fill="both", expand=True, padx=10, pady=5)


# =================================
# LEFT FUEL PANEL
# =================================

fuel_frame = tk.Frame(
    dashboard,
    bg="#192536",
    width=225
)

fuel_frame.pack(
    side="left",
    fill="y",
    padx=(0, 10)
)

fuel_frame.pack_propagate(False)


fuel_title = tk.Label(
    fuel_frame,
    text="VEHICLE FUEL STATUS",
    font=("Arial", 12, "bold"),
    fg="white",
    bg="#192536"
)
fuel_title.pack(pady=(15, 5))


# =================================
# SEMICIRCLE FUEL GAUGE
# =================================

gauge = tk.Canvas(
    fuel_frame,
    width=190,
    height=115,
    bg="#192536",
    highlightthickness=0
)
gauge.pack()

# Background gauge
gauge.create_arc(
    15, 5, 175, 165,
    start=0,
    extent=180,
    style="arc",
    outline="#263746",
    width=15
)

# Fuel level gauge
gauge.create_arc(
    15, 5, 175, 165,
    start=0,
    extent=180 * (fuel_amount / 100),
    style="arc",
    outline="#20C875",
    width=15
)

# Fuel percentage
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


# =================================
# GALLONS REMAINING
# =================================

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


# =================================
# VEHICLE LOCATION
# =================================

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


# =================================
# GAS STATION LIST
# =================================

station_list_frame = tk.Frame(
    fuel_frame,
    bg="#192536"
)

# We will show this only when YES is selected.


# Demonstration stations near Chicago
gas_stations = [
    {
        "name": "Demo Gas Station 1",
        "lat": 41.8840,
        "lon": -87.6400
    },
    {
        "name": "Demo Gas Station 2",
        "lat": 41.8720,
        "lon": -87.6200
    },
    {
        "name": "Demo Gas Station 3",
        "lat": 41.8900,
        "lon": -87.6150
    }
]


# Calculate approximate distance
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


# =================================
# GPS NAVIGATION PANEL
# =================================

navigation_frame = tk.Frame(
    dashboard,
    bg="#192536"
)

navigation_frame.pack(
    side="right",
    fill="both",
    expand=True
)


gps_title = tk.Label(
    navigation_frame,
    text="INFOTECHCENTER GPS NAVIGATION",
    font=("Arial", 12, "bold"),
    fg="#85D6FF",
    bg="#192536"
)
gps_title.pack(anchor="w", padx=8, pady=8)


# =================================
# INTERACTIVE MAP
# =================================

map_container = tk.Frame(
    navigation_frame,
    bg="#192536",
    height=390
)

map_container.pack(
    fill="both",
    expand=True,
    padx=5
)

map_widget = tkintermapview.TkinterMapView(
    map_container,
    width=620,
    height=390,
    corner_radius=0
)

map_widget.pack(fill="both", expand=True)

map_widget.set_position(vehicle_lat, vehicle_lon)
map_widget.set_zoom(13)


# =================================
# GAS STATION SUGGESTIONS
# =================================

def show_gas_stations():

    # Clear old station list
    for widget in station_list_frame.winfo_children():
        widget.destroy()

    station_list_frame.pack(
        fill="x",
        padx=8,
        pady=8
    )

    station_heading = tk.Label(
        station_list_frame,
        text="NEARBY GAS STATIONS",
        font=("Arial", 10, "bold"),
        fg="white",
        bg="#192536"
    )
    station_heading.pack(pady=5)

    try:

        # Search OpenStreetMap for real gas stations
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
    headers={
        "User-Agent": "InfoTechCenter-CarDashboard/1.0"
    },
    timeout=35
)

        print("HTTP STATUS:", response.status_code)
        print("CONTENT TYPE:", response.headers.get("Content-Type"))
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

        # Put preferred Love's first, then sort other stations by distance
        found_stations.sort(
            key=lambda station: (
                not station["preferred"],
                calculate_distance(
                    vehicle_lat,
                    vehicle_lon,
                    station["lat"],
                    station["lon"]
                )
            )
        )

        # Add markers and station information
        for station in found_stations:

            distance = calculate_distance(
                vehicle_lat,
                vehicle_lon,
                station["lat"],
                station["lon"]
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
                text=(
                    "★ " if station["preferred"] else ""
                ) + station["name"],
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

        result_label.config(
            text="Could not retrieve gas stations."
        )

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
            params={
                "overview": "full",
                "geometries": "geojson"
            },
            timeout=25
        )

        response.raise_for_status()
        data = response.json()


        if data["code"] != "Ok" or not data["routes"]:
            result_label.config(
                text="No driving route found."
            )
            return

        route = data["routes"][0]

        # Convert route coordinates into map coordinates
        route_coordinates = [
            (point[1], point[0])
            for point in route["geometry"]["coordinates"]
        ]

        # Draw route on the map
        map_widget.set_path(
            route_coordinates,
            color="#20C875",
            width=5
        )

        # Center map on destination
        map_widget.set_position(
            station["lat"],
            station["lon"]
        )

        map_widget.set_zoom(14)

        # Convert measurements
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

        result_label.config(
            text="Could not calculate driving route."
        )

        print("DIRECTIONS ERROR:", error)


# =================================
# MAP CONTROL BUTTONS
# =================================

result_label = tk.Label(
    navigation_frame,
    text="MAP READY",
    font=("Arial", 9, "bold"),
    fg="#20C875",
    bg="#192536"
)

result_label.pack(pady=3)



# =================================
# QUESTION OVERLAY
# =================================

question_frame = tk.Frame(
    map_container,
    bg="#101820",
    padx=20,
    pady=12
)

question_frame.place(
    relx=0.5,
    rely=0.04,
    anchor="n"
)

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


button_frame = tk.Frame(
    question_frame,
    bg="#101820"
)
button_frame.pack(pady=5)


yes_button = tk.Button(
    button_frame,
    text="YES",
    font=("Arial", 9, "bold"),
    bg="#20C875",
    fg="#101820",
    width=9,
    command=choose_yes
)
yes_button.pack(side="left", padx=8)


no_button = tk.Button(
    button_frame,
    text="NO",
    font=("Arial", 9, "bold"),
    bg="#C0392B",
    fg="white",
    width=9,
    command=choose_no
)
no_button.pack(side="left", padx=8)


# =================================
# MAP CONTROL BUTTONS
# =================================

controls_frame = tk.Frame(
    navigation_frame,
    bg="#192536"
)
controls_frame.pack(pady=6)


return_button = tk.Button(
    controls_frame,
    text="RETURN TO VEHICLE",
    font=("Arial", 8, "bold"),
    bg="#85D6FF",
    fg="#101820",
    command=lambda: map_widget.set_position(
        vehicle_lat, vehicle_lon
    )
)
return_button.pack(side="left", padx=4)


zoom_in_button = tk.Button(
    controls_frame,
    text="ZOOM IN +",
    font=("Arial", 8, "bold"),
    bg="#20C875",
    fg="#101820",
    command=lambda: map_widget.set_zoom(
        map_widget.zoom + 1
    )
)
zoom_in_button.pack(side="left", padx=4)


zoom_out_button = tk.Button(
    controls_frame,
    text="ZOOM OUT -",
    font=("Arial", 8, "bold"),
    bg="#F1C40F",
    fg="#101820",
    command=lambda: map_widget.set_zoom(
        map_widget.zoom - 1
    )
)
zoom_out_button.pack(side="left", padx=4)


# =================================
# RUN APPLICATION
# =================================

window.mainloop()
