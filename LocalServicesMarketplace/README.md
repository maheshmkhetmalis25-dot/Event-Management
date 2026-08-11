# LocalLink — Local Services Marketplace

Fresh Flask + MySQL project implementing only the requested functionality:

- Freelancer profiles: name, skills, city, hourly rate, bio, contact.
- Client requests: task description, budget, city, contact.
- Public freelancer listing with search/filter.
- Public request listing with search/filter.
- Detail pages.
- Simple contact buttons.
- Responsive UI with local SVG illustrations.
- No payments, messaging, authentication, ratings, or admin panel.

## Setup

1. Open `database/schema.sql` in MySQL Workbench and run the whole file.
2. Open `app.py` and replace `YOUR_MYSQL_PASSWORD` with your MySQL root password.
3. In the VS Code terminal:
   `python -m pip install -r requirements.txt`
4. Run:
   `python app.py`
5. Open:
   `http://127.0.0.1:5000/`

Do NOT use VS Code Live Server for Flask pages.
