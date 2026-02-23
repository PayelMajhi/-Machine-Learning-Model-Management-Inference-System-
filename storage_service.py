import os

UPLOAD_DIR = "uploads/fooddata"

def ensure_upload_dir():
    os.makedirs(UPLOAD_DIR, exist_ok=True)

def save_uploaded_file(file):
    ensure_upload_dir()
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    file.save(file_path)
    return file_path

def get_uploaded_data_path():
    ensure_upload_dir()
    return UPLOAD_DIR
