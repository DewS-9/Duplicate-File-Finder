import os
import hashlib
from pathlib import Path

# Asking user for the folder path
folder_path = input("Enter the folder path: ").strip()
folder_path = folder_path.strip('"\'')


def calculate_hash(file_path):
    with open(file_path, "rb") as n:
        file_hash = hashlib.file_digest(n, "sha256")
    return file_hash.hexdigest()
# Checking if the folder exists


if os.path.isdir(folder_path):

    try:
        files = os.listdir(folder_path)

        print(f"\nFiles in {folder_path}:")

        file_count = 0
        file_groups = {}
        hash_groups = {}
        for file in files:

            full_path = os.path.join(folder_path, file)

            # Check if the item is actually a file
            if os.path.isfile(full_path):

                # Get file size
                size = os.path.getsize(full_path)
                if size not in file_groups:
                    file_groups[size] = []
                file_groups[size].append(file)

                print(f"  - {file}: {size} bytes")

                file_extension = Path(file).suffix
                file_count += 1

        print("\n-----------Potential Duplicate files----------")
        for size, matching_files in sorted(file_groups.items()):
            if len(matching_files) > 1:
                print(f"\n{size} bytes: ")
                for f in matching_files:
                    print(f"- {f}")

        for size, matching_files in file_groups.items():
            if len(matching_files) > 1:
                for filename in matching_files:
                    full_path = os.path.join(folder_path, filename)
                    file_hash = calculate_hash(full_path)
                    if file_hash not in hash_groups:
                        hash_groups[file_hash] = []
                    hash_groups[file_hash].append(filename)

        print("\n--------Exact Duplicate files----------")
        has_duplicates = False
        for hash_val, duplicate_list in hash_groups.items():
            if len(duplicate_list) > 1:
                has_duplicates = True
                size_2 = 0
                # print(f"\nHash: {hash_val}")
                for filename in duplicate_list:
                    file_extension = Path(filename).suffix
                    print(f"- {filename}")
                    full_path_2 = os.path.join(folder_path, filename)
                    if os.path.isfile(full_path_2):
                        size_2 = os.path.getsize(full_path_2)

                Saved_space = (len(duplicate_list) - 1) * size_2
                if size_2 < 1024:
                    scale = "bytes"
                elif 1024 <= size_2 < 1048576:
                    scale = "KB"
                    Saved_space = round(Saved_space/1024, 2)
                elif 1048576 <= size_2 < 1073741824:
                    scale = "MB"
                    Saved_space = round(Saved_space/1048576, 2)
                else:
                    scale = "GB"
                    Saved_space = round(Saved_space/1073741824, 2)

                print("\nPotential space that could be saved: ", Saved_space, " ", scale)
            print()

            if not has_duplicates:
                print("No exact duplicate files were found.")
        if file_count == 0:
            print("  No files were found in this folder.")

        print(f"Total files found: {file_count}")

    except PermissionError:
        print("Error: Permission denied to access this folder.")

    except OSError as e:
        print(f"An error occurred while accessing the folder: {e}")

else:
    print("Error: The folder does not exist or is not a valid directory.")



