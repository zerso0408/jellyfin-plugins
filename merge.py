"""Joins the manifest.json of every repository in repos.json into this one. Needs `gh`."""
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent


def fetch(repo):
    # Releases update the manifest on main, which need not be the default branch.
    # A repository that cannot be read stops the run: the published manifest then stays as it is.
    answer = subprocess.run(
        ["gh", "api", f"repos/{repo}/contents/manifest.json?ref=main", "-H", "Accept: application/vnd.github.raw"],
        check=True, capture_output=True)
    return json.loads(answer.stdout)


def main():
    repos = json.loads((ROOT / "repos.json").read_text(encoding="utf-8"))
    plugins = [plugin for repo in repos for plugin in fetch(repo)]
    (ROOT / "manifest.json").write_text(
        json.dumps(plugins, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    for plugin in plugins:
        print(plugin["name"], plugin["versions"][0]["version"])


if __name__ == "__main__":
    main()
