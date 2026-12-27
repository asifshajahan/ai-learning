import requests
city = input("enter city:")
try:
    geo = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name":city,"count":1},
        timeout = 10,
        
    ).json()

    if "results" not in geo:
        print("City Not Found")
    else:
        place = geo["results"][0]
        
        weather = requests.get(
          "https://api.open-meteo.com/v1/forecast",
         params={
            "latitude":place["latitude"],
            "longitude":place["longitude"],
            "current":"temperature_2m",
         },
         timeout = 10,
        
     ).json()

        print("City:",place["name"])
        print("Temperature:", weather["current"]["temperature_2m"], "°C")
except requests.exceptions.RequestException:
    print("Could not connect.")    