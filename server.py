"""Flask server for the Emotion Detector application."""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def sent_detector():
    """Analyze the emotion of the given text and return the result."""
    text_to_analyze = request.args.get("textToAnalyze")
    res = emotion_detector(text_to_analyze)

    if res['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    return (f"For the given statement, the system response is "
            f"'anger': {res['anger']}, 'disgust': {res['disgust']}, "
            f"'fear': {res['fear']}, 'joy': {res['joy']} and "
            f"'sadness': {res['sadness']}. "
            f"The dominant emotion is {res['dominant_emotion']}.")


@app.route("/")
def render_index_page():
    """Render the main index page of the application."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    