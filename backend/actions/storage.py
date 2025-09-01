import json
import os
from datetime import date, datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), 'actions.json')

def _ensure_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump([], f)

def load_data():
    _ensure_file()
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    # Convert any datetime.date into ISO string before saving
    def convert(obj):
        if isinstance(obj, (date, datetime)):
            return obj.isoformat()
        raise TypeError("Type not serializable")

    tmp = DATA_FILE + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(data, f, indent=2, default=convert)
    os.replace(tmp, DATA_FILE)

