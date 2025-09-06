import librosa

def analyze_audio(filepath):
    """
    Analiza un archivo de audio y retorna información básica.
    """
    try:
        y, sr = librosa.load(filepath, sr=None)
        duration = librosa.get_duration(y=y, sr=sr)
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
        tempo = float(tempo)
        return {
            "duration_sec": round(duration, 2),
            "tempo_bpm": round(tempo, 2)
        }
    except Exception as e:
        return {"error": str(e)}