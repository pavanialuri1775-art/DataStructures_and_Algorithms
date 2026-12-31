
from flask import Flask, request, jsonify
import requests 

app = Flask(__name__)
#external api
API_URL = "https://jsonplaceholder.typicode.com/posts"
#get request -fetch all posts
# @app.route('/posts', methods=['GET'])
def get_posts():
    response = requests.get(API_URL)
    return jsonify(response.json()), response.status_code
#fetch a single post
@app.route('/posts/<int:post_id>', methods=['GET'])
def get_single_post(post_id):
    response = requests.get(f"{API_URL}/{post_id}")
    return jsonify(response.json()), response.status_code

# 6. POST REQUEST - Create a new post
@app.route('/posts', methods=['POST'])
def create_post():
    data = request.get_json()
    if not data:
        return jsonify({
            "error": "JSON data is required"
        }), 400

    response = requests.post(API_URL, json=data)

    return jsonify(response.json()), response.status_code


# 7. Run the Flask application
if __name__ == '__main__':
    app.run(debug=True)

