import os

def save_file(uploaded_file, path):
    with open(path, "wb") as f:
        f.write(uploaded_file.read())
    return path