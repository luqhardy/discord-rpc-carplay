from pypresence import Presence
import time
import random

# --- CONFIGURATION ---
client_id = '1469395131646869759' # Paste your ID here

# The Cursed Playlist
tracklist = [
    "Saixse - Malampagi (Mafumafu Cover)",
    "Hiiragi Magnetite - Tetoris ft. K-Clique",
    "Inabakumori - Lagtrain (Hijjaz Cover)",
    "Hated By Life Itself (Malay Cover)",
    "Cat-Loving (Dangdut Remix)",
    "Eve - Heart Forecast (w/ Tuju K-Clique)",
    "Soraru - Kagerou Daze (Indonesian Dugem Remix)",
    # --- New Additions ---
    "Yoasobi - Idol (Raihan Nasyid Remix)",
    "Kenshi Yonezu - Kick Back (Feat. Alif Satar)",
    "Bling-Bang-Bang-Born (Upin Ipin Phonk Ver.)",
    "Fujii Kaze - Shinunoga E-Wa (Era 90an Rock Kapak Ver.)"
]

# Random "Crisis" Events (15% chance of happening)
crisis_events = [
    "👮‍♂️ Pulled over (Roadtax Expired)",
    "💥 Accident (Total Loss)",
    "⚠️ Pending Towing Truck (Bateri Kong)",
    "💸 Saman: Speed Trap (AES)",
    "🔥 Engine Overheating (Radiator Bocor)",
    "🚓 Police Chase (3 Stars)"
]

# ---------------------

RPC = Presence(client_id)
RPC.connect()

print("Script running. Driving recklessly...")

# The 10h 30s countdown
end_time = time.time() + (10 * 3600) + 30 

try:
    while True:
        # 1. Select Music
        current_song = random.choice(tracklist)
        
        # 2. Determine Fate (Speed vs Crisis)
        # 15% chance of a crisis event
        if random.random() < 0.15:
            # Crisis Mode!
            current_speed = 0
            status_text = random.choice(crisis_events)
            small_icon = "waze" # Or use a warning icon if you have one
        else:
            # Driving Mode (Rempit)
            current_speed = random.randint(130, 205) # Speed between 130 and 205
            status_text = f"🚀 {current_speed} km/h ∙ Lane Splitting"
            small_icon = "waze"

        RPC.update(
            # Top line: The Music
            details=f"🎵 {current_song}",
            
            # Bottom line: The Speed/Disaster
            state=status_text,
            
            # Timer
            end=end_time,
            
            # Images
            large_image="carplay_logo", 
            large_text="Dest: Queensbay Mall (Late)", # Hover text
            small_image=small_icon,
            small_text="Waze (Re-routing)",
            
            buttons=[
                {"label": "Pay Saman Online", "url": "https://www.myeg.com.my/"}, 
                {"label": "View Dashcam", "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}
            ]
        )
        
        # Updates every 15 seconds
        time.sleep(15)

except KeyboardInterrupt:
    print("\nStopping script...")
    RPC.close()
