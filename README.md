# Organization Member Management System

A modern desktop application built with Python and CustomTkinter for managing organization members with features like login, CRUD operations, search, and dark mode.

## Features
- **User Authentication**: Secure login system
- **Member Management**: Add, Edit, Delete members
- **Search Functionality**: Quick search by NIM
- **Data Persistence**: SQLite database storage
- **Modern UI**: Animated interface with dark/light mode
- **Responsive Design**: Clean and intuitive layout

## Tech Stack
- Python 3.x
- CustomTkinter (for modern UI)
- SQLite (for data persistence)

## File Structure
```
organization_management/
├── main.py                 # Main application entry point
├── database.py             # Database operations
├── models.py               # Data models
├── auth.py                 # Authentication system
├── ui_components.py        # Reusable UI components
├── utils.py                # Utility functions
├── config.py               # Configuration settings
└── README.md              # Documentation
```

## Setup Instructions

### Prerequisites
- Python 3.7+
- pip package manager

### Installation
1. Clone or download the project
2. Install dependencies:
```bash
pip install customtkinter
```
3. Run the application:
```bash
python main.py
```

### First Run
- The application will automatically create the database and required tables
- Default admin user is created: username: `admin`, password: `admin123`
- After first login, it's recommended to change the default password

## Security Notes
- Passwords are hashed using bcrypt
- Database connection is properly closed after operations
- Input validation is implemented for all user inputs

## Development
The application follows clean code principles with separation of concerns:
- UI logic separated from business logic
- Database operations encapsulated in dedicated module
- Configuration stored in separate file
- Reusable UI components for consistency

## Database Schema
The application uses SQLite with the following tables:
- `users`: Stores authentication information
- `members`: Stores member information