import os
import json
from pathlib import Path
file_path_os = "studneti.json"
if os.path.exists(file_path_os):
    print(f" {file_path_os} il file esiste ")
else:
    print(f" {file_path_os} il file non esiste ")