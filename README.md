# Flashcards App

A simple flashcards application built in Python for CS50P Final Project.
The program allows users to practice with questions and answers, track their score, and manage cards stored in a JSON file.

---

## 📂 Project Files
- `flashcards_app.py` — main application script
- `cards.json` — database of cards (question/answer pairs)
- `tests/` — contains unit tests for input/output
- `demo/demo.mp4` — demo video (3–5 minutes)

---

## ⚙️ Requirements
- Python 3.x
- No external libraries are required (only Python standard library).
  *(Optional: if you install `pytest` for testing, list it in `requirements.txt`)*

---

## ▶️ How to Run

### 1. Run the quiz with all cards
```bash
python flashcards_app.py
```


### 2. Run a random quiz with 5 questions
```bash
python flashcards_app.py --random --num 5
```
### 3. Add a new card
```bash
python flashcards_app.py --add
```
### 4. Run Tests
```bash
pip install pytest
pytest -q
```
## 🎥 Demo Video

Watch the demo here:
- YouTube (Unlisted): https://youtu.be/xxs3WKTY094