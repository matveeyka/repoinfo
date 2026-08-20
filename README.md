# RepoInfo

RepoInfo is a small command-line tool that retrieves and summarizes information
about a GitHub repository using the GitHub REST API.

## Features

- Displays repository metadata returned by GitHub.
- Reports stars, forks, the primary language, and repository topics.
- Calculates the percentage share of each language used in the repository.

## Requirements

- Python 3.9 or newer
- A GitHub personal access token

Install the Python dependencies with:

```bash
python -m pip install requests python-dotenv
```

## Configuration

Set the `GITHUB_API_TOKEN` environment variable before running the tool.

### Windows PowerShell

```powershell
$env:GITHUB_API_TOKEN = "your_github_token"
```

### macOS and Linux

```bash
export GITHUB_API_TOKEN="your_github_token"
```

A token is recommended because authenticated GitHub API requests have higher
rate limits. For public repositories, no additional repository permissions are
required.

## Usage

Pass a repository in `OWNER/REPOSITORY` format:

```bash
python repoinfo.py octocat/Hello-World
```

For example, the output includes:

```text
Results for octocat/Hello-World
Forks: 123  Stars: 456
Main language: Python
Languages information:
Language: Python    Usage: 82.5%
Language: JavaScript    Usage: 17.5%
Topics:
['example', 'github']
```

The tool also prints the raw JSON responses for the repository and languages
endpoints before the summary.

## API Endpoints

RepoInfo uses these GitHub REST API endpoints:

- `GET /repos/{owner}/{repo}`
- `GET /repos/{owner}/{repo}/languages`

## License

This project is available under the [MIT License](LICENSE).
