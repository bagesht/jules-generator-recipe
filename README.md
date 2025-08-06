# Recipe Finder Application

This application helps you find recipes based on the ingredients you have. It consists of a Python/Flask backend and a simple HTML/JavaScript frontend.

## How to Run

### Backend

1.  Navigate to the `backend` directory.
2.  Install the required Python packages:
    ```
    pip install Flask Flask-CORS
    ```
3.  Run the backend server:
    ```
    python app.py
    ```
    The server will start on `http://127.0.0.1:5000`.

### Frontend

1.  Open the `frontend/index.html` file in your web browser.
2.  Enter the ingredients you have, separated by commas, into the input field.
3.  Click the "Search" button to find recipes.

The frontend will communicate with the backend to fetch and display the recipes.
