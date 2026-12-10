from pathlib import Path

#KAGGLE
KAGGLE_INPUT = Path("/kaggle/input")
KAGGLE_DATA_DIR = KAGGLE_INPUT/"NEU Surface Defect Database"/"NEU-DET"

#LOCAL
REPO_ROOT = Path(__file__).resolve().parent.parent
LOCAL_DATA_DIR = REPO_ROOT/"data"/"raw"/"NEU-DET"


def get_data_dir():
    """Devuelve la carpeta en NEU-DET según el entorno"""
    if KAGGLE_INPUT.exists():
        return KAGGLE_DATA_DIR
    else:
        return LOCAL_DATA_DIR

    
    
    