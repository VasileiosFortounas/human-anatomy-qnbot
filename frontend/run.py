# frontend/run.py
from frontend.app.app import create_app

app = create_app()

if __name__ == '__main__':
    # Flask server runs on port 5000 (standard for development)
    # The debug=True flag automatically reloads the server on code changes
    app.run(host='0.0.0.0', port=5000, debug=True)