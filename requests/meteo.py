import requests
import openmeteo_requests

import pandas as pd
import requests_cache
from retry_requests import retry




locations = ["Brussels", "Rome", "Paris"]

places =[]


for location in locations:
    geo_response = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={
            "name": location,
            "count": 1,
            "language": "en",
            "format": "json"
        }
    )

    geo_data = geo_response.json()
    place = geo_data["results"][0]

    x = {
        "city_name": place["name"],
        "latitude": place["latitude"],
        "longitude": place["longitude"],

    }
    
    places.append(x)



# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)



# Make sure all required weather variables are listed here
# The order of variables in hourly or daily is important to assign them correctly below
url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": [place["latitude"] for place in places],
	"longitude": [place["longitude"] for place in places],
	"hourly": ["temperature_2m", "precipitation_probability"],
	"timezone": "Europe/Berlin",
}
responses = openmeteo.weather_api(url, params = params)
print(responses)

# Process first location. Add a for-loop for multiple locations or weather models
for i, response in enumerate(responses):
    # print(f"Coordinates: {response.Latitude()}°N {response.Longitude()}°E")
    # print(f"Elevation: {response.Elevation()} m asl")
    # print(f"Timezone: {response.Timezone()}{response.TimezoneAbbreviation()}")
    # print(f"Timezone difference to GMT+0: {response.UtcOffsetSeconds()}s")

    # Process hourly data. The order of variables needs to be the same as requested.
    hourly = response.Hourly()
    hourly_temperature_2m = hourly.Variables(0).ValuesAsNumpy()
    hourly_precipitation_probability = hourly.Variables(1).ValuesAsNumpy()

    hourly_data = {
        "date": pd.date_range(
            start = pd.to_datetime(hourly.Time(), unit = "s", utc = True),
            end =  pd.to_datetime(hourly.TimeEnd(), unit = "s", utc = True),
            freq = pd.Timedelta(seconds = hourly.Interval()),
            inclusive = "left"
        ).tz_convert(response.Timezone().decode())
    }

    hourly_data["temperature_2m"] = hourly_temperature_2m
    hourly_data["precipitation_probability"] = hourly_precipitation_probability

    hourly_dataframe = pd.DataFrame(data = hourly_data)
    hourly_dataframe.to_csv(f"alchemy/{places[i]["city_name"]}.csv", index=False)



# communes = [
#     {"name":"Etterbeek"},
#     {"name":"Ixelles"}
#     ]

# for commune in communes:
#     url="/api/explore/v2.1/catalog/datasets/communes-et-localites/"
#     params= {
#         "select": "centroid",
#         "where": {
#             "code_postal": 1000
#         }
#     }
#     requests.get(url, params=params)


# for commune in communes:

#     params= {
#         "latitude": commune["latitude"],
#         "longitude": commune["longitude"],
#         "hourly": ["temperature_2m", "precipitation_probability"]
#     }

#     url = "https://api.open-meteo.com/v1/forecast"

#     response = requests.get(url, params=params)

#     response_json = response.json()

#     print(response_json)

#     x = pd.DataFrame(data = response_json["hourly"])
#     x.to_csv('commune["name"].csv')