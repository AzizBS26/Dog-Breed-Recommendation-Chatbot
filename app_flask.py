"""
Flask web interface for the Dog Breed Recommendation Chatbot
"""

import sys
from pathlib import Path
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.utils.logger import setup_logger
from src.utils.config_loader import load_config
from src.utils.data_processor import DataProcessor
from src.utils.breed_mapper import get_breed_image_urls
from src.models.matching_engine import BreedMatchingEngine
from src.models.chatbot import DogBreedChatbot

logger = setup_logger(__name__, "./logs/flask_app.log")

# Initialize Flask app
app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)

# Global variables
config = None
chatbot = None
matching_engine = None


def init_app():
    """Initialize the chatbot application"""
    global config, chatbot, matching_engine
    
    try:
        config = load_config('./config/config.yaml')
        logger.info("✅ Configuration loaded")
        
        processor = DataProcessor()
        
        # Load traits
        traits_path = config.get('data', {}).get('local_traits_path', './data/breed_traits.csv')
        df_traits = processor.load_breed_data_from_file(traits_path)
        
        if df_traits is None:
            traits_url = config.get('data', {}).get('traits_url')
            df_traits = processor.load_breed_data_from_url(traits_url)
        
        if df_traits is None:
            logger.error("Could not load breed traits")
            return False
        
        # Normalize traits
        trait_cols = df_traits.columns[1:].tolist()
        df_traits = processor.normalize_traits(df_traits, trait_cols)
        
        # Initialize engine and chatbot
        matching_engine = BreedMatchingEngine(df_traits)
        chatbot = DogBreedChatbot(matching_engine)
        
        logger.info("✅ Chatbot initialized successfully")
        return True
        
    except Exception as e:
        logger.error(f"Failed to initialize app: {str(e)}")
        return False


@app.route('/', methods=['GET', 'POST'])
def index():
    """Main page - serve HTML interface"""
    return render_template('index.html')


@app.route('/api/', methods=['GET', 'POST'])
def api_info():
    """API information endpoint"""
    return jsonify({
        "message": "Dog Breed Recommendation Chatbot API",
        "endpoints": {
            "web": "GET /",
            "chat": "POST /api/chat",
            "recommend": "POST /api/recommend",
            "preferences": "GET /api/preferences",
            "reset": "POST /api/reset",
            "breeds": "GET /api/breeds"
        }
    })


@app.route('/api/chat', methods=['POST'])
def chat():
    """Chat endpoint"""
    if chatbot is None:
        return jsonify({"error": "Chatbot not initialized"}), 500
    
    try:
        data = request.get_json()
        user_input = data.get('message', '').strip()
        
        if not user_input:
            return jsonify({"error": "Empty message"}), 400
        
        response = chatbot.generate_response(user_input)
        
        return jsonify({
            "response": response,
            "preferences_count": len(chatbot.user_preferences)
        })
        
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/recommend', methods=['POST'])
def recommend():
    """Recommendation endpoint"""
    if chatbot is None:
        return jsonify({"error": "Chatbot not initialized"}), 500
    
    try:
        top_k = request.get_json().get('top_k', 3) if request.is_json else 3
        recommendations = chatbot.get_recommendations(top_k=top_k)
        
        if not recommendations:
            return jsonify({
                "recommendations": [],
                "message": "Please tell me more about your preferences first"
            })
        
        return jsonify({
            "recommendations": [
                {
                    "rank": idx + 1,
                    "breed": breed,
                    "match_percentage": round(score * 100, 1)
                }
                for idx, (breed, score) in enumerate(recommendations)
            ]
        })
        
    except Exception as e:
        logger.error(f"Recommendation error: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/preferences', methods=['GET'])
def get_preferences():
    """Get current preferences"""
    if chatbot is None:
        return jsonify({"error": "Chatbot not initialized"}), 500
    
    try:
        prefs = chatbot.get_preferences_summary()
        return jsonify({"preferences": prefs})
    except Exception as e:
        logger.error(f"Preferences error: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/reset', methods=['POST'])
def reset():
    """Reset preferences"""
    if chatbot is None:
        return jsonify({"error": "Chatbot not initialized"}), 500
    
    try:
        chatbot.reset_preferences()
        return jsonify({"message": "Preferences reset successfully"})
    except Exception as e:
        logger.error(f"Reset error: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/breeds', methods=['GET'])
def get_breeds():
    """Get list of all available breeds"""
    if matching_engine is None:
        return jsonify({"error": "Engine not initialized"}), 500
    
    try:
        breeds = matching_engine.get_all_breeds()
        return jsonify({
            "breeds": breeds,
            "total": len(breeds)
        })
    except Exception as e:
        logger.error(f"Breeds error: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/breed/<breed_name>', methods=['GET'])
def get_breed_details(breed_name):
    """Get details for a specific breed with image URLs from GitHub"""
    if matching_engine is None:
        return jsonify({"error": "Engine not initialized"}), 500
    
    try:
        traits = matching_engine.get_breed_traits(breed_name)
        
        if not traits:
            logger.warning(f"⚠ Breed not found: {breed_name}")
            return jsonify({"error": f"Breed not found: {breed_name}"}), 404
        
        # Use the breed mapper to get correct GitHub folder URLs
        image_urls = get_breed_image_urls(breed_name, num_images=5)
        
        logger.info(f"✓ Generated {len(image_urls)} image URLs for breed '{breed_name}'")
        logger.debug(f"  First URL: {image_urls[0]}")
        
        return jsonify({
            "breed": breed_name,
            "traits": traits,
            "image_urls": image_urls,
            "status": "success"
        })
    except Exception as e:
        error_msg = f"Error retrieving breed details for '{breed_name}': {str(e)}"
        logger.error(f"✗ {error_msg}")
        return jsonify({
            "breed": breed_name,
            "error": str(e),
            "image_urls": [],
            "status": "error"
        }), 200  # Return 200 to not break the frontend


@app.route('/images/<path:filepath>', methods=['GET'])
def serve_image(filepath):
    """Serve dog breed images from local storage"""
    try:
        from flask import send_file
        image_path = f"./dog_breed_data/{filepath}"
        
        import os
        if os.path.exists(image_path):
            return send_file(image_path, mimetype='image/jpeg')
        else:
            return jsonify({"error": "Image not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """404 handler"""
    return jsonify({"error": "Not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """500 handler"""
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    logger.info("🚀 Starting Flask API Server")
    
    if not init_app():
        logger.error("Failed to initialize application")
        sys.exit(1)
    
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
