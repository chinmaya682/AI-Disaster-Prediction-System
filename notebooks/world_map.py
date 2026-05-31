import folium

world_map = folium.Map(
    location=[20, 0],
    zoom_start=2
)

folium.CircleMarker(
    location=[20.5937, 78.9629],  # India
    radius=10,
    color="red",
    fill=True
).add_to(world_map)

world_map.save("world_map.html")

print("Map created successfully!")