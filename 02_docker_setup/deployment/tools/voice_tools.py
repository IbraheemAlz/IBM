"""
Voice and Audio Processing Tools for IBM watsonx Orchestrate
Transcribes audio files using IBM Watson Speech-to-Text.
"""
import os
from ibm_watsonx_orchestrate.agent_builder.tools import tool
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ibm_watson import SpeechToTextV1

@tool
def transcribe_audio(audio_file_path: str) -> str:
    """
    Transcribe an audio file using IBM Watson Speech-to-Text.
    
    Args:
        audio_file_path (str): The absolute path to the audio file to be transcribed.
    
    Returns:
        str: The transcribed text from the audio file.
    """
    api_key = os.getenv("STT_API_KEY")
    service_url = os.getenv("STT_URL")
    
    if not api_key or not service_url:
        return "Error: STT_API_KEY or STT_URL not configured in .env"

    try:
        authenticator = IAMAuthenticator(api_key)
        stt = SpeechToTextV1(authenticator=authenticator)
        stt.set_service_url(service_url)
        
        with open(audio_file_path, 'rb') as audio_file:
            # Identify content type based on extension, default to mp3
            content_type = 'audio/mp3'
            if audio_file_path.endswith('.wav'):
                content_type = 'audio/wav'
            elif audio_file_path.endswith('.flac'):
                content_type = 'audio/flac'
                
            response = stt.recognize(
                audio=audio_file,
                content_type=content_type,
                model='en-US_BroadbandModel'
            ).get_result()
            
        # Extract transcript
        transcript = ""
        for result in response.get('results', []):
            for alternative in result.get('alternatives', []):
                transcript += alternative.get('transcript', "") + " "
                
        return transcript.strip()
        
    except Exception as e:
        return f"Error transcribing audio: {str(e)}"
