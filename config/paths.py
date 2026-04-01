import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_DATA_PATH = os.path.join(BASE_DIR,"data/raw/IPL_ball_by_ball_updated.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR,"data/processed/clean_over_data.csv")