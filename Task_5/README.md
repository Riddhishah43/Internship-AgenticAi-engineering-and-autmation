# Task 5: Connect Agent to a Public API

## Objective
Connect a Gemini-powered AI agent to a free public API and handle errors, timeouts and empty results.

## API Used
**GitHub REST API**

- Provides access to public GitHub repositories.
- No API key is required for basic public repository searches.
- Uses the GitHub repository search endpoint.

## Features
- Search public GitHub repositories by topic or keyword.
- Retrieve repository names, descriptions, star counts, programming languages and URLs.
- Sort results by stars.
- Return up to five repositories.
- Gemini decides when to call the GitHub search function.
- Gemini summarizes the API results in a natural-language response.

## Error Handling
The API function handles:
- HTTP errors.
- Network and connection errors.
- Request timeouts (15 seconds).
- Invalid JSON responses.
- Empty search results.
- Unexpected errors.

## How It Works
1. User enters a request.
2. Gemini understands the request.
3. Gemini decides whether to call the GitHub search tool.
4. Python sends a request to the GitHub API.
5. The API returns repository information.
6. The results are sent back to Gemini.
7. Gemini generates the final response.

## Testing
The agent was tested with:

| Test | Result |
|---|---|
| Search Python repositories | Successful |
| Retrieve repository details | Successful |
| Ask a follow-up question | Successful |
| Search for a nonexistent repository | Empty result handled correctly |
| Simulate a request timeout | Timeout handled correctly |

## How to Run

Run these commands from the main project folder:

```bash
python -m Task_5.tools
```

To start the Gemini agent:

```bash
python -m Task_5.main
```

Enter a GitHub repository search request when prompted.

## Files
- `main.py` – Gemini agent and function calling.
- `tools.py` – GitHub API integration and error handling.
- `README.md` – Task documentation.

## Conclusion
Successfully connected a Gemini-powered AI agent to the GitHub REST API. The agent can search public repositories, retrieve useful information, and summarize results. Error handling was implemented for API failures, network issues, timeouts, invalid responses and empty search results.