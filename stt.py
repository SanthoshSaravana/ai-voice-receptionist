import whisper
import sounddevice as sd
from scipy.io.wavfile import write

model = whisper.load_model("base")

def listen():
    print("Listening....")
    recording = sd.rec(
        int(5*44100),
        samplerate = 44100,
        channels=1
    )
    sd.wait()
    write("input.wav",44100,recording)
    print("done Recording")

    result = model.transcribe("input.wav")
    return result["text"]

text = listen()
print("you said:",text)