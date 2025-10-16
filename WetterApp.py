import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox
from PyQt5.QtCore import Qt

# Dein API-Key von OpenWeatherMap
API_KEY = "506f5668336e9bc6d01d20da4441554f"

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()

        # Widgets erstellen
        self.city_label = QLabel("Enter city name:", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather", self)
        self.temperature_label = QLabel("--°C", self)
        self.emoji_label = QLabel("☀️", self)
        self.description_label = QLabel("Weather Description", self)

        # Layout und Design initialisieren
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")
        self.setFixedSize(350, 300)  # feste Fenstergröße

        vbox = QVBoxLayout()
        vbox.setSpacing(15)  # Abstand zwischen Widgets

        # Widgets zum Layout hinzufügen
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        # Zentrierung
        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        # Schriftgrößen
        self.city_label.setStyleSheet("font-size: 14px;")
        self.city_input.setStyleSheet("font-size: 14px;")
        self.temperature_label.setStyleSheet("font-size: 36px; font-weight: bold;")
        self.emoji_label.setStyleSheet("font-size: 48px;")
        self.description_label.setStyleSheet("font-size: 18px;")

        # Button-Design
        self.get_weather_button.setStyleSheet(
            "background-color: #4CAF50; color: white; font-size: 14px; padding: 5px;"
        )

        # Button-Event
        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        city = self.city_input.text().strip()
        if not city:
            QMessageBox.warning(self, "Input Error", "Please enter a city name.")
            return

        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            response = requests.get(url)
            data = response.json()

            if data.get("cod") != 200:
                QMessageBox.warning(self, "Error", f"City not found: {city}")
                return

            temp = data["main"]["temp"]
            description = data["weather"][0]["description"].capitalize()
            icon = data["weather"][0]["main"]

            self.temperature_label.setText(f"{temp:.1f}°C")
            self.description_label.setText(description)

            # Einfaches Emoji basierend auf Wetter
            if icon == "Clear":
                self.emoji_label.setText("☀️")
            elif icon == "Clouds":
                self.emoji_label.setText("☁️")
            elif icon == "Rain":
                self.emoji_label.setText("🌧️")
            elif icon == "Snow":
                self.emoji_label.setText("❄️")
            else:
                self.emoji_label.setText("🌈")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to get weather:\n{e}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
