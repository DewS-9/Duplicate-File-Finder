# Duplicate File Finder

A lightweight command-line tool written in Python that identifies duplicate files in a folder using file sizes and SHA-256 hashing.

The tool helps users identify redundant files and estimate how much storage space they could reclaim by removing unnecessary copies. It does not delete or modify files.

## Features

- Scans files in a user-specified folder.
- Lists detected files and their sizes in bytes.
- Groups files of the same size as potential duplicates.
- Uses SHA-256 hashes to identify files with matching content, even if their names differ.
- Estimates the potential storage savings for each duplicate group.
- Displays the total number of files scanned.
- Handles invalid folder paths, permission errors and other file access errors.
- Requires no third-party Python packages.

## How It Works

1. The user enters a folder path.
2. The program checks whether the path is a valid directory.
3. Files are grouped according to their size.
4. Only files in groups containing at least two files are hashed using SHA-256.
5. Files with matching hashes are reported as exact duplicates.
6. The program estimates recoverable space for each duplicate group, assuming one copy is retained.

Grouping files by size before hashing avoids unnecessary hashing of files with unique sizes.

## Requirements

- Python 3.11 or later (uses `hashlib.file_digest()`).
- Read access to the folder and its files.

## Usage

1. Download or clone this repository.
2. Open a terminal in the project directory.
3. Run:

   ```bash
   python main.py
   ```

   If your system uses the `python3` command, run `python3 main.py` instead.

4. Enter the path of the folder you want to scan when prompted.

   Example (Windows):

   ```text
   Enter the folder path: C:\Users\YourName\Documents
   ```

   Example (Linux or macOS):

   ```text
   Enter the folder path: /home/user/Documents
   ```

5. Review the potential duplicates, matching files and estimated storage savings in the terminal.

## Example Output

The example below shows a folder containing three files, including two identical copies of a five-byte text file.

```text
Enter the folder path: ./sample_files

Files in ./sample_files:
  - notes.txt: 17 bytes
  - report_copy.txt: 5 bytes
  - report.txt: 5 bytes

-----------Potential Duplicate files----------

5 bytes:
- report_copy.txt
- report.txt

--------Exact Duplicate files----------
- report_copy.txt
- report.txt

Potential space that could be saved:  5   bytes

Total files found: 3
```

## Technologies Used

| Technology | Purpose |
| --- | --- |
| Python | Core program logic |
| `os` | Directory validation, file listing and file size retrieval |
| `hashlib` | SHA-256 file hashing |
| `pathlib` | File extension handling |

## Use Cases

- Identify duplicate downloads and documents.
- Review folders containing repeated copies of images or other files.
- Estimate potential storage savings before manually removing duplicates.
- Reduce the time spent comparing files manually.

## Current Limitations

- Only scans files directly inside the selected folder, not nested subfolders.
- Detects matching file content, not visually similar images or nearly identical documents.
- Reports duplicates without deleting or moving them.
- Storage savings are estimates based on file sizes, not actual allocated disk space.

## Future Improvements

- Recursive scanning of subfolders.
- CSV export of duplicate reports.
- Optional duplicate removal with confirmation.
- A graphical user interface.
- Improved reporting when no duplicates are detected.

## License
MIT License - Free to use and modify

## Contributing
Issues and pull requests are welcome!

## Contact
[Dewli Jayalath] - jayalathdewli966@gmail.com]

---

Built as a Python automation portfolio project demonstrating file handling, efficient duplicate detection, hashing and error handling.

