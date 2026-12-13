
import sqlite3
import pytest

import database


@pytest.fixture
def database_path(tmp_path, monkeypatch):
    """Give each test its own temporary database."""
    path = tmp_path / "test_fetchorama.db"
    monkeypatch.setattr(database, "DATABASE_NAME", str(path))
    return path


@pytest.fixture
def initialized_database(database_path):
    """Create the repositories table."""
    database.create_table()
    return database_path


@pytest.fixture
def sample_repositories():
    """Provide sample GitHub repository data."""
    return [
        {
            "id": 101,
            "name": "Fetchorama",
            "description": "GitHub repository tracker",
            "html_url": "https://github.com/user/Fetchorama",
            "stargazers_count": 5,
            "forks_count": 2,
            "language": "Python",
        },
        {
            "id": 202,
            "name": "ProjectX",
            "description": "An AI project",
            "html_url": "https://github.com/user/ProjectX",
            "stargazers_count": 10,
            "forks_count": 3,
            "language": "Java",
        },
    ]


def test_create_table(database_path):
    database.create_table()

    connection = sqlite3.connect(database_path)
    cursor = connection.cursor()
    cursor.execute("PRAGMA table_info(repositories)")
    columns = [row[1] for row in cursor.fetchall()]
    connection.close()

    assert columns == [
        "id", "name", "description", "url",
        "stars", "forks", "language"
    ]


def test_save_repositories_inserts_records(
    initialized_database, sample_repositories
):
    database.save_repositories(sample_repositories)

    connection = sqlite3.connect(initialized_database)
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM repositories")
    count = cursor.fetchone()[0]
    connection.close()

    assert count == 2


def test_save_repositories_preserves_github_ids(
    initialized_database, sample_repositories
):
    database.save_repositories(sample_repositories)

    connection = sqlite3.connect(initialized_database)
    cursor = connection.cursor()
    cursor.execute("SELECT id FROM repositories ORDER BY id")
    ids = [row[0] for row in cursor.fetchall()]
    connection.close()

    assert ids == [101, 202]


def test_save_repositories_updates_existing_records(
    initialized_database, sample_repositories
):
    database.save_repositories(sample_repositories)

    updated_repositories = [
        {
            **sample_repositories[0],
            "stargazers_count": 99,
            "description": "Updated description",
        }
    ]

    database.save_repositories(updated_repositories)

    connection = sqlite3.connect(initialized_database)
    cursor = connection.cursor()
    cursor.execute(
        "SELECT stars, description FROM repositories WHERE id = ?",
        (101,)
    )
    result = cursor.fetchone()

    cursor.execute("SELECT COUNT(*) FROM repositories")
    count = cursor.fetchone()[0]
    connection.close()

    assert result == (99, "Updated description")
    assert count == 2


def test_get_all_repositories(
    initialized_database, sample_repositories
):
    database.save_repositories(sample_repositories)

    repositories = database.get_all_repositories()

    assert len(repositories) == 2
    assert repositories[0][0] == 101
    assert repositories[0][1] == "Fetchorama"
    assert repositories[1][1] == "ProjectX"
