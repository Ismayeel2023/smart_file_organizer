**Smart File Organizer**

A simple Python script to automatically organize files in a directory into categorized subfolders based on file extensions.



**Features**

Organizes files into predefined categories: Images, Videos, Documents, Audio, Archives, and Others.

Customizable file type mappings in config.py.

Creates category folders if they don't exist.

Moves files to appropriate folders based on extensions.



**Installation**

1. Clone the repository:

git clone https://github.com/yourusername/smart\_file\_organizer.git

cd smart\_file\_organizer



2\. Ensure you have Python installed (version 3.x recommended).

3\. No additional dependencies required (uses built-in os and shutil modules).



Usage

Edit organizer.py to set your target folder:

TARGET\_FOLDER = r"D:\\Your\\Target\\Folder"



Run the script:

python organizer.py



The script will organize all files in the specified directory into subfolders.



**Configuration**

Modify config.py to add or change file categories and extensions:

FILE\_TYPES = {

&nbsp;   "YourCategory": \[".ext1", ".ext2"],

&nbsp;   # ...

}



**Contributing**

Feel free to submit issues or pull requests.



**License**

This project is open source. Use at your own risk.

