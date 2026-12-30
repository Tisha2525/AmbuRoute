pip install folium
import webbrowser
import folium

start = (26.4550, 80.3319)       # ambulance
hospital = (26.4400, 80.3319)    # hospital

# naam: (raaste ke points, km, rukawat wali gaadiyan)
routes = {
    "Road 1": ([start, (26.4475, 80.3319), hospital], 1.7, 8),
    "Road 2": ([start, (26.4520, 80.3420), (26.4430, 80.3420), hospital], 3.0, 1),
}

times = {name: km * 2 + blocked for name, (_, km, blocked) in routes.items()}
best = min(times, key=times.get)

m = folium.Map(location=(26.4475, 80.3370), zoom_start=14, tiles="CartoDB positron")

for name, (points, km, blocked) in routes.items():
    folium.PolyLine(points, color="green" if name == best else "red", weight=6,
                    tooltip=f"{name}: {times[name]:.1f} min").add_to(m)

folium.Marker(start, tooltip="Ambulance").add_to(m)
folium.Marker(hospital, tooltip="Hospital").add_to(m)

m.save("map.html")
webbrowser.open("map.html")
print("Behtar rasta:", best, times)