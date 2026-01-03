# Django ToDo App

A simple and elegant ToDo application built with Django, featuring a modern dark UI with Bootstrap and custom CSS.

## Features

- ✅ Add new tasks
- ✅ Mark tasks as completed
- ✅ Undo completed tasks
- ✅ Edit task descriptions
- ✅ Delete tasks
- ✅ Responsive design
- ✅ Django Admin integration

## Technologies Used

- **Backend**: Django 5.2.8
- **Frontend**: HTML, CSS, Bootstrap 5, Font Awesome
- **Database**: SQLite
- **Styling**: Custom CSS with glassmorphism effects

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/omarfarukhridoy40/django-todo-app.git
   cd django-todo-app
   ```

2. Create a virtual environment:
   ```bash
   python -m venv env
   # On Windows:
   env\Scripts\activate
   # On macOS/Linux:
   source env/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Collect static files:
   ```bash
   python manage.py collectstatic
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

7. Open your browser and go to `http://127.0.0.1:8000/`

## Usage

- Visit the home page to view your tasks
- Use the form at the bottom to add new tasks
- Click "Done" to mark tasks as completed
- Click "Undo" to move tasks back to pending
- Click the pencil icon to edit tasks
- Click the trash icon to delete tasks

## Admin Panel

Access the Django admin at `/admin/` to manage tasks directly.

## Project Structure

```
todo_main/          # Main Django project
├── settings.py
├── urls.py
└── views.py

todo/               # Todo app
├── models.py       # Task model
├── views.py        # CRUD operations
├── urls.py         # URL patterns
├── admin.py        # Admin configuration
└── migrations/

templates/          # HTML templates
static/             # CSS files
```

## Contributing

Feel free to fork this project and submit pull requests!

## License

This project is open source and available under the [MIT License](LICENSE).