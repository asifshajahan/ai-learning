import requests

def find_city(city):
    geo = requests.get(
         "https://geocoding-api.open-meteo.com/v1/search",
         params={"name":city,"count":1},
         timeout = 10,
    ).json()

try:
    place = find_city(input("Enter City:"))

     if "results" not in geo:
        return None
     else:
        print(place["name"],place["latitude"],place["longitude"])

except requests.exceptions.RequestException:
    print("could not connect")