# ⚡ Fetchorama

### Your GitHub repositories. Fetched, structured, and stored.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-13%20Passing-2ea44f?style=for-the-badge&logo=pytest&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

[Repository](https://github.com/Nithin-Akin/Fetchorama) · [Features](#-features) · [Architecture](#-architecture) · [Getting Started](#-getting-started) · [Testing](#-testing)

---

## ✨ Overview

**Fetchorama** is a lightweight Python application that retrieves public repositories from GitHub using the GitHub REST API and persists the collected data in a local SQLite database.

It demonstrates the fundamentals of working with external APIs, validating user input, handling network failures, processing paginated responses, and building reliable database persistence.

> Fetch data. Handle failures. Store it reliably.

## 🚀 Features

| Feature | Description |
|---|---|
| 🌐 GitHub API Integration | Fetch public repository information directly from GitHub's REST API. |
| 📄 Pagination | Retrieve repositories across multiple API pages. |
| 🛡️ URL Validation | Validate GitHub profile URLs before making API requests. |
| 🔁 Retry Handling | Retry failed HTTP requests. |
| 🗄️ SQLite Persistence | Store repository information locally. |
| ♻️ UPSERT Operations | Update existing repositories without creating duplicate records. |

## 🏗️ Architecture

Fetchorama follows a simple separation of responsibilities:

- **main.py** — input validation, API communication, pagination, and application flow.
- **database.py** — SQLite connections, table creation, insertion, updates, and retrieval.
- **SQLite** — persistent storage for collected repository information.

### Data flow

```mermaid
flowchart TD
    A([GitHub Profile URL]) --> B[URL Validation]
    B --> C{Valid URL?}
    C -- No --> D[Reject Input]
    C -- Yes --> E[Build GitHub API Request]
    E --> F[Send HTTP Request]
    F --> G{Request Successful?}
    G -- No --> H[Retry Request]
    H --> F
    G -- Yes --> I[Parse Repository Data]
    I --> J[Collect Paginated Results]
    J --> K[Save to SQLite]
    K --> L[UPSERT Existing Records]
    L --> M[Retrieve Stored Repositories]
    M --> N([Display Results])
```

For a more detailed explanation, see [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core application |
| Requests | HTTP communication with GitHub |
| SQLite3 | Local relational database |
| Pytest | Automated testing |
| Git & GitHub | Version control and hosting |

## 📂 Project Structure

```text
Fetchorama/
│
├── main.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── docs/
│   └── ARCHITECTURE.md
│
└── tests/
    ├── test_main.py
    └── test_database.py
```

The SQLite database (`fetchorama.db`) is generated locally when the application runs and is excluded from version control.

## ⚙️ Getting Started

### Prerequisites

- Python 3.12 or later
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Nithin-Akin/Fetchorama.git
cd Fetchorama
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Fetchorama

```bash
python main.py
```

The application validates the configured GitHub profile URL, fetches repository data, stores it in SQLite, and retrieves the stored records.

## 🗄️ Database Design

Fetchorama uses a local SQLite database named `fetchorama.db`.

### Repositories table

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER | GitHub repository ID (Primary Key) |
| `name` | TEXT | Repository name |
| `description` | TEXT | Repository description |
| `url` | TEXT | Repository HTML URL |
| `stars` | INTEGER | Number of stars |
| `forks` | INTEGER | Number of forks |
| `language` | TEXT | Primary programming language |

### Why UPSERT?

Every GitHub repository has a unique ID.

Fetchorama uses that ID as the primary key and SQLite's `ON CONFLICT DO UPDATE` functionality to:

- Insert repositories that do not already exist.
- Update existing repository information.
- Avoid duplicate records when the application runs repeatedly.

## 🧪 Testing

Fetchorama uses **Pytest** to validate its core functionality.

Run the test suite:

```bash
python -m pytest -v
```

### Test coverage

| Test area | Tests |
|---|---:|
| Database table creation | 1 |
| Repository insertion | 1 |
| GitHub ID preservation | 1 |
| Existing record updates | 1 |
| Repository retrieval | 1 |
| GitHub URL validation | 8 |
| **Total** | **13** |

![Pytest](https://img.shields.io/badge/Pytest-13%2F13%20Passed-2ea44f?style=for-the-badge&logo=pytest&logoColor=white)

All 13 automated tests passed during project verification.

## 🧠 Engineering Concepts Demonstrated

- REST API integration
- HTTP request handling and timeouts
- Input validation and URL parsing
- Pagination
- Retry mechanisms
- Relational database fundamentals
- SQL parameterized queries
- Primary keys and data integrity
- UPSERT operations
- Modular application design
- Fixture-based automated testing

## 🔮 Future Improvements

Potential directions for extending Fetchorama:

- Command-line arguments for configurable GitHub usernames.
- GitHub API authentication for higher rate limits.
- Structured logging instead of console-only messages.
- Retry backoff and more selective retry handling.
- Repository filtering and sorting.
- A dashboard for repository analytics.

## 👨‍💻 Author

**Nithin Sathya**

BCA Student | Aspiring AI Engineer

[![GitHub](https://img.shields.io/badge/GitHub-Nithin--Akin-181717?style=for-the-badge&logo=github)](https://github.com/Nithin-Akin)

[![Fetchorama Repository](https://img.shields.io/badge/Project-Fetchorama-0969DA?style=for-the-badge&logo=github)](https://github.com/Nithin-Akin/Fetchorama)

---

**Built with Python. Powered by curiosity.**

*Fetchorama — A small project built to understand the bigger picture.*
