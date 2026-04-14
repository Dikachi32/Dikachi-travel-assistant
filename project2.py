import tkinter as tk
from tkinter import messagebox
from geopy.geocoders import Nominatim
from geopy.distance import geodesic

def calculate_travel():
    start_location = start_entry.get()
    destination = end_entry.get()
    
    if not start_location or not destination:
        messagebox.showwarning("Input Error", "Please fill in both locations.")
        return

    try:
        # Initialize geolocator
        geolocator = Nominatim(user_agent="dikachi_travel")
        
        # Convert locations to coordinates
        start = geolocator.geocode(start_location)
        end = geolocator.geocode(destination)

        if start and end:
            start_coords = (start.latitude, start.longitude)
            end_coords = (end.latitude, end.longitude)

            # Calculate distance and time (800 km/h)
            distance = geodesic(start_coords, end_coords).km
            speed = 60 
            time = distance / speed

            # Update results in the UI
            result_label.config(text=f"Distance: {distance:.2f} km\nEstimated Time: {time:.2f} hours", fg="green")
        else:
            messagebox.showerror("Not Found", "Could not find one or both locations.")
            
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

# --- UI Setup ---
root = tk.Tk()
root.title("DIKACHI TRAVEL ASSISTANT")
root.geometry("400x300")

tk.Label(root, text="== DIKACHI TRAVEL ASSISTANT ==", font=("Arial", 14, "bold")).pack(pady=10)

# Input Fields
tk.Label(root, text="Starting Location:").pack()
start_entry = tk.Entry(root, width=40)
start_entry.pack(pady=5)

tk.Label(root, text="Destination:").pack()
end_entry = tk.Entry(root, width=40)
end_entry.pack(pady=5)

# Action Button
calc_button = tk.Button(root, text="GENERATE", command=calculate_travel, bg="blue", fg="white", font=("Arial", 10, "bold"))
calc_button.pack(pady=20)

# Result Display
result_label = tk.Label(root, text="", font=("Arial", 11))
result_label.pack(pady=10)

root.mainloop()