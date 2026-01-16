import os
import shutil
from datetime import datetime

def organize_directory(path):
    """
    Organizes files in a directory based on their extensions.
    """
    if not os.path.exists(path):
        print(f"Path {path} does not exist.")
        return

    files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
    
    for file in files:
        ext = file.split('.')[-1].lower()
        target_folder = os.path.join(path, ext)
        
        if not os.path.exists(target_folder):
            os.makedirs(target_folder)
            
        shutil.move(os.path.join(path, file), os.path.join(target_folder, file))
        print(f"Moved {file} to {target_folder}")

def log_system_info():
    """
    Logs basic system info to a file.
    """
    with open("system_log.txt", "a") as f:
        f.write(f"Log Entry: {datetime.now()}\n")
        f.write(f"Current User: {os.getlogin()}\n")
        f.write("-" * 30 + "\n")
    print("System info logged.")

if __name__ == "__main__":
    print("Starting Python Automation Suite...")
    # Example usage:
    # organize_directory('./downloads')
    log_system_info()
