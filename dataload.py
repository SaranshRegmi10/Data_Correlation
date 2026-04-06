import kagglehub
import os

# Download latest version
def path():
    path = kagglehub.dataset_download("danielgrijalvas/movies")

    print("Path to dataset files:", path)
    print(os.listdir(path))

    return path

path()