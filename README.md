# Task Analyzer – Full Assignment
This project implements the Smart Task Analyzer using Django + JavaScript.
## Step-by-Step Instructions

### Phase 1: Project Setup (Estimated Time: 15 mins)

1. **Create a Workspace:** Create a new folder named `task-analyzer`.
2. **Virtual Environment:** Open your terminal in this folder and create a virtual environment to keep your dependencies clean.
    - Command: `python -m venv venv`
    - Activate it: `source venv/bin/activate` (Mac/Linux) or `venv\Scripts\activate` (Windows).
3. **Install Django:**
    - Command: `pip install django`
4. **Initialize Project:**
    - Command: `django-admin startproject backend .` (Note the dot at the end to create it in the current folder).
5. **Create App:**
    - Command: `python manage.py startapp tasks`

### Phase 2: Backend Development (Estimated Time: 1 hour 45 mins)

1. **Define Data Models (`tasks/models.py`):**
    - Create a class representing a `Task`.
    - Fields needed: `title` (text), `due_date` (date), `estimated_hours` (integer), `importance` (integer 1-10), `dependencies` (list/JSON).
2. **The "Brain" - Scoring Algorithm (`tasks/scoring.py`):**
    - Create a new file named `scoring.py`.
    - Write a function that accepts a task dictionary.
    - **Logic:**
        - Calculate `Urgency`: Difference between *today* and *due_date*.
        - Factor in `Importance` and `Effort`.
        - Check `Dependencies`.
        - Return a numerical score (e.g., higher score = higher priority).
3. **Create API Views (`tasks/views.py`):**
    - **Endpoint 1 (`/analyze/`):** A View that accepts a POST request containing a list of tasks. It should loop through them, call your scoring function, and return the sorted list.
    - **Endpoint 2 (`/suggest/`):** A View that returns the top 3 tasks for "today" with a tex explanation.
4. **URL Routing (`backend/urls.py` & `tasks/urls.py`):**
    - Connect your views to specific URLs so the frontend can talk to them.

### Phase 3: Frontend Development (Estimated Time: 1.5 hours)

1. **Structure (`frontend/index.html`):**
    - Create a simple HTML page.
    - **Left Side:** An input area (Textarea for JSON input or a standard form).
    - **Right Side:** A results display area.
    - **Controls:** Buttons for "Analyze" and a dropdown for "Sorting Strategy" (e.g., Fastest Wins, Deadline Driven).
2. **Styling (`frontend/styles.css`):**
    - Make it readable. Use color coding for priorities (Red for High, Green for Low).
3. **Interactivity (`frontend/script.js`):**
    - Write a function to read data from the input.
    - Use `fetch()` to send this data to your Django backend (`http://127.0.0.1:8000/api/tasks/analyze/`).
    - Receive the sorted JSON response.
    - Dynamically generate HTML cards for each task and display them.

### Phase 4: Quality Check & Documentation (Estimated Time: 30 mins)

1. **Edge Case Testing:**
    - What happens if I submit a task due in 1990?
    - What if `importance` is missing?
2. **README.md:**
    - Write a file explaining *how* your algorithm works. Why did you weigh "Urgency" more than "Effort"?
    - Include instructions on how to run the server.

## 4. Project Structure

Organize your files exactly like this to maintain industry standards.
task-analyzer/
├── backend/                  # Main Django Project Folder
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── tasks/                    # Your App Folder
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py             # Database structure
│   ├── scoring.py            # YOUR CUSTOM ALGORITHM GOES HERE
│   ├── tests.py              # Unit tests
│   ├── urls.py               # App-specific URLs
│   └── views.py              # API Logic
├── frontend/                 # Frontend Files
│   ├── index.html
│   ├── styles.css
│   └── script.js
├── manage.py
├── db.sqlite3
└── requirements.txt
