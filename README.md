# Hotel Reception Shift Planner - Group 8

Business Programming, Option D. A small local web application for creating and maintaining hotel reception shift assignments.

## Team
- Ameni Ben Fadhel - business problem, requirements, Agile/Scrum, HTML/CSS form and styling
- Tsvetoslav Ivanchev - Flask set-up, SQLite, Add/View shifts, backlog and sprint plan
- Hristo Boyanov - Edit/Delete, validation, automated tests, README

All three members take part in final testing, the report and the video.

## Features
- Add an employee to a Morning, Evening or Night shift on a selected date
- View assignments ordered by date and shift
- Edit and remove an assignment
- Data is saved in SQLite and is still there after a restart
- Blank or invalid entries and exact duplicates are rejected with a message

## Run on Windows
1. Install Python 3.10 or newer from python.org (tick **Add python.exe to PATH**).
2. Open Command Prompt in this folder (in GitHub Desktop: **Repository > Open in Command Prompt**).
3. `py -m venv .venv`
4. `.venv\Scripts\activate`
5. `pip install -r requirements.txt`
6. `python app.py`
7. Open `http://127.0.0.1:5000` in the browser.
8. Press `Ctrl+C` in Command Prompt to stop the application.

Next time you only need steps 2, 4, 6 and 7.

## Run on macOS/Linux
1. `python3 -m venv .venv`
2. `source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. `python3 app.py`
5. Open `http://127.0.0.1:5000`

## Automated tests
With the virtual environment active:

```
python -m unittest -v test_app.py
```

All 8 tests should end with `OK`.

## Files
- `app.py` - Flask routes, validation and SQLite operations
- `templates/index.html` - add form and schedule table
- `templates/edit.html` - edit form
- `static/style.css` - styling
- `test_app.py` - automated tests
- `planning/` - backlog, sprint plan, board guide, commit plan and manual test sheet
- `docs/` - report, team guide, video plan and checklists
- `evidence/` - screenshots used in the report

The database file `shifts.db` is created automatically the first time the app runs. It is not uploaded to GitHub.

## Scope
This course application is for one reception team. It does not manage leave, payroll, logins or automatic rota planning, and it does not check legal working-time rules. These are possible future improvements.
