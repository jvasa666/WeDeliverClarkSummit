# AI Development Rules for We Deliver Clark Summit

This document outlines the core technologies used in the "We Deliver Clark Summit" application and provides guidelines for AI-assisted development to ensure consistency and maintainability.

## Tech Stack Overview

The application is built with the following technologies:

*   **Backend Framework**: Python with Flask for handling server-side logic, routing, and API endpoints.
*   **Templating Engine**: Jinja2 for rendering dynamic HTML content on the server side.
*   **Frontend Styling**: Tailwind CSS for utility-first CSS, enabling rapid and responsive UI development. Custom CSS variables are also used for consistent theming.
*   **Frontend Interactivity**: Alpine.js for lightweight, declarative JavaScript functionality directly in HTML, and plain JavaScript for more complex client-side logic and animations.
*   **Icons**: Font Awesome for a comprehensive set of scalable vector icons.
*   **Database**: SQLite for local development, with PostgreSQL recommended for production environments.
*   **Environment Management**: Python `venv` for isolated project dependencies and `python-dotenv` for managing environment variables.
*   **Session Management**: Flask-Session for handling user sessions.
*   **Database Migrations**: Flask-Migrate (via Flask-SQLAlchemy integration) for managing database schema changes.

## Library Usage Guidelines

To maintain consistency and leverage existing patterns, please adhere to the following rules when making changes or adding new features:

*   **Backend Logic**: All server-side code should be written in Python using the Flask framework.
*   **HTML Templating**: Use Jinja2 for all dynamic HTML generation. Avoid embedding complex logic directly in templates; keep them focused on presentation.
*   **Styling**: Prioritize Tailwind CSS utility classes for all styling needs. If a specific style cannot be achieved with Tailwind, extend the `tailwind.config.js` or add minimal custom CSS in `base.html` using the existing CSS variable structure. Ensure designs are responsive.
*   **Icons**: Always use Font Awesome for icons. If a required icon is not available, consider a suitable alternative from the Font Awesome library.
*   **Frontend Interactivity**: For simple UI interactions (e.g., toggling visibility, basic form handling), use Alpine.js. For more complex client-side logic, use vanilla JavaScript. Avoid introducing new frontend frameworks (e.g., React, Vue, Angular) unless explicitly requested and approved.
*   **Database Interactions**: Use Flask-SQLAlchemy for all database operations, adhering to the existing model definitions.
*   **Flash Messages/Toasts**: Utilize the existing Flask `flash` message system in `base.html` for user notifications (success, error, etc.). This system provides a toast-like experience.
*   **Error Pages**: Use the existing error templates (`templates/errors/404.html`, `500.html`, `error.html`) for displaying error messages.
*   **Configuration**: Manage application settings and sensitive information using environment variables loaded via `python-dotenv`.