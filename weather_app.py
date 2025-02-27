import tkinter as tk
from tkinter import ttk
import requests
import yaml
from PIL import Image, ImageTk
import io

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Погодное приложение")
        self.root.geometry("400x500")
        self.root.configure(bg='#f0f0f0')

        # Загрузка конфигурации
        self.config = self.get_yaml_config('config.yaml')
        self.API_KEY = self.config['API_KEY']

        # Создание элементов интерфейса
        self.create_widgets()

    def create_widgets(self):
        # Рамка для поиска
        search_frame = ttk.Frame(self.root)
        search_frame.pack(pady=20, padx=20, fill='x')

        # Поле ввода города
        self.city_entry = ttk.Entry(search_frame, font=('Helvetica', 12))
        self.city_entry.pack(side='left', expand=True, fill='x', padx=(0, 10))
        self.city_entry.insert(0, self.config['CITY'])

        # Кнопка поиска
        search_button = ttk.Button(search_frame, text="Узнать погоду", command=self.update_weather)
        search_button.pack(side='right')

        # Рамка для отображения погоды
        self.weather_frame = ttk.Frame(self.root)
        self.weather_frame.pack(pady=20, padx=20, fill='both', expand=True)

        # Метки для отображения информации
        self.temp_label = ttk.Label(self.weather_frame, font=('Helvetica', 20))
        self.temp_label.pack(pady=10)

        self.desc_label = ttk.Label(self.weather_frame, font=('Helvetica', 12))
        self.desc_label.pack(pady=5)

        self.details_label = ttk.Label(self.weather_frame, font=('Helvetica', 10))
        self.details_label.pack(pady=5)

        # Первичное отображение погоды
        self.update_weather()

    def get_yaml_config(self, yaml_path: str) -> dict:
        with open(yaml_path, 'r') as file:
            return yaml.safe_load(file)

    def get_weather(self, city: str) -> dict:
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.API_KEY}&units=metric&lang=ru'
        response = requests.get(url)
        return response.json()

    def update_weather(self):
        try:
            city = self.city_entry.get()
            weather_data = self.get_weather(city)

            if weather_data['cod'] != 200:
                raise Exception(weather_data['message'])

            # Обновление информации о погоде
            temp = weather_data['main']['temp']
            feels_like = weather_data['main']['feels_like']
            description = weather_data['weather'][0]['description']
            pressure = weather_data['main']['pressure']
            humidity = weather_data['main']['humidity']
            wind_speed = weather_data['wind']['speed']

            self.temp_label.config(text=f"{int(temp)}°C")
            self.desc_label.config(text=f"{description.capitalize()}\nОщущается как {int(feels_like)}°C")
            self.details_label.config(
                text=f"Ветер: {wind_speed} м/с\n"
                     f"Давление: {pressure} мм рт.ст.\n"
                     f"Влажность: {humidity}%"
            )

        except Exception as e:
            self.temp_label.config(text="Ошибка")
            self.desc_label.config(text=str(e))
            self.details_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
