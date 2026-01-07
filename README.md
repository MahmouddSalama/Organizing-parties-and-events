# 🎉 Event Scheduler API

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Contributions Welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)

A powerful RESTful API for organizing parties and events with intelligent time slot scheduling. This application helps users manage events, check time slot availability, and find the best time slots for new events.

---

## 📑 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [API Endpoints](#-api-endpoints)
- [Configuration](#-configuration)
- [Requirements](#-requirements)
- [Running Tests](#-running-tests)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgements](#-acknowledgements)

---

## ✨ Features

- **Event Management**: Create and store events with name, date, start time, and end time
- **Time Slot Validation**: Automatically checks for conflicting time slots before adding new events
- **Smart Scheduling**: Finds the optimal time slot for new events based on existing schedules
- **Flexible Duration**: Supports events with customizable durations
- **RESTful API**: Clean and intuitive API endpoints for easy integration
- **SQLite Database**: Lightweight, file-based database for persistent storage

---

## 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.9+** | Core programming language |
| **Flask** | Web framework for building the REST API |
| **SQLite3** | Lightweight database for event storage |
| **NumPy** | Numerical computing support |
| **Pandas** | Data manipulation and analysis |
| **Joblib** | Serialization utilities |

---

## 📁 Project Structure

```
event-scheduler-api/
├── api.py                 # Main Flask application with API endpoints
├── model/
│   ├── database.py        # SQLite database operations and schema
│   └── model.py           # Event scheduling logic and algorithms
├── database/
│   └── events.db          # SQLite database file (auto-generated)
├── notebook/
│   └── use.ipynb          # Jupyter notebook with usage examples
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

## 🚀 Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Git

### Step-by-Step Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/MahmouddSalama/event-scheduler-api.git
   cd event-scheduler-api
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python api.py
   ```

The API will be available at `http://127.0.0.1:5000`

---

## 📖 Usage

### Quick Start

Once the server is running, you can interact with the API using any HTTP client (curl, Postman, etc.)

### Example: Adding an Event

```bash
curl -X POST http://127.0.0.1:5000/add_events \
  -d "name=Team Meeting" \
  -d "date=2024-01-15" \
  -d "start_time=10:00" \
  -d "end_time=11:00"
```

### Example: Finding Best Time Slot

```bash
curl -X GET http://127.0.0.1:5000/events/best_time \
  -d "date=2024-01-15" \
  -d "duration=2"
```

### Using the Jupyter Notebook

For interactive examples, open the notebook:

```bash
jupyter notebook notebook/use.ipynb
```

---

## 🔌 API Endpoints

### `GET /`
**Description**: Health check endpoint  
**Response**: `"Hello world"`

---

### `POST /add_events`
**Description**: Add a new event to the schedule

**Request Body** (form-data):
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `name` | string | Yes | Event name |
| `date` | string | Yes | Event date (YYYY-MM-DD) |
| `start_time` | string | Yes | Start time (HH:MM) |
| `end_time` | string | Yes | End time (HH:MM) |

**Success Response** (201):
```json
{
  "message": "Event added successfully",
  "event": {
    "name": "Team Meeting",
    "date": "2024-01-15",
    "start_time": "10:00",
    "end_time": "11:00"
  }
}
```

**Error Response** (400):
```json
{
  "error": "Time slot is not available"
}
```

---

### `GET /events/best_time`
**Description**: Find the best available time slot for an event

**Request Body** (form-data):
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `date` | string | Yes | Target date (YYYY-MM-DD) |
| `duration` | float | Yes | Event duration in hours |

**Success Response** (200):
```json
{
  "date": "2024-01-15",
  "start_time": "13:00",
  "end_time": "15:00"
}
```

---

### `GET /events`
**Description**: List all events on a specific date

**Request Body** (form-data):
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `date` | string | Yes | Target date (YYYY-MM-DD) |

**Success Response** (200):
```json
{
  "events": [
    {
      "id": 1,
      "name": "Team Meeting",
      "start_time": "10:00",
      "end_time": "11:00"
    }
  ]
}
```

---

## ⚙️ Configuration

### Default Time Range
The scheduling algorithm operates within a default time range:
- **Start Time**: 09:00
- **End Time**: 21:00

These values can be modified in `model/model.py`:

```python
DEFAULT_START_TIME = "09:00"
DEFAULT_END_TIME = "21:00"
```

### Database Location
The SQLite database is created automatically at `database/events.db`. To change the location, modify the path in `model/database.py`.

---

## 📋 Requirements

### Python Dependencies

| Package | Version | Description |
|---------|---------|-------------|
| Flask | >=2.0.0 | Web framework |
| NumPy | >=1.20.0 | Numerical computing |
| Pandas | >=1.3.0 | Data manipulation |
| Joblib | >=1.0.0 | Serialization utilities |

See `requirements.txt` for the complete list.

---

## 🧪 Running Tests

Currently, this project does not include automated tests. Contributions to add test coverage are welcome!

To test manually:

1. Start the API server
2. Use the provided curl commands or Postman
3. Verify the responses match the expected output

---

## 🤝 Contributing

Contributions are welcome and appreciated! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'Add some amazing feature'
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/amazing-feature
   ```
5. **Open a Pull Request**

### Contribution Guidelines

- Follow PEP 8 style guidelines for Python code
- Add docstrings to new functions and classes
- Update documentation for any API changes
- Test your changes thoroughly before submitting

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2024 Mahmoud Salama

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 Acknowledgements

- [Flask Documentation](https://flask.palletsprojects.com/) - Web framework documentation
- [SQLite Documentation](https://www.sqlite.org/docs.html) - Database documentation
- [Python datetime module](https://docs.python.org/3/library/datetime.html) - Time handling reference

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/MahmouddSalama">Mahmoud Salama</a>
</p>
