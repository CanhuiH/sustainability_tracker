# Sustainability Tracker

Sustainability Tracker is a Django + React app for logging eco-friendly actions (e.g., recycling, bike commutes) and scoring their impact.

## Prerequisites
1. Python 3.10+
2. Node.js 18+ and npm
3. Python virtual environment (python3 -m venv venv)
4. Postman (desktop app)

## Installation

Use pip for the backend and npm for the frontend.

```bash
# clone/open your project root first
cd sustainability_project
```

Backend (Django)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt            # or: pip install django djangorestframework
cd backend
python manage.py runserver                 # runs at http://127.0.0.1:8000
```

Frontend (React)
```bash
cd ../frontend
npm install
npm start                                  # runs at http://localhost:3000
```
If you didn’t set a CRA proxy, set baseURL in frontend/src/api.js to http://127.0.0.1:8000/api/actions/.

## Usage
### Web UI

1. Start the backend (python manage.py runserver).

2. Start the frontend (npm start) and open http://localhost:3000.

3. Add actions with the form; edit via the pop-up modal; delete with the Delete button.

## Testing with Postman
### Import the collection

1. Open Postman → Import.

2. Select ```tests/postman/Sustainability_API.postman_collection.json```

3. The collection appears in the sidebar (e.g., “Sustainability API”).

### Set base URL (if prompted)

1. Open the collection → Variables → set: ```baseURL = http://127.0.0.1:8000```

2. Click Save.

### Run individual requests

1. Start the backend ```python manage.py runserver```.

2. Open a request (e.g., Create action (POST)) → click Send.

3. The response appears in the lower panel.

### Run all tests at once (Collection Runner)

1. In the sidebar, hover the collection → click ▶ Run (Run collection).

2. Ensure your backend is running.

3. Click Run.

4. You’ll see green/red Test Results.

### Notes on error cases

1. 400 (bad input): e.g., send POST body without date.

2. 404 (not found): e.g., GET /api/actions/9999/.

3. 405 (wrong method): e.g., POST to /api/actions/1/.

4. 500 (internal): only if you purposely simulate a storage failure in development (optional).

## Contributing

Pull requests are welcome. For major changes, please open an issue first
to discuss what you would like to change.

Please make sure to update tests as appropriate.

## License

[MIT](https://choosealicense.com/licenses/mit/)