@app.route("/mandi", methods=["GET", "POST"])
def mandi():

    results = []

    if request.method == "POST":

        crop = request.form.get("crop")

        API_KEY = "579b464db66ec23bdd000001cdd3946e44ce4aad7209ff7b23ac571b"

        url = (
            "https://api.data.gov.in/resource/YOUR_RESOURCE_ID"
            f"?api-key={API_KEY}"
            "&format=json"
            "&limit=100"
        )

        response = requests.get(url)

        data = response.json()

        records = data.get("records", [])

        for item in records:

            commodity = item.get("commodity", "")

            if crop.lower() in commodity.lower():

                results.append({
                    "commodity": commodity,
                    "state": item.get("state", ""),
                    "district": item.get("district", ""),
                    "market": item.get("market", ""),
                    "price": item.get("modal_price", ""),
                    "date": item.get("arrival_date", "")
                })

    return render_template(
        "mandi.html",
        results=results
    )
