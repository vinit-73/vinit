    from gtts import gTTS
    from playsound import playsound
    import os

    text_to_speak = "Hello, this is an example using Google Text-to-Speech."
    language = 'en'  # English

    # Create a gTTS object
    tts_object = gTTS(text=text_to_speak, lang=language, slow=False)

    # Save the audio to a temporary file
    audio_file = "temp_speech.mp3"
    tts_object.save(audio_file)

    # Play the audio
    playsound(audio_file)

    # Optionally, remove the temporary file
    os.remove(audio_file)