# Analytical Dashboard Backend

## Project Setup

1. Create and activate virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Unix/MacOS
```

2. Install dependencies:
```bash
pip install flask flask-sqlalchemy flask-marshmallow flask-swagger flask-jwt-extended apscheduler python-dotenv
```

3. Create `.env` file in root directory with following variables:
```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here
DATABASE_URL=sqlite:///app.db  # or other database URL
```

## Running the Application

1. Start the development server:
```bash
venv\Scripts\flask run --host=0.0.0.0
```

2. Access Swagger UI at:
```
http://localhost:5000/apidocs
```

## Security Notes

- JWT secret keys are stored in environment variables (`.env`) and never in code
- Do not commit `.env` file to version control (add to .gitignore)
- For production use:
  * Set proper SECRET_KEY and JWT_SECRET_KEY
  * Use HTTPS
  * Configure proper database connection
  * Use production WSGI server (e.g., Gunicorn)
