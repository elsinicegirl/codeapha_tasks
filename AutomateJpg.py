import os
import shutil

source_folder = "path/to/source/folder"
destination_folder = "path/to/destination/folder"

# Create destination folder if it doesn't exist
os.makedirs(destination_folder, exist_ok=True)

for filename in os.listdir(source_folder):
    if filename.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)
        
        shutil.move(source_path, destination_path)
        print(f"Moved: {filename}")

print("All JPG files moved successfully.")