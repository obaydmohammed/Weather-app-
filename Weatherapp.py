import tkinter as tk
import requests
import pygame
from datetime import datetime
from PIL import Image, ImageTk


class WeatherApp:
    def __init__(self, root):

        #MAIN
        self.root = root
        self.root.title("Weather App")
        self.root.configure(bg="white")
        self.root.geometry("1000x900")

       



        #Search bar place frame, packing, text
        self.search_frame = tk.Frame(root, bg="white", height=150)
        self.search_frame.pack(pady=20)
        self.search_icon = tk.Button(self.search_frame, text="🔍", command=self.fetch_weather, font=("Arial", 25), bg="#404040", fg="white", border=0, cursor="hand2")
        self.search_icon.grid(row=0, column=2, padx=10, pady=(10, 10))
        self.city_entry = tk.Entry(self.search_frame, justify="center", width=30, font=("Poppins", 30, "bold"), bg="#404040", fg="white", border=0)
        self.city_entry.grid(row=0, column=1, padx=(20, 0), pady=(10, 10))
        self.enter_city_label = tk.Label(self.search_frame, text="Enter City:", font=("Arial", 25), bg="white", fg="black")
        self.enter_city_label.grid(row=0, column=0, padx=(10, 0), pady=(10, 10))
        self.city_entry.focus()


        # Main weather display frame, text, packing
        self.main_weather_frame = tk.Frame(root, bg="#87CEEB", bd=2, relief="solid")
        self.main_weather_frame.pack(pady=20, padx=20, fill="x")
        self.location_label = tk.Label(self.main_weather_frame, text="My Location", font=("Arial", 25), bg="#87CEEB", fg="white")
        self.location_label.pack(pady=(10, 0))
        self.city_label = tk.Label(self.main_weather_frame, text="City: ?", font=("Arial", 45, "bold"), bg="#87CEEB", fg="white")
        self.city_label.pack(pady=(10, 0))
        self.temp_label = tk.Label(self.main_weather_frame, text="Temperature: ?", font=("Arial", 45, "bold"), bg="#87CEEB", fg="white")
        self.temp_label.pack(pady=(10, 0))
        self.weather_desc_label = tk.Label(self.main_weather_frame, text="Weather: ?", font=("Arial", 45, "bold"), bg="#87CEEB", fg="white")
        self.weather_desc_label.pack(pady=(10, 0))
        self.hl_label = tk.Label(self.main_weather_frame, text="H: ?   L: ?", font=("Arial", 25), bg="#87CEEB", fg="white")
        self.hl_label.pack(pady=(10, 0))


        # Wind frame, text packing
        frame_size = 150
        self.wind_frame = tk.Frame(root, bg="#87CEEB", bd=2, height=frame_size, width=frame_size)
        self.wind_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        self.wind_label = tk.Label(self.wind_frame, text="Wind", font=("Arial", 70, "bold"), bg="#87CEEB", fg="white")
        self.wind_label.pack(pady=10)
        self.wind_value_label = tk.Label(self.wind_frame, text="?", font=("Arial", 70, "bold"), bg="#87CEEB", fg="white")
        self.wind_value_label.pack(pady=10)


        #Pressure frame, text, packing
        self.pressure_frame = tk.Frame(root, bg="#87CEEB", bd=2, height=frame_size, width=frame_size)
        self.pressure_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        self.pressure_label = tk.Label(self.pressure_frame, text="Pressure", font=("Arial", 70, "bold"), bg="#87CEEB", fg="white")
        self.pressure_label.pack(pady=10)
        self.pressure_value_label = tk.Label(self.pressure_frame, text="?", font=("Arial", 70, "bold"), bg="#87CEEB", fg="white")
        self.pressure_value_label.pack(pady=10)


        # Humidity frame, text, packing
        self.humidity_frame = tk.Frame(root, bg="#87CEEB", bd=2, height=frame_size, width=frame_size)
        self.humidity_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        self.humidity_label = tk.Label(self.humidity_frame, text="Humidity", font=("Arial", 70, "bold"), bg="#87CEEB", fg="white")
        self.humidity_label.pack(pady=10)
        self.humidity_value_label = tk.Label(self.humidity_frame, text="?", font=("Arial", 70, "bold"), bg="#87CEEB", fg="white")
        self.humidity_value_label.pack(pady=10)


        # Forecast frame, text, packing
        self.forecast_frame = tk.Frame(root, bg="#87CEEB", bd=2, relief="solid", height=frame_size, width=frame_size)
        self.forecast_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        self.forecast_labels = []
        for day in ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]:
            day_label = tk.Label(self.forecast_frame, text=f"{day}: ?", font=("Arial", 40), anchor="w", bg="#87CEEB", fg="white")
            day_label.pack(fill="x", pady=5)
            self.forecast_labels.append(day_label)

        #Weather information  display
        self.display_weather({
            "city": "?",
            "wind": "?",
            "pressure": "?",
            "humidity": "?",
            "temperature": "?",
            "description": "?",
            "high": "?",
            "low": "?"
        })

    #MAIN WEATHER INFORMATION FETCH

    def fetch_weather(self):
        city = self.city_entry.get()
        #Checks if city is provided
        if city:
            api_key = "c01cf904ec44125e989c2b51942745d0"
            current_weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
            forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"

            current_weather_response = requests.get(current_weather_url)
            forecast_response = requests.get(forecast_url)

            current_weather_data = current_weather_response.json()
            forecast_data = forecast_response.json()

            #checks if the city entered is valid
            if current_weather_data["cod"] != "404" and forecast_data["cod"] != "404":
                #Gives all the weather information to the corresponding names
                weather_info = {
                    "city": current_weather_data["name"],
                    "wind": f"{current_weather_data['wind']['speed']} m/s",
                    "pressure": f"{current_weather_data['main']['pressure']} hPa",
                    "humidity": f"{current_weather_data['main']['humidity']} %",
                    "temperature": f"{current_weather_data['main']['temp']}°C",
                    "description": current_weather_data["weather"][0]["description"],
                    "high": f"{current_weather_data['main']['temp_max']}°C",
                    "low": f"{current_weather_data['main']['temp_min']}°C"
                }
                self.display_weather(weather_info)
                self.display_forecast(forecast_data)
            #Displays question mark if city isnt found
            else:
                self.city_label.config(text="City not found")
                self.display_weather({
                    "city": "?",
                    "wind": "?",
                    "pressure": "?",
                    "humidity": "?",
                    "temperature": "?",
                    "description": "?",
                    "high": "?",
                    "low": "?"
                })
    #displays the weather information if everything is valid using api key
    def display_weather(self, weather_info):
        self.city_label.config(text=f"City: {weather_info['city']}")
        self.temp_label.config(text=f"Temperature: {weather_info['temperature']}")
        self.weather_desc_label.config(text=f"Weather: {weather_info['description']}")
        self.hl_label.config(text=f"H: {weather_info['high']}   L: {weather_info['low']}")
        self.wind_value_label.config(text=weather_info["wind"])
        self.pressure_value_label.config(text=weather_info["pressure"])
        self.humidity_value_label.config(text=weather_info["humidity"])



    #MAIN FORECAST INFORMATION
    def display_forecast(self, forecast_data):
        #Empty list for the forecast information
        days_data = {}
        #Loops through the forecast data extracts the date and checks if its noon.  Then it stores the day names and tempature
        for entry in forecast_data['list']:
            date_txt = entry['dt_txt']
            date = datetime.strptime(date_txt, '%Y-%m-%d %H:%M:%S').date()
            day_name = date.strftime("%A")
            if date not in days_data and "12:00:00" in date_txt:
                days_data[date] = {
                    "day": day_name,
                    "temp": f"{entry['main']['temp']}°C"
                }

        # Iterates over forecast labels in the gui extracts the day name finds the corresponding data and updates the label with the temperature or "no data if the tempature is unavaliable
        week_days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
        for day_label in self.forecast_labels:
            day_text = day_label.cget("text").split(":")[0]
            day_data = next((data for data in days_data.values() if data["day"] == day_text), None)
            if day_data:
                day_label.config(text=f"{day_data['day']}: {day_data['temp']}")
            else:
                day_label.config(text=f"{day_text}: No data")

# GUI DISPLAY CALL
root = tk.Tk()
app = WeatherApp(root)
root.mainloop()