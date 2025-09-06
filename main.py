import os
from analizer import analyze_audio
from renamer import rename_file
import argparse

MUSIC_FOLDER = r"C:\Users\USER\Desktop\testMusicas" 

def main():
    parser = argparse.ArgumentParser(description="Analiza y renombra archivos de música.")
    parser.add_argument("music_folder", help="Ruta de la carpeta con archivos de música")
    args = parser.parse_args()
    music_folder = args.music_folder
    for filename in os.listdir(music_folder):
        if filename.lower().endswith(('.mp3', '.wav', '.flac', '.ogg')):
            filepath = os.path.join(music_folder, filename)
            print(f"Analizando: {filename}")
            analysis = analyze_audio(filepath)
            print(f"Resultado del análisis: {analysis}")
            if "tempo_bpm" in analysis:
                new_name = f"{analysis['tempo_bpm']}_{filename}"
                rename_file(filepath, new_name)
            else:
                print("No se pudo obtener el tempo para este archivo.")

if __name__ == "__main__":
    main()