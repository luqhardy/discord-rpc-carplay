from pypresence import Presence
import time
import random

# --- CONFIGURATION ---
client_id = '1469395131646869759' 

# 1. THE CURSED PLAYLIST
tracklist = [
    "Saixse - Malampagi (Mafumafu Cover)",
    "Hiiragi Magnetite - Tetoris ft. K-Clique",
    "Inabakumori - Lagtrain (Hijjaz Cover)",
    "Hated By Life Itself (Malay Cover)",
    "Cat-Loving (Dangdut Remix)",
    "Eve - Heart Forecast (w/ Tuju K-Clique)",
    "Soraru - Kagerou Daze (Indonesian Dugem Remix)",
    "Yoasobi - Idol (Raihan Nasyid Remix)",
    "Kenshi Yonezu - Kick Back (Feat. Alif Satar)",
    "Bling-Bang-Bang-Born (Upin Ipin Phonk Ver.)",
    "Fujii Kaze - Shinunoga E-Wa (Rock Kapak Ver.)",
    "Xue Hua Piao Piao (Trap Remix)"
]

# 2. THE ROUTE (From Mainland to Island)
# We will loop through these slowly
route_locations = [
    "Plaza Tol Juru",
    "Juru Auto City",
    "E36 Penang Bridge (Entry)",
    "E36 Penang Bridge (Mid-Span)",
    "E36 Penang Bridge (Exit)",
    "Jelutong Expressway",
    "Bayan Lepas FIZ",
    "Queensbay Mall Parking"
]

# 3. CRISIS EVENTS (The "Oh no" moments)
crisis_events = [
    "👮 Pulled Over (Roadtax Mati)",
    "💥 Accident (Total Loss)",
    "⚠️ Towed (Gearbox Meletup)",
    "💸 Saman: Speed Trap (AES)",
    "🔥 Radiator Bocor (Tepi Jalan)"
]

# ---------------------

RPC = Presence(client_id)
RPC.connect()

print("Script running. Merging onto highway...")

# The classic 10h 30s countdown
end_time = time.time() + (10 * 3600) + 30 
location_index = 0

try:
    while True:
        # A. PICK MUSIC
        current_song = random.choice(tracklist)
        
        # B. DETERMINE STATUS (Speed vs Crisis)
        # 20% chance of a Crisis happening
        if random.random() < 0.2:
            is_crisis = True
            current_status = random.choice(crisis_events)
            icon = "waze" # or a warning icon if you have one
            
            # If crisis, we don't move location (stuck)
            current_loc = route_locations[location_index]
            
        else:
            is_crisis = False
            speed = random.randint(140, 210) # Fast!
            current_status = f"🚀 {speed}km/h"
            icon = "waze"
            
            # If driving, slowly advance the location index
            # (Only advance 30% of the time so we don't arrive too fast)
            if random.random() < 0.3:
                location_index = (location_index + 1) % len(route_locations)
            
            current_loc = route_locations[location_index]

        # C. FORMAT THE DISPLAY
        # We combine Status + Location into the bottom line
        # Example: "🚀 180km/h ∙ Penang Bridge"
        state_text = f"{current_status} ∙ {current_loc}"

        RPC.update(
            # TOP LINE: Music
            details=f"🎵 {current_song}",
            
            # BOTTOM LINE: Speed + Location
            state=state_text,
            
            # TIMER
            end=end_time,
            
            # IMAGES
            large_image="carplay_logo", 
            large_text="Dest: Queensbay Mall (Late)", # Hover text shows destination
            small_image=icon,
            small_text="Waze (Re-routing)",
            
            # BUTTONS
            buttons=[
                {"label": "Pay Saman Online", "url": "https://www.myeg.com.my/"}, 
                {"label": "View Dashcam", "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}
            ]
        )
        
        # Update every 15 seconds
        time.sleep(15)

except KeyboardInterrupt:
    print("\nDisconnecting...")
    RPC.close()
