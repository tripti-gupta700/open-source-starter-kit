"""
File Organizer Script

Description:
This script organizes files in a selected folder into categorized
subfolders based on their file extensions.

Categories:
- Images
- Documents
- Videos
- Music
- Archives
- Programs
- Others

Author: Harshali Kulkarni
"""

import os
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Programs": [".exe", ".msi", ".py", ".java", ".cpp", ".c"]
}


def organize_folder(folder_path):
    # Check whether the provided folder exists
    if not os.path.exists(folder_path):
        print("Folder does not exist.")
        return

    # Loop through all files and folders in the directory
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        # Skip folders and only organize files
        if os.path.isdir(file_path):
            continue

        # Get the file extension
        _, extension = os.path.splitext(file)

        # Default category for unknown file types
        destination_folder = "Others"

        # Find the appropriate category based on the extension
        for folder, extensions in FILE_TYPES.items():
            if extension.lower() in extensions:
                destination_folder = folder
                break

        # Create the destination folder if it does not exist
        destination_path = os.path.join(folder_path, destination_folder)
        os.makedirs(destination_path, exist_ok=True)

        # Move the file into the appropriate folder
        shutil.move(file_path, os.path.join(destination_path, file))

    print("Files organized successfully!")

if __name__ == "__main__":
    folder = input("Enter folder path: ").strip()
    organize_folder(folder)