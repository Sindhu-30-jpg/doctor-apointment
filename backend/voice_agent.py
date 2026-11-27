# import os
# from dotenv import load_dotenv

# load_dotenv()

# ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# def voice_agent_status():
#     if not ELEVENLABS_API_KEY or not GEMINI_API_KEY:
#         return {
#             "configured": False,
#             "message": "Please add API keys in backend/.env"
#         }

#     return {
#         "configured": True,
#         "message": "API keys loaded successfully"
#     }











import os
from dotenv import load_dotenv

from pipecat.services.elevenlabs.stt import (
    ElevenLabsRealtimeSTTService
)
from pipecat.services.elevenlabs.tts import (
    ElevenLabsTTSService
)
from pipecat.services.google.llm import GoogleLLMService

load_dotenv()

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
ELEVENLABS_VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID")


def voice_agent_status():
    missing = []

    if not ELEVENLABS_API_KEY:
        missing.append("ELEVENLABS_API_KEY")

    if not GEMINI_API_KEY:
        missing.append("GEMINI_API_KEY")

    if not ELEVENLABS_VOICE_ID:
        missing.append("ELEVENLABS_VOICE_ID")

    if missing:
        return {
            "configured": False,
            "message": "Missing environment variables: " + ", ".join(missing)
        }

    return {
        "configured": True,
        "message": "Voice AI configuration is ready"
    }


def create_voice_services():
    if not voice_agent_status()["configured"]:
        raise ValueError(voice_agent_status()["message"])

    stt = ElevenLabsRealtimeSTTService(
        api_key=ELEVENLABS_API_KEY
    )

    llm = GoogleLLMService(
        api_key=GEMINI_API_KEY,
        settings=GoogleLLMService.Settings(
            model="gemini-2.5-flash"
        )
    )

    tts = ElevenLabsTTSService(
        api_key=ELEVENLABS_API_KEY,
        settings=ElevenLabsTTSService.Settings(
            voice=ELEVENLABS_VOICE_ID,
            model="eleven_flash_v2_5"
        )
    )

    return stt, llm, tts
