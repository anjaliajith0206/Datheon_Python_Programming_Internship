from flask import Flask, render_template, request, jsonify, session
from pathlib import Path
import random
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

WORD_FILE = Path(__file__).with_name("google-10000-english-no-swears.txt")
MAX_WRONG_GUESSES = 6


def load_words():
    """Load valid words from the supplied text dataset."""
    if not WORD_FILE.exists():
        raise FileNotFoundError(
            "Dataset file not found. Keep google-10000-english-no-swears.txt "
            "in the same folder as app.py."
        )

    with WORD_FILE.open("r", encoding="utf-8") as file:
        words = [
            line.strip().lower()
            for line in file
            if line.strip().isalpha()
            and line.strip().isascii()
            and len(line.strip()) >= 4
        ]

    if not words:
        raise ValueError("No suitable words were found in the dataset.")
    return words


WORDS = load_words()


def game_state():
    """Build the current game state without revealing the hidden word."""
    word = session["secret_word"]
    guessed = session.get("guessed_letters", [])
    wrong = session.get("wrong_guesses", [])

    status = session.get("status", "playing")
    display = [" ".join(letter if letter in guessed else "_" for letter in word)]

    return {
        "display_word": display[0],
        "guessed_letters": guessed,
        "wrong_guesses": wrong,
        "wrong_count": len(wrong),
        "remaining_attempts": MAX_WRONG_GUESSES - len(wrong),
        "max_attempts": MAX_WRONG_GUESSES,
        "status": status,
        "word_length": len(word),
        "secret_word": word if status in ("won", "lost") else None,
        "dataset_size": len(WORDS),
    }


def start_new_game():
    session["secret_word"] = random.choice(WORDS)
    session["guessed_letters"] = []
    session["wrong_guesses"] = []
    session["status"] = "playing"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/new-game", methods=["POST"])
def new_game():
    start_new_game()
    return jsonify(game_state())


@app.route("/api/guess", methods=["POST"])
def guess():
    if "secret_word" not in session:
        start_new_game()

    if session.get("status") != "playing":
        return jsonify({"error": "This game has ended. Start a new game."}), 400

    data = request.get_json(silent=True) or {}
    letter = str(data.get("letter", "")).strip().lower()

    if len(letter) != 1 or not letter.isascii() or not letter.isalpha():
        return jsonify({"error": "Please choose one English letter."}), 400

    guessed = session.get("guessed_letters", [])
    wrong = session.get("wrong_guesses", [])

    if letter in guessed or letter in wrong:
        return jsonify({"error": "You have already guessed that letter."}), 400

    word = session["secret_word"]
    if letter in word:
        guessed.append(letter)
        session["guessed_letters"] = guessed
        if all(char in guessed for char in word):
            session["status"] = "won"
    else:
        wrong.append(letter)
        session["wrong_guesses"] = wrong
        if len(wrong) >= MAX_WRONG_GUESSES:
            session["status"] = "lost"

    session.modified = True
    return jsonify(game_state())


if __name__ == "__main__":
    print(f"Hangman web app is ready. Dataset words loaded: {len(WORDS)}")
    print("Open http://127.0.0.1:5000 in your browser.")
    app.run(debug=True)
