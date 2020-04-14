# test:

import PGN_importer as pg

# Number of game to import
num_games = list(range(9, 11))
messages = []
# Play the game.
for game_num in num_games:
    input_game_movs = pg.import_games(game_num)
    try:
        movements = pg.play_game(input_game_movs, 0)
        mov = movements.loc[:, 'pgn_movement']
        output_game_movs = list(mm for mm in mov)
        output_message = "Game " + str(game_num) + " has finished all movements right?: " + \
            str(input_game_movs == output_game_movs)
        messages.append(output_message)
    except:
        output_message = "*** Game " + \
            str(game_num) + " has finished with error"
        messages.append(output_message)
for mess in messages:
    print(mess)
