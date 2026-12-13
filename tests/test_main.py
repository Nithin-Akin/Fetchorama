import pytest
from main import parse_github_url


@pytest.mark.parametrize("url, expected", [
    ("https://github.com/Nithin-Akin", "Nithin-Akin"),
    ("https://github.com:443/Nithin-Akin", "Nithin-Akin"),
    ("http://github.com/Nithin-Akin", None),
    ("https://github.com:8080/Nithin-Akin", None),
    ("https://github.com/Nithin-Akin?tab=repositories", None),
    ("https://github.com/Nithin-Akin#projects", None),
    ("https://github.com/", None),
    ("https://github.com/Nithin-Akin/Fetchorama", None),
])
def test_parse_github_url(url, expected):
    if expected is None:
        with pytest.raises(ValueError):
            parse_github_url(url)
    else:
        assert parse_github_url(url) == expected