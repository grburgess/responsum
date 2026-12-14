from importlib.resources import files
import os
from shutil import copyfile


def get_path_of_data_dir():
    file_path = str(files("responsum") / "data")

    return file_path


def get_path_of_data_file(data_file):

    data_dir = get_path_of_data_dir()
    file_path = os.path.join(data_dir,data_file)

    return file_path



