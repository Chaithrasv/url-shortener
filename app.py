from flask import Flask, redirect, request, jsonify
import string, random
from urllib.parse import urlparse

app = Flask(__name__)

url_store = {}

def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

def is_valid_url(url):
    parsed = urlparse(url)
    return all([parsed.scheme, parsed.netloc])

@app.route('/')
def home():
    return jsonify({"message": "URL Shortener is running!", "status": "healthy"})

@app.route('/shorten', methods=['POST'])
def shorten():
    data = request.get_json(silent=True)
    if not data or 'url' not in data:
        return jsonify({"error": "No URL provided"}), 400

    original_url = data['url']
    if not is_valid_url(original_url):
        return jsonify({"error": "Invalid URL"}), 400

    code = generate_code()
    url_store[code] = original_url
    return jsonify({
        "short_url": f"http://localhost:5000/{code}",
        "code": code
    }), 201

@app.route('/<code>')
def redirect_url(code):
    original = url_store.get(code)
    if not original:
        return jsonify({"error": "URL not found"}), 404
    return redirect(original)

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)