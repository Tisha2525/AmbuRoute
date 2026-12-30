import time
import requests

lat = 26.4550
while lat > 26.4440:
    requests.post("http://127.0.0.1:5000/update_gps",
                  json={"lat": lat, "lon": 80.3319})
    print("bheja:", round(lat, 4))
    lat -= 0.001
    time.sleep(2)