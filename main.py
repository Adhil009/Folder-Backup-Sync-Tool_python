import os
import shutil

# Path to the Downloads folder
directory = os.path.join(os.path.expanduser("~"), "Downloads")

# File extension categories
extensions = {
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",

    ".mp4": "Videos",
    ".avi": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",

    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".ppt": "Documents",
    ".pptx": "Documents",
    ".xls": "Documents",
    ".xlsx": "Documents",

    ".mp3": "Music",
    ".wav": "Music",
    ".aac": "Music",

    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",

    ".exe": "Applications",
    ".msi": "Applications"
}

# Check if the Downloads folder exists
if not os.path.exists(directory):
    print("Downloads folder not found.")
else:
    # Loop through all files in the Downloads folder
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        # Skip directories
        if os.path.isdir(file_path):
            print(f"Skipped '{filename}'. It is a directory.")
            continue

        # Get the file extension
        extension = os.path.splitext(filename)[1].lower()

        # Check if the extension is known
        if extension in extensions:
            folder_name = extensions[extension]
            folder_path = os.path.join(directory, folder_name)

            # Create the destination folder if it doesn't exist
            os.makedirs(folder_path, exist_ok=True)

            destination_path = os.path.join(folder_path, filename)

            # Move the file only if it doesn't already exist
            if not os.path.exists(destination_path):
                shutil.move(file_path, destination_path)
                print(f"Moved '{filename}' to '{folder_name}' folder.")
            else:
                print(f"Skipped '{filename}'. File already exists in '{folder_name}'.")
        else:
            print(f"Skipped '{filename}'. Unknown file extension.")

print("\nFile organization completed successfully!")