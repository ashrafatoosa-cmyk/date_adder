import os
from datetime import datetime

def add_date_to_filenames():
    """
    Adds today's date (YYYY-MM-DD) to the beginning of every filename in the current folder.
    Skips the script itself and common documentation files.
    """
    # Get current date in YYYY-MM-DD format
    today = datetime.now().strftime('%Y-%m-%d')
    prefix = f"{today}_"

    # Get all files in the current directory
    files = [f for f in os.listdir('.') if os.path.isfile(f)]

    # Files to exclude from renaming
    exclude_files = ['add_date.py', 'date_adder.py', 'README.md', 'GEMINI.md']

    count = 0
    for filename in files:
        # Skip excluded files and files that already have the date prefix
        if filename in exclude_files or filename.startswith(prefix):
            continue

        new_filename = f"{prefix}{filename}"
        
        try:
            os.rename(filename, new_filename)
            print(f"Renamed: {filename} -> {new_filename}")
            count += 1
        except Exception as e:
            print(f"Error renaming {filename}: {e}")

    print(f"\nSuccessfully renamed {count} files.")

if __name__ == "__main__":
    add_date_to_filenames()
