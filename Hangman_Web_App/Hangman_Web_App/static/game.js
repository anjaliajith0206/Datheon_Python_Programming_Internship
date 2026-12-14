const alphabet = "abcdefghijklmnopqrstuvwxyz".split("");
const keyboard = document.getElementById("keyboard");
const wordDisplay = document.getElementById("word-display");
const attemptsDisplay = document.getElementById("attempts");
const wrongLettersDisplay = document.getElementById("wrong-letters");
const message = document.getElementById("message");
const wordLength = document.getElementById("word-length");
const datasetInfo = document.getElementById("dataset-info");
const newGameButton = document.getElementById("new-game");

let currentState = null;

function buildKeyboard() {
    keyboard.innerHTML = "";
    alphabet.forEach(letter => {
        const button = document.createElement("button");
        button.className = "key";
        button.type = "button";
        button.textContent = letter.toUpperCase();
        button.dataset.letter = letter;
        button.addEventListener("click", () => sendGuess(letter));
        keyboard.appendChild(button);
    });
}

function updateDrawing(wrongCount) {
    const parts = ["head", "body", "arm-left", "arm-right", "leg-left", "leg-right"];
    parts.forEach((part, index) => {
        const element = document.querySelector("." + part);
        element.style.display = index < wrongCount ? "block" : "none";
    });
}

function render(state) {
    currentState = state;
    wordDisplay.textContent = state.display_word;
    attemptsDisplay.textContent = state.remaining_attempts;
    wrongLettersDisplay.textContent = state.wrong_guesses.length
        ? state.wrong_guesses.map(x => x.toUpperCase()).join("  ")
        : "None";
    wordLength.textContent = `${state.word_length} letters`;
    datasetInfo.textContent = `${state.dataset_size.toLocaleString()} words available`;
    updateDrawing(state.wrong_count);

    document.querySelectorAll(".key").forEach(button => {
        const letter = button.dataset.letter;
        const isCorrect = state.guessed_letters.includes(letter);
        const isWrong = state.wrong_guesses.includes(letter);
        button.disabled = isCorrect || isWrong || state.status !== "playing";
        button.classList.toggle("correct", isCorrect);
        button.classList.toggle("wrong", isWrong);
    });

    message.className = "message";
    if (state.status === "won") {
        message.textContent = `🎉 Excellent! You guessed "${state.secret_word.toUpperCase()}".`;
        message.classList.add("good");
    } else if (state.status === "lost") {
        message.textContent = `Game over! The word was "${state.secret_word.toUpperCase()}".`;
        message.classList.add("bad");
    } else if (state.wrong_count > 0) {
        message.textContent = "Not quite! Try another letter.";
        message.classList.add("bad");
    } else {
        message.textContent = "Choose a letter to begin!";
    }
}

async function startNewGame() {
    try {
        newGameButton.disabled = true;
        const response = await fetch("/api/new-game", { method: "POST" });
        const state = await response.json();
        render(state);
    } catch (error) {
        message.textContent = "Could not start the game. Refresh the page and try again.";
        message.className = "message bad";
    } finally {
        newGameButton.disabled = false;
    }
}

async function sendGuess(letter) {
    if (!currentState || currentState.status !== "playing") return;
    try {
        const response = await fetch("/api/guess", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ letter })
        });
        const result = await response.json();
        if (!response.ok) {
            message.textContent = result.error || "Something went wrong.";
            message.className = "message bad";
            return;
        }
        render(result);
    } catch (error) {
        message.textContent = "Could not submit your guess. Please try again.";
        message.className = "message bad";
    }
}

newGameButton.addEventListener("click", startNewGame);
document.addEventListener("keydown", event => {
    const letter = event.key.toLowerCase();
    if (/^[a-z]$/.test(letter)) sendGuess(letter);
});

buildKeyboard();
startNewGame();
