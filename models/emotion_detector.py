"""
emotion_detector.py
-------------------
Server-side emotion detection (fallback only).
Primary detection is handled client-side via face-api.js in the browser,
which is faster and more accurate with no Python ML dependencies needed.

This module is kept for potential future server-side use.
"""

import base64
import cv2
import numpy as np
from PIL import Image
import io

# Try to load DeepFace — optional heavy dependency
try:
    from deepface import DeepFace
    DEEPFACE_AVAILABLE = True
except Exception:
    DeepFace = None
    DEEPFACE_AVAILABLE = False

EMOTION_MAP = {
    'happy':    'happy',
    'sad':      'sad',
    'angry':    'angry',
    'fear':     'fear',
    'fearful':  'fear',
    'surprise': 'surprise',
    'surprised':'surprise',
    'neutral':  'neutral',
    'disgusted':'angry',
    'disgust':  'angry',
}

FACE_CASCADE = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)


class EmotionDetector:
    def __init__(self):
        self.available_emotions = ['happy', 'sad', 'angry', 'fear', 'surprise', 'neutral']

    def _decode_image(self, image_data: str):
        """Decode a base64 data-URL into a BGR numpy array."""
        _, encoded = image_data.split(',', 1)
        image_bytes = base64.b64decode(encoded)
        image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        return cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

    def analyze_frame(self, image_data: str) -> dict:
        """Analyze a single frame and return emotion, confidence, and bounding box."""
        frame = self._decode_image(image_data)
        rgb   = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # ── Try DeepFace if available ──────────────────────────────────────
        if DEEPFACE_AVAILABLE:
            try:
                results = DeepFace.analyze(
                    rgb,
                    actions=['emotion'],
                    enforce_detection=False,
                    silent=True
                )
                r = results[0] if isinstance(results, list) else results
                if r and 'emotion' in r:
                    emotions = r['emotion']
                    dominant = (r.get('dominant_emotion') or max(emotions, key=emotions.get)).lower()
                    emotion  = EMOTION_MAP.get(dominant, 'neutral')
                    confidence = float(emotions.get(dominant, 0.0))
                    region = r.get('region') or {}
                    box = {
                        'x': int(region.get('x', 0)),
                        'y': int(region.get('y', 0)),
                        'w': int(region.get('w', frame.shape[1])),
                        'h': int(region.get('h', frame.shape[0])),
                    }
                    return {'emotion': emotion, 'confidence': round(confidence, 2), 'box': box}
            except Exception:
                pass

        # ── Haar Cascade face detection fallback ──────────────────────────
        return self._cascade_fallback(frame)

    def _cascade_fallback(self, frame) -> dict:
        """
        Detect face with Haar Cascade. Returns neutral with the face region.
        Confidence is intentionally low to signal the client to use its own result.
        """
        gray  = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = FACE_CASCADE.detectMultiScale(
            gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60)
        )

        if len(faces):
            x, y, w, h = max(faces, key=lambda r: r[2] * r[3])
            box = {'x': int(x), 'y': int(y), 'w': int(w), 'h': int(h)}
        else:
            h_img, w_img = gray.shape[:2]
            box = {'x': 0, 'y': 0, 'w': w_img, 'h': h_img}

        return {
            'emotion':    'neutral',
            'confidence': 30.0,   # low — signals uncertainty
            'box':        box,
        }
