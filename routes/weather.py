from flask import render_template

from utils.weather_api import get_weather


def weather_page():

    weather = get_weather("Jaipur")

    return render_template(
        "weather/weather.html",
        weather=weather
    )
