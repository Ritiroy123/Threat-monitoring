# Threat Monitoring & Alert Management Backend API

## Project Overview
This project is a backend REST API built using **Django** and **Django REST Framework (DRF)**.
The system ingests security-related events from multiple sources and automatically generates
alerts based on event severity.

It is designed as an **API-only backend** with secure authentication, role-based access control,
and clean RESTful APIs. The project can be integrated in the future with surveillance systems,
SIEM tools, or AI-based threat detection platforms.

---

## Setup Instructions

### 1. Clone the repository

git clone <your-github-repository-url>
cd events
### 2. Create and activate virtual environment
python -m venv venv

Activate:

Windows
   venv\Scripts\activate
Linux / Mac
  source venv/bin/activate
### 3. Install dependencies
  pip install -r requirements.txt

### 4. Apply database migrations
   python manage.py migrate
### 5. Create admin user
   python manage.py createsuperuser

### 6. Run the server
   python manage.py runserver
   The server will run at:
     http://127.0.0.1:8000/
     

### 7. API Endpoints List
Authentication
| Method | Endpoint             | Description                          |
| ------ | -------------------- | ------------------------------------ |
| POST   | `/api/auth/login/`   | Obtain JWT access and refresh tokens |
| POST   | `/api/auth/refresh/` | Refresh JWT access token             |

Events (Admin Only)
| Method | Endpoint       | Description             |
| ------ | -------------- | ----------------------- |
| POST   | `/api/events/` | Ingest a security event |

### Request Body Example
 {
  "source_name": "Firewall-01",
  "event_type": "Intrusion",
  "severity": 3,
  "description": "Multiple failed login attempts detected"
}

### Alerts

| Method | Endpoint                   | Access         |
| ------ | -------------------------- | -------------- |
| GET    | `/api/alerts/`             | Admin, Analyst |
| GET    | `/api/alerts/?severity=3`  | Admin, Analyst |
| GET    | `/api/alerts/?status=1`    | Admin, Analyst |
| PATCH  | `/api/alerts/{id}/status/` | Admin only     |


### Update Alert Status

{
  "status": 2
}

### Severity and Status Mapping
   ### Event Severity
      
    | Value | Meaning  |
    | ----- | -------- |
    | 1     | Low      |
    | 2     | Medium   |
    | 3     | High     |
    | 4     | Critical |


### Alert Status
  | Value | Meaning      |
    | ----- | ------------ |
    | 1     | Open         |
    | 2     | Acknowledged |
    | 3     | Resolved     |


    


```bash