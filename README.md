
# SMS Connect

## Project Description

SMS Connect is a web-based SMS messaging application developed using the Django framework for IT 120 – Integrative Programming and Technologies.

The application allows users to compose and send SMS messages to Philippine mobile numbers through the IPROG SMS API. It provides input validation, error handling, message history, and a real-time character counter.

## Project Objectives

- Develop a functional web application using Django.
- Integrate an external SMS provider through an API.
- Implement input validation and error handling.
- Securely manage API credentials using environment variables.
- Provide an organized and user-friendly messaging interface.

## Developer and Responsibilities

**Kathy C. Pepito**

- Django project setup and configuration
- Backend and frontend development
- Database implementation
- SMS API integration
- Input validation and error handling
- Application testing and debugging
- Project documentation

## Main Features

- SMS composition and sending
- Philippine mobile number validation
- Message validation
- Real-time character counter
- SMS sending history
- Success and error notifications
- Secure API credential storage
- Responsive user interface

## Technologies Used

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite
- IPROG SMS API
- Requests
- Python-dotenv
- Visual Studio Code
- Git and GitHub

## Application Workflow

1. The user opens the SMS Connect application.
2. The user enters a recipient's mobile number.
3. The user composes a message.
4. Django validates the submitted information.
5. The application sends a request to the IPROG SMS API.
6. The provider processes the request.
7. The application displays success or failure feedback.
8. The sending attempt is recorded in the database.

## Project Structure

```text
Django_SMS/
├── sms_app/
│   ├── migrations/
│   ├── templates/
│   │   └── sms_app/
│   │       └── index.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── services.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── sms_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Django_SMS
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 4. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the SMS provider

1. Create an account at https://www.iprogsms.com/.
2. Complete account verification.
3. Obtain an API token.
4. Create a `.env` file in the project root directory.
5. Add the following configuration:

```env
IPROG_API_TOKEN=your_api_token_here
```

Replace the placeholder with your actual API token.

Never upload the actual `.env` file or API token to GitHub.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Run the application

```bash
python manage.py runserver
```

Open the following URL in a web browser:

http://127.0.0.1:8000/

## How to Use

1. Enter a valid Philippine mobile number.
2. Compose a message of up to 160 characters.
3. Click the Send SMS button.
4. Wait for the provider response.
5. View the sending status in the message history.

## Testing Procedures and Results

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Empty form | Display required field errors | Validation errors displayed | Passed |
| Invalid phone number | Reject invalid number | Invalid number error displayed | Passed |
| Empty message | Reject empty message | Required field error displayed | Passed |
| Character counter | Update character count | Counter updated correctly | Passed |
| Missing API credentials | Display configuration error | Configuration error displayed | Passed |
| SMS history | Record sending attempts | Records saved successfully | Passed |
| Unsupported recipient network | Handle provider rejection | Failure notification displayed | Passed |
| Valid SMS request | Submit SMS to provider | SMS successfully submitted | Passed |
| Actual SMS delivery | Recipient receives SMS | SMS received on a TM mobile number | Passed |
| Network connection error | Display connection error | Connection error displayed correctly | Passed |
| Incorrect API token | Handle authentication failure | Authentication failure handled correctly | Passed |

## Security Measures

- API credentials are stored in environment variables.
- Sensitive configuration files are excluded from GitHub.
- Django CSRF protection is implemented.
- User inputs are validated before processing.
- Provider errors are handled without displaying API credentials.
- SMS testing is performed using authorized recipients.

## Known Limitations

- An internet connection is required to send SMS messages.
- SMS sending depends on available provider credits.
- Smart and TNT networks require an approved custom sender name.
- Messages are limited to 160 characters.
- The Submitted status indicates successful API submission and does not automatically confirm actual delivery.
- The application does not support incoming SMS replies.
- The application is intended for local academic demonstration and does not include user authentication or production-level access controls.

## Conclusion

SMS Connect demonstrates the integration of Django with an external SMS service provider. The application successfully processes user inputs, submits SMS messages, handles errors, and records message history.

Actual SMS delivery was successfully verified using a TM mobile number.

## Academic Information

Course: IT 120 – Integrative Programming and Technologies

Academic Year: 2026–2027

Semester: First Semester

Project: Build a Django Application for Sending SMS
