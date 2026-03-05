# Hangman Game (Python + Pygame)

## Overview

This project is a graphical implementation of the classic **Hangman word guessing game** developed using **Python and the Pygame library**. The game provides an interactive full-screen interface where players guess letters to identify a hidden word before the hangman drawing is completed.

The application demonstrates concepts such as **event-driven programming, graphical user interface design, game logic implementation, and user interaction handling** using Python.

---

## Features

* Full-screen graphical interface built with Pygame
* Interactive alphabet buttons for letter selection
* Three difficulty levels: Easy, Medium, and Hard
* Word hints to assist players
* Dynamic hangman drawing based on incorrect guesses
* Win and Game Over screens
* Restart and Quit options after game completion
* Background image integration for improved visual design

---

## Gameplay Description

1. The game starts with a **home screen** where the player can start the game.
2. The player selects a **difficulty level**.
3. A word is randomly selected from a predefined dataset.
4. A hint related to the word is displayed at the top of the screen.
5. The player guesses letters by clicking on the alphabet buttons.
6. If the guessed letter exists in the word, it is revealed in the correct positions.
7. If the guess is incorrect, a part of the hangman figure is drawn.
8. The game ends when:

   * The player correctly guesses the entire word, or
   * The maximum number of wrong guesses is reached.

---

## Difficulty Levels

| Difficulty | Maximum Wrong Guesses |
| ---------- | --------------------- |
| Easy       | 8                     |
| Medium     | 7                     |
| Hard       | 6                     |

Higher difficulty levels reduce the number of incorrect guesses allowed, making the game more challenging.

---

## Technologies Used

* **Python**
* **Pygame Library**
* Object-oriented and event-driven programming concepts
* Randomized word selection
* Graphical rendering using Pygame drawing functions

---

## Project Structure

```
hangman-game/
│
├── hangman.py
│   Main source code for the Hangman game
│
├── hang.jpg
│   Background image used in the game interface
│
└── README.md
    Project documentation
```

---

## Installation and Requirements

### Prerequisites

Ensure that **Python 3.x** is installed on your system.

### Install Required Library

Install the Pygame library using pip:

```
pip install pygame
```

---

## Running the Application

1. Clone the repository

```
git clone https://github.com/your-username/hangman-game.git
```

2. Navigate to the project directory

```
cd hangman-game
```

3. Run the program

```
python hangman.py

## Concepts Demonstrated

This project demonstrates the following technical concepts:

* Graphical user interface development using Pygame
* Event handling with mouse and keyboard input
* Game state management
* Dynamic rendering of graphical objects
* Conditional logic for game progression
* Random word selection and hint system
  
## Possible Future Enhancements

Potential improvements for this project include:

* Adding sound effects and background music
* Expanding the word database
* Implementing a score tracking system
* Adding a timer-based challenge mode
* Introducing multiplayer functionality
* Improving animations and visual effects

Author

Deepthi Busse
Student focused on learning **Data Science, Python programming, and software development through practical projects**.
