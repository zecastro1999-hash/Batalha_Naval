Title: Battleship CLI (Python 3.12)

Project Description

This repository hosts a robust implementation of the classic strategy game Battleship, developed using Python 3.12 for the command-line interface. The project was created by José Castro at Escola Secundária João Gonçalves Zarco to demonstrate proficiency in core programming concepts, specifically Object-Oriented Programming and algorithm design. The application simulates the complete game experience directly in the terminal, utilizing ANSI escape codes to render a color-coded grid that visually distinguishes between water, ships, hits, and misses.

The technical architecture of the game is built upon the BatalhaNaval class, which encapsulates the game state, fleet management, and turn-based logic. A significant feature of this project is the implementation of an intelligent CPU opponent. Unlike basic implementations that fire randomly, this artificial intelligence employs a "Hunt and Target" algorithm. When the CPU registers a hit, it transitions from a random search to a targeted mode, systematically investigating adjacent coordinates using a priority stack until the ship is sunk. This logic ensures the computer mimics human strategic thinking.

Furthermore, the software utilizes advanced data structures for optimization. It employs 2D list comprehensions for grid generation and Python Sets to manage the history of fired shots, ensuring O(1) lookup time to prevent duplicate moves. The game also includes comprehensive input validation and exception handling to maintain stability during user interaction, along with cross-platform compatibility for screen clearing on both Windows and Unix-based systems.

How to Run

To execute the game, ensure that Python 3.12 is installed on your machine. You can clone this repository to your local environment and navigate to the project directory via your terminal. Once inside the directory, run the application by executing the command python main.py. The game follows standard naval combat rules on a 10x10 grid, where the objective is to sink the opponent's fleet before they destroy yours.
