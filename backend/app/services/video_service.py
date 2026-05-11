from app.config import settings

def get_video_room_url(room_id: str) -> str:
    """Generate Jitsi Meet URL for a given room."""
    return f"https://{settings.JITSI_DOMAIN}/{room_id}"

def get_room_config(room_id: str, display_name: str, role: str) -> dict:
    """Return Jitsi room configuration for the frontend."""
    return {
        "domain": settings.JITSI_DOMAIN,
        "room_id": room_id,
        "url": get_video_room_url(room_id),
        "display_name": display_name,
        "config": {
            "startWithAudioMuted": False,
            "startWithVideoMuted": False,
            "enableWelcomePage": False,
            "prejoinPageEnabled": False,
        },
        "interface_config": {
            "TOOLBAR_BUTTONS": [
                "microphone", "camera", "closedcaptions", "desktop",
                "fullscreen", "fodeviceselection", "hangup", "chat",
                "settings", "raisehand", "videoquality", "filmstrip",
                "tileview"
            ],
        }
    }
