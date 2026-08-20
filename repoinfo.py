import base64
import requests
import json
import argparse
import os
import dotenv

TOKEN = os.getenv("GITHUB_API_TOKEN")

headers = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {TOKEN}",
    "X-GitHub-Api-Version": "2026-03-10",
}

parser = argparse.ArgumentParser(description="RepoInfo parser")

parser.add_argument("repository", type=str, help="Input repository as {OWNER}/{REPOSITORY}. For ex. matveeyka/matveeyka")

args = parser.parse_args()

def get_repository_info(repository):
    url = f"https://api.github.com/repos/{repository}"

    response = requests.get(url, headers=headers)
    lang_url = url + "/languages"
    lang_response = requests.get(lang_url, headers=headers)

    if response.status_code == 200 and lang_response.status_code == 200:
        data = response.json()
        lang_data = lang_response.json()
        print(json.dumps(data, indent=4, sort_keys=True, ensure_ascii=False))
        print(json.dumps(lang_data, indent=4, sort_keys=True, ensure_ascii=False))
        print(type(lang_data))
        print(f"Results for {repository}")
        print(f"Forks: {data["forks"]}  Stars: {data["stargazers_count"]}")
        print(f"Main language: {data["language"]}")
        print("Languages information:")
        analyze_languages(lang_data)
        print("Topics:")
        print(data["topics"])
    else:
        print("something went wrong. try again")

def analyze_languages(lang_json: dict):
    lang_json = dict(sorted(lang_json.items(), key=lambda item: item[1], reverse=True))
    sum_usage = sum(lang_json.values())
    for k,v in lang_json.items():
        print(f"Language: {k}    Usage: {round((v/sum_usage) * 100, 2)}%")
    return
            

if __name__ == "__main__":
    get_repository_info(args.repository)