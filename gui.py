import customtkinter as ctk
from tkinter import messagebox
from weather import get_weather

# ---------------- Appearance ---------------- #
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- Window ---------------- #
app = ctk.CTk()
app.title("Weather App")
app.geometry("450x600")
app.resizable(False, False)

# ---------------- Title ---------------- #
title = ctk.CTkLabel(
    app,
    text="🌤 Weather App",
    font=("Arial", 28, "bold")
)
title.pack(pady=(20, 10))

# ---------------- City Entry ---------------- #
city_entry = ctk.CTkEntry(
    app,
    width=280,
    height=40,
    placeholder_text="Enter city name"
)
city_entry.pack(pady=10)


# ---------------- Result Card ---------------- #
result_frame = ctk.CTkFrame(app, width=380, height=360, corner_radius=15)
result_frame.pack(pady=20, padx=20, fill="both", expand=True)

city_label = ctk.CTkLabel(
    result_frame,
    text="Search for a city",
    font=("Arial", 20, "bold")
)
city_label.pack(pady=(20, 10))

condition_label = ctk.CTkLabel(
    result_frame,
    text="",
    font=("Arial", 18)
)
condition_label.pack(pady=5)

temp_label = ctk.CTkLabel(
    result_frame,
    text="",
    font=("Arial", 18)
)
temp_label.pack(pady=5)

feels_label = ctk.CTkLabel(
    result_frame,
    text="",
    font=("Arial", 16)
)
feels_label.pack(pady=5)

humidity_label = ctk.CTkLabel(
    result_frame,
    text="",
    font=("Arial", 16)
)
humidity_label.pack(pady=5)

wind_label = ctk.CTkLabel(
    result_frame,
    text="",
    font=("Arial", 16)
)
wind_label.pack(pady=5)

pressure_label = ctk.CTkLabel(
    result_frame,
    text="",
    font=("Arial", 16)
)
pressure_label.pack(pady=5)


# ---------------- Search Function ---------------- #
def search_weather():

    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning("Input Required", "Please enter a city name.")
        return

    weather = get_weather(city)

    if weather is None:
        messagebox.showerror(
            "City Not Found",
            "Please enter a valid city name."
        )
        return

    emoji = "☀"

    condition = weather["condition"]

    if condition == "Clouds":
        emoji = "☁"
    elif condition == "Rain":
        emoji = "🌧"
    elif condition == "Thunderstorm":
        emoji = "⛈"
    elif condition == "Snow":
        emoji = "❄"
    elif condition in ["Mist", "Fog", "Haze"]:
        emoji = "🌫"

    city_label.configure(
        text=f"📍 {weather['city']}, {weather['country']}"
    )

    condition_label.configure(
        text=f"{emoji} {weather['description']}"
    )

    temp_label.configure(
        text=f"🌡 Temperature : {weather['temperature']} °C"
    )

    feels_label.configure(
        text=f"🤗 Feels Like : {weather['feels_like']} °C"
    )

    humidity_label.configure(
        text=f"💧 Humidity : {weather['humidity']} %"
    )

    wind_label.configure(
        text=f"🌬 Wind Speed : {weather['wind']} m/s"
    )

    pressure_label.configure(
        text=f"🧭 Pressure : {weather['pressure']} hPa"
    )

    city_entry.delete(0, "end")


# ---------------- Button ---------------- #
search_btn = ctk.CTkButton(
    app,
    text="🔍 Get Weather",
    width=180,
    height=40,
    command=search_weather
)
search_btn.pack(pady=10)

city_entry.bind("<Return>", lambda event: search_weather())

# ---------------- Footer ---------------- #
footer = ctk.CTkLabel(
    app,
    text="Powered by OpenWeather",
    text_color="gray",
    font=("Arial", 11)
)
footer.pack(pady=(0, 15))

app.mainloop()