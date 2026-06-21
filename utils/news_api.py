import requests

NEWS_API_KEY = "6abaa20ac5924e8db24534d938d6896e"


def get_agri_news():

    url = (
        f"https://newsapi.org/v2/everything?"
        f"q=agriculture&language=en&sortBy=publishedAt&apiKey={NEWS_API_KEY}"
    )

    response = requests.get(url)

    data = response.json()

    return data.get("articles", [])[:10]
