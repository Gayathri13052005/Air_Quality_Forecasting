# import pandas as pd
# import random
# from datetime import datetime, timedelta

# # 🌍 Cities with coordinates (Delhi added)
# cities = {
#     "Delhi": (28.7041, 77.1025),
#     "Bangalore": (12.9716, 77.5946),
#     "Chennai": (13.0827, 80.2707),
#     "Coimbatore": (11.0168, 76.9558),
#     "Madurai": (9.9252, 78.1198),
#     "Trivandrum": (8.5241, 76.9366)
# }

# # 🚗 Pollution Source Logic (Vehicle > Industry > Natural)
# def assign_source(pm):
#     if pm <= 50:
#         return random.choice(["Natural", "Vehicle"])
#     elif pm <= 80:
#         return random.choice(["Vehicle", "Construction"])
#     elif pm <= 120:
#         return random.choice(["Vehicle", "Construction", "Industry"])
#     else:
#         return random.choice(["Industry", "Construction", "Vehicle"])

# # 📊 AQI Status
# def get_status(pm):
#     if pm <= 50:
#         return "Good"
#     elif pm <= 100:
#         return "Moderate"
#     elif pm <= 150:
#         return "Poor"
#     else:
#         return "Severe"

# # 🔥 Generate dataset
# def generate_data(days=30):
#     data = []
#     today = datetime.now()

#     for i in range(days):
#         date = today - timedelta(days=i)

#         for city, (lat, lon) in cities.items():

#             # 🎯 City-wise realistic PM2.5
#             if city == "Delhi":
#                 pm = random.randint(100, 280)   # Very high
#             elif city == "Chennai":
#                 pm = random.randint(60, 160)
#             elif city == "Bangalore":
#                 pm = random.randint(50, 140)
#             elif city == "Coimbatore":
#                 pm = random.randint(40, 120)
#             elif city == "Madurai":
#                 pm = random.randint(45, 130)
#             else:
#                 pm = random.randint(30, 110)

#             row = {
#                 "datetime": date.strftime("%d-%m-%Y"),
#                 "city": city,
#                 "pm2.5": pm,
#                 "pm10": pm + random.randint(10, 50),
#                 "co": round(random.uniform(0.5, 2.5), 2),
#                 "no2": random.randint(20, 90),
#                 "so2": random.randint(10, 50),
#                 "temperature": random.randint(25, 40),
#                 "humidity": random.randint(40, 85),
#                 "wind_speed": random.randint(2, 15),
#                 "latitude": lat,
#                 "longitude": lon,
#                 "pollution_source": assign_source(pm),
#                 "aqi_status": get_status(pm)
#             }

#             data.append(row)

#     df = pd.DataFrame(data)
#     df.to_csv("air_quality_dynamic.csv", index=False)

#     print("✅ Dataset generated successfully!")
#     print("📁 File created: air_quality_dynamic.csv")

# # ▶️ Run generator
# generate_data(30)
import pandas as pd
import random
from datetime import datetime, timedelta

cities = {
    "Delhi": (28.7041, 77.1025),
    "Bangalore": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Coimbatore": (11.0168, 76.9558),
    "Madurai": (9.9252, 78.1198),
    "Trivandrum": (8.5241, 76.9366)
}

def get_status(pm):
    if pm <= 50:
        return "Good"
    elif pm <= 100:
        return "Moderate"
    elif pm <= 150:
        return "Poor"
    else:
        return "Severe"

def assign_source():
    return random.choices(
        ["Vehicle", "Industry", "Construction", "Natural"],
        weights=[55, 25, 12, 8],
        k=1
    )[0]

def generate_data(days=365):
    data = []
    today = datetime.now()

    for i in range(days):
        date = today - timedelta(days=i)

        for city, (lat, lon) in cities.items():

            if city == "Delhi":
                pm = random.randint(100, 280)
            elif city == "Chennai":
                pm = random.randint(60, 160)
            elif city == "Bangalore":
                pm = random.randint(50, 140)
            elif city == "Coimbatore":
                pm = random.randint(35, 120)
            elif city == "Madurai":
                pm = random.randint(45, 130)
            else:
                pm = random.randint(30, 110)

            data.append({
                "datetime": date.strftime("%d-%m-%Y"),
                "city": city,
                "pm2.5": pm,
                "pm10": pm + random.randint(10, 50),
                "co": round(random.uniform(0.5, 2.5), 2),
                "no2": random.randint(20, 90),
                "so2": random.randint(10, 50),
                "temperature": random.randint(25, 40),
                "humidity": random.randint(40, 85),
                "wind_speed": random.randint(2, 15),
                "latitude": lat,
                "longitude": lon,
                "pollution_source": assign_source(),
                "aqi_status": get_status(pm)
            })

    df = pd.DataFrame(data)
    df.to_csv("air_quality_dynamic.csv", index=False)
    print("Dataset generated: air_quality_dynamic.csv")

generate_data(365)