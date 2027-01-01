import json
import urllib.request
import urllib.parse
import urllib.error


def search_github_repositories(query):
    """Search public GitHub repositories."""

    url = (
        "https://api.github.com/search/repositories?"
        + urllib.parse.urlencode({
            "q": query,
            "sort": "stars",
            "order": "desc",
            "per_page": 5
        })
    )

    request = urllib.request.Request(
        url,
        headers={"Accept": "application/vnd.github+json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))

        repositories = data.get("items", [])

        if not repositories:
            return "No repositories found for this search."

        results = []

        for repo in repositories:
            results.append({
                "name": repo.get("full_name"),
                "description": repo.get("description"),
                "stars": repo.get("stargazers_count"),
                "language": repo.get("language"),
                "url": repo.get("html_url")
            })

        return results

    except urllib.error.HTTPError as e:
        return f"GitHub API error: HTTP {e.code}"

    except urllib.error.URLError as e:
        return f"Network error: {e.reason}"

    except TimeoutError:
        return "GitHub API request timed out."

    except json.JSONDecodeError:
        return "Invalid response received from GitHub API."

    except Exception as e:
        return f"Unexpected error: {str(e)}"
    
if __name__ == "__main__":
    result = search_github_repositories("python")
    print(json.dumps(result, indent=4))
