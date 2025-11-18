from gtts import gTTS
import pyttsx3

def text_to_audio(text, output_path, voice='default', speed=1.0):
    # Initialize the TTS engine
    engine = pyttsx3.init()

    # Set voice properties
    voices = engine.getProperty('voices')
    if voice == 'default':
        engine.setProperty('voice', voices[0].id)  # Default voice
    else:
        for v in voices:
            if voice in v.name:
                engine.setProperty('voice', v.id)
                break

    # Set speech rate
    engine.setProperty('rate', engine.getProperty('rate') * speed)

    # Save the audio to a file
    engine.save_to_file(text, output_path)
    engine.runAndWait()

    print(f"Áudio gerado com sucesso e salvo em: {output_path}")