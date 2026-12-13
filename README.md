
# Fetchorama

A Python application that fetches GitHub user repositories through the GitHub REST API and stores repository information in a local SQLite database.

## Features

- GitHub profile URL validation.
- Fetch public repositories using the GitHub REST API.
- Paginated API requests.
- Retry handling for failed requests.
- SQLite database persistence.
- Preserve GitHub's unique repository IDs.
- UPSERT support to update existing repository records without creating duplicates.
- Retrieve stored repository information.
- Automated tests using pytest fixtures.

## Tech Stack

- Python 3.12+
- Requests
- SQLite3
- Pytest

## Project Structure

```text
fetchorama/
│
├── main.py
├── database.py
├── fetchorama.db
├── requirements.txt
├── README.md
├── docs/
│   └── ARCHITECTURE.md
│
└── tests/
    ├── test_main.py
    └── test_database.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Nithin-Akin/Fetchorama.git
cd Fetchorama
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

macOS / Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python main.py
```

Fetchorama will:

1. Validate the GitHub profile URL.
2. Fetch repositories through the GitHub API.
3. Handle pagination and retry failed requests.
4. Create the SQLite database table if necessary.
5. Insert new repositories or update existing ones.
6. Retrieve and display stored repositories.

## Database Schema

The `repositories` table contains:

| Column | Type | Description |
|---|---|---|
| id | INTEGER PRIMARY KEY | GitHub repository ID |
| name | TEXT | Repository name |
| description | TEXT | Repository description |
| url | TEXT | GitHub repository URL |
| stars | INTEGER | Star count |
| forks | INTEGER | Fork count |
| language | TEXT | Primary programming language |

GitHub repository IDs are used as primary keys to uniquely identify repositories.

SQLite UPSERT functionality prevents duplicate records and updates existing repository information when the application runs again.

## Testing

Run the test suite:

```bash
python -m pytest -v
```

The tests cover URL validation and database operations, including table creation, insertion, ID preservation, UPSERT behaviour and retrieval.

## Future Improvements

- More comprehensive API integration tests.
- Improved retry strategies with exponential backoff.
- Better logging and error reporting.
- Command-line arguments for selecting GitHub profiles and pagination limits.

## Author

**Nithin Sathya**

GitHub: [Nithin-Akin](https://github.com/Nithin-Akin)
