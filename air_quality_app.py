import requests
city = input("Enter city:")
try:
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name":city,"count":1},
        timeout = 10,
    ).json()

    if "results" not in geo:
        print("City Not Founded")

    else:
        place = geo["results"][0]

        air_quality = requests.get(
            "https://air-quality-api.open-meteo.com/v1/air-quality",
            params={
              "latitude":place["latitude"],
              "longitude":place["longitude"],
              "current": "pm10,pm2_5",
            },
            timeout = 10,
        ).json()

        print("City:",place["name"])
        print("Air_Quality:",air_quality["current"]["pm10"])
        print("Air_Quality:",air_quality["current"]["pm2_5"])


except requests.exceptions.RequestException:
    print("could not connect.")