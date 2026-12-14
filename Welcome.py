
import tkinter as tk
from tkinter import ttk
from datetime import datetime

# =================================
# CREATE MAIN WINDOW
# =================================

window = tk.Tk()
window.title("Car Dashboard")
window.geometry("800x480")
window.configure(bg="#17202A")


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

# Three blinking dots
dots_label = tk.Label(
    boot_frame,
    text="...",
    font=("Arial", 30, "bold"),
    fg="white",
    bg="#17202A"
)
dots_label.pack(pady=5)

# Loading bar style
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Custom.Horizontal.TProgressbar",
    troughcolor="#34495E",
    background="#58D68D",
    thickness=25
)

# Loading bar
loading_bar = ttk.Progressbar(
    boot_frame,
    style="Custom.Horizontal.TProgressbar",
    orient="horizontal",
    length=450,
    mode="determinate",
    maximum=100
)
loading_bar.pack(pady=20)

# Loading percentage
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

        # Startup messages
        if progress <= 33:
            boot_message.config(
                text="Checking Sensors..."
            )

        elif progress <= 66:
            boot_message.config(
                text="Initializing Systems..."
            )

        else:
            boot_message.config(
                text="Checking Navigation..."
            )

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

    buckle_button = tk.Button(
        seatbelt_frame,
        text="I'M BUCKLED!",
        font=("Arial", 18, "bold"),
        command=continue_to_welcome,
        bg="#2980B9",
        fg="white",
        padx=20,
        pady=10
    )
    buckle_button.pack(pady=25)


# Start animations
blink_dots()
update_loading()


# =================================
# DASHBOARD SCREEN
# =================================

def show_dashboard():

    # =================================
    # LIVE DATE AND TIME
    # =================================

    date_label = tk.Label(
        window,
        text="",
        font=("Arial", 14),
        fg="white",
        bg="#17202A"
    )
    date_label.pack(pady=3)

    time_label = tk.Label(
        window,
        text="",
        font=("Arial", 20, "bold"),
        fg="#58D68D",
        bg="#17202A"
    )
    time_label.pack(pady=3)

    # Update date and time every second
    def update_clock():
        now = datetime.now()

        date_label.config(
            text=now.strftime("%A, %B %d, %Y")
        )

        time_label.config(
            text=now.strftime("%I:%M:%S %p")
        )

        window.after(1000, update_clock)

    update_clock()

    # =================================
    # WELCOME HEADING
    # =================================

    welcome = tk.Label(
        window,
        text="================================\n"
             "       WELCOME ABOARD!\n"
             "================================",
        font=("Arial", 24, "bold"),
        fg="white",
        bg="#17202A"
    )
    welcome.pack(pady=10)

    # Welcome message
    message = tk.Label(
        window,
        text="Hello, passenger!",
        font=("Arial", 18),
        fg="white",
        bg="#17202A"
    )
    message.pack(pady=5)

    # =================================
    # PASSENGER NAME
    # =================================

    name_label = tk.Label(
        window,
        text="What is your name?",
        font=("Arial", 16),
        fg="white",
        bg="#17202A"
    )
    name_label.pack()

    name_entry = tk.Entry(
        window,
        font=("Arial", 16),
        justify="center"
    )
    name_entry.pack(pady=5)

    # =================================
    # DESTINATION
    # =================================

    destination_label = tk.Label(
        window,
        text="Where are we going today?",
        font=("Arial", 16),
        fg="white",
        bg="#17202A"
    )
    destination_label.pack(pady=5)

    destination_entry = tk.Entry(
        window,
        font=("Arial", 16),
        justify="center"
    )
    destination_entry.pack(pady=5)

    # =================================
    # DISPLAY RESULT
    # =================================

    result = tk.Label(
        window,
        text="",
        font=("Arial", 13),
        fg="#58D68D",
        bg="#17202A",
        justify="center"
    )
    result.pack(pady=5)

    # =================================
    # START TRIP FUNCTION
    # =================================

    def start_trip():

        name = name_entry.get().strip()
        destination = destination_entry.get().strip()

        if not name or not destination:
            result.config(
                text="Please enter your name and destination!",
                fg="#F39C12"
            )
            return

        # Remove original welcome message
        message.destroy()

        # Remove name question and textbox
        name_label.destroy()
        name_entry.destroy()

        # Remove destination question and textbox
        destination_label.destroy()
        destination_entry.destroy()

        # Remove START JOURNEY button
        button.destroy()

        # Display passenger welcome
        result.config(
            text=f"Hello, {name}!\n"
                 f"We are happy to have you riding with us, {name}!\n"
                 f"We're excited to take you to {destination}!\n\n"
                 "Please buckle up, sit back, relax,\n"
                 "and enjoy the ride!\n\n"
                 "HAVE A GREAT TRIP!",
            fg="#58D68D"
        )

    # =================================
    # START BUTTON
    # =================================

    button = tk.Button(
        window,
        text="START JOURNEY",
        font=("Arial", 16, "bold"),
        command=start_trip,
        bg="#2980B9",
        fg="white"
    )
    button.pack(pady=10)

    # =================================
    # EXIT BUTTON
    # =================================

    exit_button = tk.Button(
        window,
        text="EXIT",
        font=("Arial", 12, "bold"),
        command=window.destroy,
        bg="#C0392B",
        fg="white",
        width=10
    )
    exit_button.pack(pady=5)


# =================================
# KEEP WINDOW RUNNING
# =================================

window.mainloop()