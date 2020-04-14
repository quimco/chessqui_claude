# Chess_Programming

First approach to a Chess Move Generator with the purpose of learning Python and OOP programming.

## Main goals:

- Learn Python and OOP
- Implement a Chess Move Generator from scratch

## Conditions:

- I can look at any Python and programming resource
- I canot look at any previous chess implementation (this is an intellectual challenge, what's the sense of looking at the solution! :)

## About me:

- I'm a Data Scientist with high exposure to R programming, Machine Learning and Data Analysis
- I am completed biased towards non OOP programming, as I studied C / algorithmics in the University (sooo time ago! :)
- I have very little / no experience with Python
- I'm a Chess fan

## Note:
This project is being developed during the COVID-19 pandemia. Basically, is a good way to stay intellectually active, learn new skills, and stay psychologycally strong during the confinement (31 days so far and counting... take care and STAY HOME!)


## Ongoing / Next:
- Create tests to check all possibilites /look for bugs thanks to PGN importer to run existing games.
- Improve GUI
- FEN notation

## Examples
```python
import PGN_importer as pg

# Number of game to import from Aronian DDBB of all history games:
game_movs = pg.import_games(2)

# PLay the game.
pg.play_game(game_movs, 1)
```