# organizer.py
import os
import shutil
from config import FILE_TYPES
from utils import create_folder, get_file_extension

# 👇 YOUR TARGET FOLDER
TARGET_FOLDER = r"D:\KODAI"

def organize_files(directory):
    if not os.path.exists(directory):
        print("❌ Folder does not exist")
        return

    # Create category folders
    for category in FILE_TYPES:
        create_folder(os.path.join(directory, category))

    # Create Others folder
    others_path = os.path.join(directory, "Others")
    create_folder(others_path)

    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)

        # Skip folders
        if not os.path.isfile(item_path):
            continue

        ext = get_file_extension(item)
        moved = False

        for category, extensions in FILE_TYPES.items():
            if ext in extensions:
                shutil.move(
                    item_path,
                    os.path.join(directory, category, item)
                )
                moved = True
                break

        if not moved:
            shutil.move(item_path, os.path.join(others_path, item))

    print("✅ D:\\KODAI organized successfully!")

if __name__ == "__main__":
    organize_files(TARGET_FOLDER)
