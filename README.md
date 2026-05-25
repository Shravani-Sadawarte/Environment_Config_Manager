# Environment & Configuration Manager

## Project Overview

The Environment & Configuration Manager is a backend infrastructure module developed in Python. It centralizes application configurations, environment settings, API keys, and database credentials in a single location. The system ensures secure handling of sensitive information and validates required configuration values before the application starts.

---

## Objective

To create a centralized configuration management system that:

- Loads environment variables from a `.env` file.
- Validates required configuration settings.
- Handles missing configuration keys.
- Protects sensitive information such as API keys and database credentials.
- Improves maintainability and security of backend applications.

---

## Features

### 1. Environment Loader
Loads configuration values from a `.env` file using the python-dotenv library.

### 2. Configuration Validation
Checks whether all required configuration variables are available before application startup.

### 3. Missing Key Handling
Detects missing environment variables and displays an appropriate error message.

### 4. Secure Secrets Management
Stores sensitive information outside source code and prevents exposure through version control.

### 5. Centralized Configuration System
All application settings are managed from a single configuration file.

---

## Project Structure

Environment_Config_Manager/

├── .env

├── .env.example

├── .gitignore

├── app.py

├── config.py

└── README.md

---

## Technologies Used

- Python 3.x
- python-dotenv
- Visual Studio Code
- GitHub

---

## Installation

Install the required package:

```bash
pip install python-dotenv
```

---

## Configuration

Create a `.env` file and add the following variables:

```env
APP_NAME=
PORT=
DATABASE_URL=
API_KEY=
```

---

## Running the Project

Execute the following command:

```bash
python app.py
```

Expected Output:

```text
All configurations loaded successfully!
Application Started
Project Name: Environment Manager
Port: 5000
```

---

## Missing Key Validation Example

If a required key is removed from the `.env` file:

```env
APP_NAME=Environment Manager
PORT=5000
DATABASE_URL=mydatabase
```

The system will generate an error indicating the missing configuration key.

Example:

```text
Exception: Missing configuration keys: API_KEY
```

---

## Security Measures

- Sensitive information is stored in `.env`.
- `.env` is excluded from GitHub using `.gitignore`.
- `.env.example` is provided to show required variables without exposing secrets.

---

## Advantages

- Improved security
- Easy configuration management
- Better maintainability
- Supports multiple environments
- Prevents accidental exposure of sensitive data

---

## Future Enhancements

- Support multiple environments (Development, Testing, Production)
- Configuration encryption
- Logging and monitoring support
- Cloud secret manager integration

---

## Conclusion

The Environment & Configuration Manager successfully centralizes application settings, validates configuration values, handles missing keys, and secures sensitive information. This improves the reliability, maintainability, and security of backend applications.