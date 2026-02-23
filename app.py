from flask import Flask, jsonify
import requests

app = Flask(__name__)

GITHUB_HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28"
}

@app.route('/<username>', methods=['GET'])
def get_gists(username):
    url = f"https://api.github.com/users/{username}/gists"
    response = requests.get(url, headers=GITHUB_HEADERS)

    if response.status_code != 200:
        return jsonify({"error": "User not found"}), 404

    gists = response.json()

    result = []
    for gist in gists:
        result.append({
            "id": gist["id"],
            "description": gist["description"],
            "html_url": gist["html_url"]
        })

    return jsonify(result), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
