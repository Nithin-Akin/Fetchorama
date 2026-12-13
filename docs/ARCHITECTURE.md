
# Fetchorama — System Architecture

## 1. Overview

Fetchorama is a Python application that retrieves public GitHub repository data and persists it in a local SQLite database.

The application separates API communication, input validation, and database operations into distinct responsibilities.

## 2. Component Architecture

```mermaid
flowchart TD
    A[Application Entry Point - main.py]
    B[GitHub URL Parser]
    C[GitHub REST API]
    D[Pagination and Retry Handling]
    E[Repository Collection]
    F[Database Layer - database.py]
    G[SQLite Database]
    H[Repository Retrieval]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
```

## 3. Component Responsibilities

### main.py

Responsible for:
- Application execution.
- GitHub profile URL validation.
- API communication.
- Pagination.
- Retry handling.
- Coordinating database operations.

### database.py

Responsible for:
- Establishing SQLite connections.
- Creating the repositories table.
- Inserting repository records.
- Updating existing records.
- Retrieving stored repositories.

### GitHub REST API

Provides repository metadata, including:
- Repository ID.
- Repository name.
- Description.
- HTML URL.
- Star count.
- Fork count.
- Primary programming language.

### SQLite

Provides local persistent storage.

The GitHub repository ID is used as the primary key to prevent duplicate records.

## 4. Data Flow

1. The application receives a GitHub profile URL.
2. The URL parser validates the input.
3. The application requests repository data from GitHub.
4. Pagination retrieves repositories across multiple API pages.
5. Failed requests are retried up to three attempts per page.
6. Repository responses are collected into a Python list of dictionaries.
7. The database layer creates the table if it does not exist.
8. Parameterized SQL statements insert or update repository records.
9. Stored records can be retrieved using a SELECT query.

## 5. Database Strategy

The repositories table uses GitHub's unique repository ID as its primary key.

SQLite UPSERT is used:

- New ID: insert a new record.
- Existing ID: update the existing record.

This keeps repository records synchronized without creating duplicates.

## 6. Error Handling

The application validates profile URLs and handles request failures through retry logic.

Failed API pages are skipped after the configured retry attempts.

## 7. Testing Strategy

Pytest is used to validate:

- GitHub URL parsing.
- Database table creation.
- Repository insertion.
- GitHub ID preservation.
- UPSERT update behaviour.
- Repository retrieval.

Database tests use temporary databases to isolate test data from the actual application database.

## 8. Current Limitations

- Only public GitHub repositories are fetched.
- API pagination uses a configured maximum page count.
- Retry logic currently uses a fixed retry count.
- Authentication and private repository access are not implemented.
