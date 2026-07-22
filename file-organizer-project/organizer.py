
import os
import shutil

source_folder = "messy-folder"

file_types = {
".pdf": "Documents",
".txt": "Documents",
".jpg": "Images",
".png": "Images",
".csv": "Data",
".py": "Scripts",
".mp3": "Music"

}

for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)

    if os.path.isfile(file_path):
      _, extension = os.path.splitext(filename)

      if extension in file_types:
        destination_folder = file_types[extension]
        os.makedirs(destination_folder, exist_ok=True)
        shutil.move(file_path, os.path.join(destination_folder, filename))
        print(f"Moved {filename} -> {destination_folder}/")
