"""
PunLink - Main Flask Application
The URL shortener that makes URLs funnier (or longer)
"""
from flask import Flask, request, redirect, render_template, jsonify, url_for
from pun_generator import PunGenerator
from url_lengthener import URLLengthener
from models import Database
import os

app = Flask(__name__, template_folder='../templates', static_folder='../static')
db = Database()


@app.route('/')
def index():
    """Main page with URL shortener/lengthener form"""
    return render_template('index.html')


@app.route('/shorten', methods=['POST'])
def shorten_url():
    """
    Create a punny short URL

    Expects JSON: {"url": "https://example.com", "category": "optional"}
    Returns: {"slug": "taco-bout-it", "short_url": "http://localhost:5000/taco-bout-it"}
    """
    data = request.get_json()

    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400

    original_url = data['url']
    category = data.get('category')  # Optional: food, tech, dad, general

    # Add http:// if not present
    if not original_url.startswith(('http://', 'https://')):
        original_url = 'https://' + original_url

    # Generate unique pun
    existing_slugs = db.get_all_slugs()
    slug = PunGenerator.generate_unique_pun(existing_slugs, original_url)

    # Save to database
    if db.add_url(slug, original_url, url_type='pun'):
        short_url = request.host_url + slug
        return jsonify({
            'slug': slug,
            'short_url': short_url,
            'original_url': original_url,
            'type': 'pun'
        })
    else:
        return jsonify({'error': 'Failed to create short URL'}), 500


@app.route('/lengthen', methods=['POST'])
def lengthen_url():
    """
    Create an absurdly long URL

    Expects JSON: {"url": "https://example.com", "super_long": false}
    Returns: {"slug": "...", "long_url": "..."}
    """
    data = request.get_json()

    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400

    original_url = data['url']
    super_long = data.get('super_long', False)

    # Add http:// if not present
    if not original_url.startswith(('http://', 'https://')):
        original_url = 'https://' + original_url

    # Generate long URL
    if super_long:
        slug = URLLengthener.generate_super_long_url()
    else:
        slug = URLLengthener.generate_long_url()

    # Make sure it's unique
    existing_slugs = db.get_all_slugs()
    counter = 1
    original_slug = slug
    while slug in existing_slugs:
        slug = f"{original_slug}-{counter}"
        counter += 1

    # Save to database
    url_type = 'super_long' if super_long else 'long'
    if db.add_url(slug, original_url, url_type=url_type):
        long_url = request.host_url + slug
        return jsonify({
            'slug': slug,
            'long_url': long_url,
            'original_url': original_url,
            'type': url_type
        })
    else:
        return jsonify({'error': 'Failed to create long URL'}), 500


@app.route('/surprise', methods=['POST'])
def surprise_me():
    """
    Surprise me! Random between short pun, long, or super long

    Expects JSON: {"url": "https://example.com"}
    Returns: {"slug": "...", "url": "...", "type": "..."}
    """
    data = request.get_json()

    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400

    original_url = data['url']

    # Add http:// if not present
    if not original_url.startswith(('http://', 'https://')):
        original_url = 'https://' + original_url

    import random
    choice = random.random()

    existing_slugs = db.get_all_slugs()

    if choice < 0.5:
        # Punny short URL
        slug = PunGenerator.generate_unique_pun(existing_slugs, original_url)
        url_type = 'pun'
    else:
        # Long or super long
        slug = URLLengthener.surprise_me()
        url_type = 'surprise_long'

        # Make unique
        counter = 1
        original_slug = slug
        while slug in existing_slugs:
            slug = f"{original_slug}-{counter}"
            counter += 1

    # Save to database
    if db.add_url(slug, original_url, url_type=url_type):
        result_url = request.host_url + slug
        return jsonify({
            'slug': slug,
            'url': result_url,
            'original_url': original_url,
            'type': url_type
        })
    else:
        return jsonify({'error': 'Failed to create URL'}), 500


@app.route('/stats')
def stats():
    """Show statistics page"""
    stats_data = db.get_stats()
    return render_template('stats.html', stats=stats_data)


@app.route('/api/stats')
def api_stats():
    """Get stats as JSON"""
    return jsonify(db.get_stats())


@app.route('/<path:slug>')
def redirect_to_url(slug):
    """
    Redirect short/long URL to original

    Args:
        slug: The slug (can include slashes for long URLs)
    """
    original_url = db.get_url(slug)

    if original_url:
        return redirect(original_url)
    else:
        return render_template('404.html', slug=slug), 404


if __name__ == '__main__':
    # Run the Flask app
    app.run(host='0.0.0.0', port=5000, debug=True)
