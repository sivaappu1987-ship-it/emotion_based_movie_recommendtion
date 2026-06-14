import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from database.init_db import initialize_database
from models.emotion_detector import EmotionDetector
from services.recommendation_service import RecommendationService
from models.emotion_history import EmotionHistory
from models.analytics import Analytics
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'moodflix-secret-key')

# Initialize database at startup
initialize_database(app.config['DATABASE_PATH'])

emotion_detector = EmotionDetector()
recommendation_service = RecommendationService(app.config['OMDB_API_KEY'])
emotion_history = EmotionHistory(app.config['DATABASE_PATH'])
analytics = Analytics(app.config['DATABASE_PATH'])

suggestions_map = {
    'happy': [
        'Keep smiling with a fun comedy.',
        'Enjoy your mood with upbeat music.',
        'Share your joy with a friend.'
    ],
    'sad': [
        'You seem sad today.',
        'Watch a feel-good movie.',
        'Take a short walk outside.'
    ],
    'angry': [
        'You seem stressed.',
        'Try deep breathing.',
        'Watch a light comedy to relax.'
    ],
    'fear': [
        'Stay calm and breathe slowly.',
        'Choose a motivating drama.',
        'Listen to relaxing music.'
    ],
    'surprise': [
        'Enjoy the unexpected moment.',
        'Try a mystery or thriller.',
        'Explore something new today.'
    ],
    'neutral': [
        'You are in a balanced mood.',
        'Catch a trending hit.',
        'Relax with a popular choice.'
    ]
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/detect')
def detect():
    return render_template('detect.html')

@app.route('/recommendations')
def recommendations():
    emotion = request.args.get('emotion', 'neutral').lower()
    confidence = float(request.args.get('confidence', 0.0))
    advice = suggestions_map.get(emotion, suggestions_map['neutral'])
    movies = recommendation_service.recommend_movies_for_emotion(emotion)
    movie_name = movies[0]['title'] if movies else 'Trending Movie'
    try:
        emotion_history.save_detection(emotion, confidence, movie_name)
    except Exception as exc:
        app.logger.error(f"Database save failed: {exc}")
        flash('Could not save history. Please try again later.', 'warning')
    return render_template('recommendations.html', emotion=emotion, confidence=confidence, movies=movies, advice=advice)

@app.route('/history')
def history():
    emotion = request.args.get('emotion', None)
    date = request.args.get('date', None)
    records = emotion_history.fetch_history(emotion_filter=emotion, date_filter=date)
    return render_template('history.html', records=records, selected_emotion=emotion or '', selected_date=date or '')

@app.route('/analytics')
def analytics_dashboard():
    distribution = analytics.get_emotion_distribution()
    trend = analytics.get_weekly_trend()
    total = analytics.get_total_detections()
    return render_template('analytics.html', distribution=distribution, trend=trend, total=total)

@app.route('/api/detect-frame', methods=['POST'])
def api_detect_frame():
    payload = request.get_json() or {}
    image_data = payload.get('image')
    if not image_data:
        return jsonify({'success': False, 'message': 'No image data received.'}), 400
    try:
        analysis = emotion_detector.analyze_frame(image_data)
        if not analysis:
            return jsonify({'success': False, 'message': 'No face detected yet.'}), 422
        return jsonify({'success': True, 'data': analysis})
    except Exception as exc:
        app.logger.error(f"Detection failed: {exc}")
        return jsonify({'success': False, 'message': 'Emotion detection failed.'}), 500

@app.route('/api/recommendations', methods=['POST'])
def api_recommendations():
    payload = request.get_json() or {}
    emotion = payload.get('emotion', 'neutral').lower()
    confidence = float(payload.get('confidence', 0.0))
    movies = recommendation_service.recommend_movies_for_emotion(emotion)
    advice = suggestions_map.get(emotion, suggestions_map['neutral'])
    try:
        movie_name = movies[0]['title'] if movies else 'Recommended Movie'
        emotion_history.save_detection(emotion, confidence, movie_name)
    except Exception:
        app.logger.exception('Could not save history for recommendation event.')
    return jsonify({'success': True, 'movies': movies, 'advice': advice})

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    app.logger.error(f"Server error: {error}")
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True)
