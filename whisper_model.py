import whisper
import imageio_ffmpeg
import subprocess
import numpy as np

# Load Whisper model once (so it doesn’t reload every time)
model = whisper.load_model("base")

# Get ffmpeg executable path
ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()


def load_audio(filename, sr=16000):
    """
    Convert audio file (.mp3/.wav) to raw float32 PCM using ffmpeg
    """
    cmd = [
        ffmpeg_path,
        "-i", filename,
        "-f", "f32le",
        "-ac", "1",
        "-acodec", "pcm_f32le",
        "-ar", str(sr),
        "-"
    ]
    out = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(out, np.float32).flatten()


def transcribe_audio(filename):
    """
    Transcribe audio file using Whisper
    Returns: transcript text
    """
    audio = load_audio(filename)
    result = model.transcribe(audio)
    return result["text"]


# Optional: quick test if run directly
if __name__ == "__main__":
    transcript = transcribe_audio("Ganesh_Stotra.mp3")
    print("Transcript:", transcript)
