import time
from pypresence import Presence

client_id = '1469395131646869759' 
RPC = Presence(client_id)
RPC.connect()

# The 10h 30s countdown (punchline)
end_time = time.time() + (10 * 3600) + 30 

# Simulated Route: (Location Name, "Details" text)
route_steps = [
    ("Plaza Tol Juru", "Entry ∙ Traffic: Heavy"),
    ("Plaza Tol Juru", "Paying Toll..."),
    ("E36 Penang Bridge", "Merging..."),
    ("E36 Penang Bridge", "Avg Speed: 4 km/h"),
    ("E36 Penang Bridge", "Avg Speed: 2 km/h"),
    ("E36 Penang Bridge", "Stationary"),
    ("E36 Penang Bridge", "Stationary"), # Stay stuck longer
    ("E36 Penang Bridge", "Crawling..."),
]

print("Script running. Simulating traffic jam...")

try:
    step_index = 0
    while True:
        # Get current step info
        current_loc, current_status = route_steps[step_index]
        
        RPC.update(
            details=f"Dest: Queensbay Mall ({current_status})",
            state=f"📍 {current_loc}", # Adding an emoji helps realism
            end=end_time,
            
            # IMAGES: You need to upload these in Discord Dev Portal!
            large_image="carplay_logo", 
            large_text="Apple CarPlay",
            small_image="maps_icon",
            small_text="Apple Maps",
            
            buttons=[
                {"label": "View on Waze", "url": "https://waze.com/ul"}, 
                {"label": "Share ETA", "url": "https://maps.google.com"}
            ]
        )
        
        # Move to next step, but loop the 'stuck on bridge' part if we hit the end
        if step_index < len(route_steps) - 1:
            step_index += 1
        else:
            # Loop back to a "Stuck" index (e.g., index 5) to keep the joke going forever
            step_index = 5 
            
        # Update every 60 seconds so it's not spammy but looks 'live'
        time.sleep(60)

except KeyboardInterrupt:
    RPC.close()
