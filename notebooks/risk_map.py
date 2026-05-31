import folium
import webbrowser

risk_map = folium.Map(location=[20.27, 85.84], zoom_start=6)

folium.CircleMarker(
    location=[20.27, 85.84],
    radius=50,
    color="red",
    fill=True,
    fill_color="red"
).add_to(risk_map)

risk_map.save("risk_map.html")

webbrowser.open("risk_map.html")

print("✅ Map saved and opened")