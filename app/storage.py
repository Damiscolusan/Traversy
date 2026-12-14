# load(file)   -> read json file into python 
# loads(text)  -> load json string into python
# dump(data,f) -> write or dump python  into a json file
# dumps(data)  -> dump python dict/list into a json string
# dump(S) dump into string, while load(s) is load string into python 
# storage.py  is for TO LOAD AND SAVE DATA

from pathlib import Path
import json

DATA_DIR = Path('data') # create a new directory or folder
DATA_FILE = DATA_DIR/ 'issues.json' # add a file into the directory

def load_data():
    if DATA_FILE.exists():
        with open (DATA_FILE, 'r') as f:
            content=f.read()
            if content.strip():
                return json.loads(content)
    return [] # return empty array if file not exists

def save_data(data):
    DATA_DIR.mkdir(parents=True, exist_ok=True) #create directory or folder
    with open(DATA_FILE, 'w') as f:
        return json.dump(data,f, indent=2)
    