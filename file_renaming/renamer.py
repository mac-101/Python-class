import os

folder_path = r"C:\Users\HomePC\Documents\PythonClass\file_renaming\images"

files = [
    f for f in os.listdir(folder_path)
    if f.lower().endswith((".jpg", ".jpeg", ".png", ".gif", ".webp"))
]

for i, filename in enumerate(files, start=1):
    old_path = os.path.join(folder_path, filename)
    
    extension = os.path.splitext(filename)[1]
    
    new_name = f"IMG{i:02d}{extension}"
    
    new_path = os.path.join(folder_path, new_name)
    
    os.rename(old_path, new_path)
    print(f"{filename} -> {new_name}")
    
print("Done!")