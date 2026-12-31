# Beginner Python Projects

This repository is a collection of beginner-friendly Python projects for practising programming fundamentals such as input/output, variables, strings, conditionals, loops, functions, lists, randomness, and basic algorithms.

## Featured project: Python Mad Libs

Mad Libs is a word-substitution game. The program asks the player for words (for example, an adjective, place, noun, or verb) without revealing the story first. It inserts the supplied words into a prepared template and prints a funny, unexpected story.

### What changed in the updated version

- Added two different story templates that the player can choose from.
- Added input validation so empty answers and invalid menu choices are handled.
- Split the program into reusable functions for input, story creation, selection, and game flow.
- Added a replay option so multiple stories can be played in one session.
- Added a `main()` entry point so importing the file does not automatically start the game.

### Why these features are useful

| Feature | Why it is used |
| --- | --- |
| Functions | Keep the code organised and reusable. |
| Dictionaries | Store each story's prompts and template together. |
| Loops | Keep asking until valid input is received and allow replay. |
| Input validation | Prevent blank answers and invalid menu selections. |
| f-string / `str.format()` templates | Insert the player's words into the story. |
| Main guard | Makes the file safe to import from another Python file. |

### Run Mad Libs

Python 3.10 or newer is recommended.

```bash
python madlibs.py
```

No third-party packages are required.

## Other projects in this repository

- **Guess the Number:** practise random numbers, loops, and conditional comparisons.
- **Hangman:** practise strings, sets, loops, and user input while guessing a hidden word.
- **Rock Paper Scissors:** practise conditionals and random choices.
- **Tic Tac Toe:** practise game logic and working with a board.
- **Binary Search:** compare an efficient search algorithm with a linear search.
- **Minesweeper:** practise grid-based logic and game state.
- **Sudoku Solver:** explore backtracking and constraint checking.
- **Photo Processing:** experiment with image transformations in Python.
- **Markov Chain Composer:** explore text generation using word-transition probabilities.

Each project is independent. Start with the relevant `.py` file and follow any project-specific instructions in its folder.
