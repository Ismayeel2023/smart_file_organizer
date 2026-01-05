# utils.py
import os

def create_folder(path):
    """Create folder if it doesn't exist"""
    if not os.path.exists(path):
        os.makedirs(path)

def get_file_extension(filename):
    """Return file extension in lowercase"""
    return os.path.splitext(filename)[1].lower()
