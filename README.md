# We Deliver Clark Summit

A modern, responsive web application for local food and grocery delivery in Clark Summit, PA. This application allows users to browse local merchants, add items to their cart, and place delivery orders.

## Features

- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Modern UI**: Clean, intuitive interface with smooth animations
- **Merchant Browsing**: Browse restaurants, grocery stores, and more
- **Shopping Cart**: Add/remove items and adjust quantities
- **Order Tracking**: Real-time order status updates
- **User Authentication**: Secure user accounts (future implementation)
- **Admin Dashboard**: Manage merchants, orders, and users (future implementation)

## Tech Stack

- **Backend**: Python 3.9+, Flask 2.0+
- **Frontend**: HTML5, CSS3, JavaScript, Tailwind CSS
- **Database**: SQLite (development), PostgreSQL (production-ready)
- **Deployment**: Docker, Gunicorn, Nginx

## Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Node.js and npm (for frontend assets)

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/we-deliver-clark-summit.git
cd we-deliver-clark-summit
```

### 2. Set Up a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///wedeliver.db
```

### 5. Initialize the Database

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### 6. Run the Application

```bash
flask run
```

Open your browser and navigate to `http://localhost:5000`

## Project Structure

```
we-deliver-clark-summit/
├── app/                      # Application package
│   ├── __init__.py          # Application factory
│   ├── models.py            # Database models
│   ├── routes/              # Route handlers
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication routes
│   │   ├── main.py          # Main application routes
│   │   └── merchant.py      # Merchant-specific routes
│   ├── static/              # Static files (CSS, JS, images)
│   │   ├── css/
│   │   ├── js/
│   │   └── images/
│   └── templates/           # Jinja2 templates
│       ├── base.html        # Base template
│       ├── auth/            # Authentication templates
│       └── errors/          # Error pages
├── migrations/              # Database migrations
├── tests/                   # Test suite
├── .env                    # Environment variables
├── .gitignore
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
└── wsgi.py                # WSGI entry point
```

## Available Commands

- `flask run` - Run the development server
- `flask test` - Run tests
- `flask shell` - Open a Python shell with app context
- `flask db upgrade` - Apply database migrations
- `flask db migrate` - Create a new database migration

## Configuration

Configuration is handled through environment variables. The following variables can be set:

- `FLASK_APP`: The application entry point (default: `wsgi.py`)
- `FLASK_ENV`: The environment (development, production, testing)
- `SECRET_KEY`: Secret key for session management
- `DATABASE_URL`: Database connection URL
- `MAIL_SERVER`, `MAIL_PORT`, `MAIL_*`: Email configuration
- `GOOGLE_MAPS_API_KEY`: Google Maps API key for location services

## Testing

To run the test suite:

```bash
flask test
```

## Deployment

### Production with Gunicorn and Nginx

1. Install Gunicorn:
   ```bash
   pip install gunicorn
   ```

2. Run with Gunicorn:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5000 wsgi:app
   ```

3. Set up Nginx as a reverse proxy (example config in `deployment/nginx.conf`)

### Docker Deployment

1. Build the Docker image:
   ```bash
   docker build -t we-deliver .
   ```

2. Run the container:
   ```bash
   docker run -d -p 5000:5000 --name we-deliver we-deliver
   ```

## Contributing

1. Fork the repository
2. Create a new branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Flask](https://flask.palletsprojects.com/) - The web framework used
- [Tailwind CSS](https://tailwindcss.com/) - For styling
- [Font Awesome](https://fontawesome.com/) - For icons
- [Alpine.js](https://alpinejs.dev/) - For interactive components

## Support

For support, email support@wedeliverclarksummit.com or open an issue on GitHub.
