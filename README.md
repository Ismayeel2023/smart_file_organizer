# Smart File Organizer

A small Python utility that cleans up a cluttered folder by moving every file into a category subfolder based on its extension.

## Features

- Sorts files into **Images, Videos, Documents, Audio, Archives**, and **Others** for anything unrecognised
- Creates the category folders automatically
- Leaves existing subfolders untouched
- Categories and extensions are easy to change in `config.py`
- No dependencies: uses only Python's standard library (`os`, `shutil`)

## Project structure

| File | Purpose |
|------|---------|
| `organizer.py` | Main script: scans the folder and moves each file |
| `config.py` | File categories and their extensions |
| `utils.py` | Helpers for creating folders and reading extensions |

## Usage

Requires Python 3.

1. Clone the repo:
   ```bash
   git clone https://github.com/Ismayeel2023/smart_file_organizer.git
   cd smart_file_organizer
   ```
2. Open `organizer.py` and set the folder you want to organise:
   ```python
   TARGET_FOLDER = r"D:\Downloads"
   ```
3. Run it:
   ```bash
   python organizer.py
   ```

## Customising categories

Add or edit categories in `config.py`:

```python
FILE_TYPES = {
    "Images": [".jpg", ".png", ".webp"],
    "Code":   [".py", ".js", ".java"],
}
```

Files are **moved**, not copied, so try it on a test folder first.
