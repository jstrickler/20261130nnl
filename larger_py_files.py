import os

START_FOLDER = "."
MINIMUM_SIZE = 1500

for folder, subfolders, files in os.walk(START_FOLDER):
    if '.git' in subfolders:
        subfolders.remove('.git')
    # print(folder)
    for file_name in files:
        if file_name.endswith('.py'):
            file_path = os.path.join(folder, file_name)
            file_size = os.path.getsize(file_path)
            if file_size > MINIMUM_SIZE:
                print(f"{file_size:10d} {file_path}")
