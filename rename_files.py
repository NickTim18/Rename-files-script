#Rename files

import os

def rename_files(folder_name):

    files = [file for file in os.listdir(folder_name)]

    for i,file in enumerate(files,start=1):
        new_name = f"file_{i}.txt"
        file_path = os.path.join(folder_name, file)

        new_path = os.path.join(folder_name, new_name)

        os.rename(file_path, new_path)


rename_files('C:\\Users\\lopan\\OneDrive\\Desktop\\UNI')
