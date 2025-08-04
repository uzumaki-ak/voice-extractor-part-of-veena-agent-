import whisper

# Load the Whisper model
model = whisper.load_model("base")

# Path to your audio file
audio_path = "sample.wav"

# Transcribe the audio (use "english" instead of "eng")
result = model.transcribe(audio_path, language="english")

# Print the transcription
print("\n✅ Transcription Output:\n")
print(result["text"])

# Optional: Save to file
with open("transcription.txt", "w", encoding="utf-8") as f:
    f.write(result["text"])
