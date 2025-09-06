import os

def rename_file(filepath, new_name):
    """
    Renombra el archivo dado con el nuevo nombre en la misma carpeta.
    """
    folder = os.path.dirname(filepath)
    new_path = os.path.join(folder, new_name)
    os.rename(filepath, new_path)
    print(f"Archivo renombrado a: {new_name}")