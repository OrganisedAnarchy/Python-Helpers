import os
import re
import shutil
import zipfile

dir_path = input("Enter the directory path:")

delete_similar = False

#Extracts files from the directory if they are zip files into a folder with the same name as the zip file
def extract_files(dir_path):
    for root, _, files in os.walk(dir_path):
        for file in files:
            if file.endswith(".zip"):
                print(f"Found zip file: {file}\n")
                os.makedirs(os.path.join(root, file.replace(".zip", "")), exist_ok=True)
                with zipfile.ZipFile(os.path.join(root, file), 'r') as zip_ref:
                    print(f"Extracting: {file}")
                    for f in zip_ref.namelist():
                        print(f"Found in zip: {f}")
                    zip_ref.extractall(os.path.join(root, file.replace(".zip", "")))
                    remove_emulator_host_files(os.path.join(root, file.replace(".zip", "")))
                    

# Removes emulator host files (e.g., .txt files) from the specified directory and its subdirectories
def remove_emulator_host_files(dir_path):
    global delete_similar
    for root, _, files in os.walk(dir_path):
        for file in files:
            if file.endswith(".txt"):  # Replace with the actual file name to remove
                file_contents = open(os.path.join(root, file), 'r').read()
                print(f"Contents of {file}:")
                print(file_contents)
                if delete_similar:
                    os.remove(os.path.join(root, file))
                    print(f"Deleted {file}")
                else:
                    delete = input(f"Do you want to delete {file}? (y/n): ")
                    if delete.lower() == 'y':
                        os.remove(os.path.join(root, file))
                        print(f"Deleted {file}")
                        delete_similar = input("Do you want to delete all similar files automatically in the future? (y/n): ").lower() == 'y'

#renames files to remove prefix id numbers common with emulation file storage especially for ROMs
def rename_files(dir_path):
    for root, _, files in os.walk(dir_path):
        for file in files:
            if "_" in file:
                new_name = re.sub(r'^\d+_', '', file)
                source = os.path.join(root, file)
                destination = os.path.join(root, new_name)
                if not os.path.exists(destination):
                    os.rename(source, destination)
                else:
                    print(f"Skipped duplicate: {new_name}")
                print(f"Renamed: {source} -> {destination}")

#Moves the specified file type from all subdirectories into the current directory
def file_mover(dir_path):
    extensions = input("Enter the file extensions to move (comma-separated):")
    extension_arr = [ext.strip() for ext in extensions.split(",")]
    for i, extension in enumerate(extension_arr):
        if not extension.startswith("."):
            extension_arr[i] = "." + extension
        if extension_arr[i] == "." or extension_arr[i] == "":
            print("Invalid extension")
            return
        if extension_arr[i] == ".cue":
            print("CUE files are not allowed")
            return
    for root, _, files in os.walk(dir_path):
        if root == dir_path:
            continue
        
        for file in files:
            if any(file.endswith(ext) for ext in extension_arr):
                source = os.path.join(root, file)
                destination = os.path.join(dir_path, file)
                if not os.path.exists(destination):
                    shutil.move(source, destination)
                else:
                    print(f"Skipped duplicate: {file}")
                print(f"Moved: {source} -> {destination}")

def cleanup_empty_dirs(dir_path):
    for root, _, files in os.walk(dir_path, topdown=False):
        if root != dir_path and not os.listdir(root):
            os.rmdir(root)
    print("Running Cleanup")

def main():
    extract_files(dir_path)
    rename_files(dir_path)
    file_mover(dir_path)
    cleanup_empty_dirs(dir_path)

if __name__ == "__main__":
    main()