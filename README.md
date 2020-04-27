# Chess_Programming

First approach to a Chess Engine.

## Main goal:

- Implement a Chess Move Generator and Chess Engine from scratch

## Conditions:

- I can look at any Python and programming resource
- I canot look at any previous chess implementation (this is an intellectual challenge, what's the sense of looking at the solution! :)

## About me:

- I'm a Data Scientist with high exposure to R programming, Machine Learning and Data Analysis
- I am completed biased towards non OOP programming, as I studied C / algorithmics in the University (sooo time ago! :)
- I'm a Chess fan

## Note:
This project is being developed during the COVID-19 pandemia. Basically, is a good way to stay intellectually active, learn new skills, and stay psychologycally strong during the confinement (43 days so far and counting... take care and STAY HOME!)


## Ongoing / Next:

- Evaluation Modul
- Search Modul

## Examples
```python
import PGN_importer as pg

# Number of game to import from Aronian DDBB of all history games:
game_movs = pg.import_games(2)

# Play the game.
seconds_sleep = 2
pg.play_game(game_movs, seconds_sleep)
```