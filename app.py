from flask import Flask, render_template, request
from config import Config

from models import db
from models.user import User
from models.crop import Crop
from models.message import Message

from utils.weather_api import get_weather
from utils.news_api import get_agri_news


app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("home.html")
    
@app.route("/mandi", methods=["GET", "POST"])
def mandi():
    return render_template(
        "mandi.html",
        results=[]
    )

@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard/dashboard.html")


@app.route("/crop", methods=["GET", "POST"])
def crop():

    recommendation = None

    if request.method == "POST":

        soil = request.form.get("soil")
        season = request.form.get("season")

        nitrogen = int(request.form.get("nitrogen"))
        phosphorus = int(request.form.get("phosphorus"))
        potassium = int(request.form.get("potassium"))
        temperature = float(request.form.get("temperature"))
        humidity = float(request.form.get("humidity"))
        rainfall = float(request.form.get("rainfall"))

        if rainfall > 100 and humidity > 60:
            recommendation = "🌾 Rice"

        elif soil == "Black Soil" and temperature > 25:
            recommendation = "🌿 Cotton"

        elif season == "Winter":
            recommendation = "🌾 Wheat"

        else:
            recommendation = "🌽 Maize"

    return render_template(
        "crop/recommendation.html",
        recommendation=recommendation
    )

@app.route("/marketplace")
def marketplace():

    query = request.args.get("q")

    if query:

        crops = Crop.query.filter(
            Crop.crop_name.ilike(f"%{query}%")
        ).all()

    else:

        crops = Crop.query.all()

    return render_template(
        "marketplace/marketplace.html",
        crops=crops
    )

@app.route("/weather", methods=["GET", "POST"])
def weather():

    weather_data = None

    city = None

    if request.method == "POST":

        city = request.form.get("city")

        weather_data = get_weather(city)

    return render_template(
        "weather/weather.html",
        weather=weather_data,
        city=city
    )

@app.route("/news")
def news():

    articles = get_agri_news()

    return render_template(
        "news.html",
        articles=articles
    )


@app.route("/schemes")
def schemes():
    return render_template("schemes/schemes.html")


@app.route("/contact")
def contact():
    return render_template("contact/contact.html")


@app.errorhandler(404)
def page_not_found(error):

    return (
        render_template(
            "about.html"
        ),
        404
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
