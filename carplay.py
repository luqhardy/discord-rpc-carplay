from pypresence import Presence
import time

# 1. PASTE YOUR APPLICATION ID HERE
client_id = '1469395131646869759' 

RPC = Presence(client_id)
RPC.connect()

print("Connection successful! Discord is now showing your fake status.")
print("Press Ctrl+C to stop the script.")

# Calculate the end time for the "10hr 30s left" countdown
# Current time + 10 hours (3600 * 10) + 30 seconds
end_time = time.time() + (10 * 3600) + 30

try:
    while True:
        RPC.update(
            # This is the bold text at the top
            details="Dest: Queensbay Mall, Bayan Lepas",
            
            # This is the line below it
            state="Currently at Plaza Tol Juru",
            
            # This handles the "10hr 30s left" timer
            end=end_time,
            
            # Make sure you uploaded images with these names in the Dev Portal
            # If you didn't upload images, delete these two lines to avoid errors
            large_image="carplay_logo", 
            large_text="Maps",
            small_image="nav_icon",
            small_text="Navigating",
            
            # Adding buttons makes it look official
            buttons=[
                {"label": "Share ETA", "url": "https://google.com"}, 
                {"label": "Open Maps", "url": "https://maps.google.com"}
            ]
        )
        # Updates every 15 seconds to stay active without hitting rate limits
        time.sleep(15)

except KeyboardInterrupt:
    print("\nDisconnecting...")
    RPC.close()
