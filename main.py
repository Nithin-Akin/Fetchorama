import requests
from urllib.parse import urlparse
from database import create_table, get_all_repositories, save_repositories


def fetch_user_repositories(url, max_pages):
    username = parse_github_url(url)
    collection = []

    for page in range(1, max_pages + 1):
        api_url = f"https://api.github.com/users/{username}/repos?per_page=5&page={page}"

        for attempt in range(3):
            try:
                response = requests.get(api_url, timeout=10)
                response.raise_for_status()
                break # Request succeeded. Stop retrying.

            except requests.RequestException as e:
                print(f"Attempt {attempt + 1} failed for page {page}: {e}")

        else:
            print(f"Skipping page {page} after 3 failed attempts.")# All three attempts failed.
            continue

        # Reached only if a request succeeded.
        collection.extend(response.json())

    return collection


def parse_github_url(url):
    parsed_url = urlparse(url)

    # just basic security 
    if parsed_url.scheme != 'https':
        raise ValueError("Invalid URL scheme. Only HTTPS is allowed.")
    
    #parse means to break down the URL into its components (scheme, hostname, path, etc.) for easier analysis and validation.
    if parsed_url.hostname != 'github.com':
        raise ValueError("Invalid GitHub URL")

    #username and password should not be included in the URL for security reasons. If they are present, raise an error.
    try :
        if parsed_url.username or parsed_url.password or parsed_url.port not in (443, None):
            raise ValueError("Invalid GitHub URL: Username, password, or non-standard port is not allowed")
    except ValueError:
        raise ValueError("Invalid GitHub URL: Username, password, or non-standard port is not allowed")

    #query = the part of the URL that comes after the '?' character. It is used to pass additional parameters to the server. In this case, we don't want any query parameters in the GitHub URL, so we check if there are any and raise an error if they are present.
    if parsed_url.query:
        raise ValueError("Invalid GitHub URL: Query parameters are not allowed")

    #fragment = the part of the URL that comes after the '#' character. It is used to specify a specific section of a webpage. In this case, we don't want any fragments in the GitHub URL, so we check if there are any and raise an error if they are present.
    if parsed_url.fragment:
        raise ValueError("Invalid GitHub URL: Fragments are not allowed")

    #path component of the URL contains the user and repository information. We need to extract the user part from the path.
    path_parts = parsed_url.path.strip('/')
    if not path_parts:
        raise ValueError("Invalid GitHub URL: No user or repository specified")

    #if there are more than one segment in the path, it means it's not a valid GitHub profile URL
    segments = path_parts.split('/')
    if len(segments) != 1:
        raise ValueError("Invalid GitHub profile URL")

    return segments[0]


if __name__ == "__main__":
    create_table()

    repositories = fetch_user_repositories(
        "https://github.com/Nithin-Akin", 3
    )

    save_repositories(repositories)

    stored_repositories = get_all_repositories()

    for repo in stored_repositories:
        print(repo)

    print("Total stored repositories:", len(stored_repositories))


