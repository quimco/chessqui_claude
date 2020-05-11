# play interface
import numpy as np
import board as br
import classes as cl
import pandas as pd
from play_functions import play
from minimax_framework import minimax
from minimax_framework import minimaxRoot
from minimax_framework import play_move
from minimax_framework import blockPrint
from minimax_framework import enablePrint
from minimax_framework import change_turn
from gui import print_board_ascii
import math
import cProfile
import re
from config import *

# captured_pieces = []
# num_movements = 0
# game_move = 0
# turn = "white"
# brd = br.board()
# brd.squares = np.array([[1, 2, 3, 4, 5, 6, 7, 8], [9, 10, 11, 12, 13, 14, 15, 16], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [
#     0, 0, 0, 0, 0, 0, 0, 0], [17, 18, 19, 20, 21, 22, 23, 24], [25, 26, 27, 28, 29, 30, 31, 32]], dtype=np.int32)
# col_names = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
# d = dict({'K': ['king', 'k'], 'Q': ['queen', 'q'], 'B': [
#     'bishop', 'b'], 'N': ['knight', 'k'], 'R': ['rook', 'r']})
# movements = pd.DataFrame(columns=[
#     "piece", "num_mov", "prev_row", "prev_col", "curr_row", "curr_col", "pgn_movement", "game_num_move"])
# piece_to_promote = ""
# end_game = False
# halt_time = 0
# depth = 2
# all_pieces = []
# promoted_piece = ""
# pgn_mov = "pgn_mov"
# piece = ""
# piece_to_move = []
# best_move = []
# end_game = False

turn = "black"

board_to_show = np.zeros((8, 8), dtype=np.int32)
for i in range(0, 8):
    board_to_show[i, ] = brd.squares[7-i, ]
prev_brd = board_to_show
halt_time = 0
score = 0

while not(end_game):
    turn = change_turn(turn)
    enablePrint()
    man_move = input(" Your turn; Enter movement in PGN format: ")
    blockPrint()
    #man_move = 'e4'
    man_move, captured_pieces, num_movements, game_move, turn, brd, col_names, d, movements, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = play(man_move, halt_time, captured_pieces, num_movements, game_move, turn, brd, col_names, d, movements, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
                                                                                                                                                                                                                                                                                                                                               phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
    enablePrint()
    prev_brd = print_board_ascii(
        prev_brd, brd, halt_time, score)
    blockPrint()
    # machine move:

    # best_piece, best_move, score = minimaxRoot(1, -math.inf, math.inf, True, move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb,
    #                                           bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
    cProfile.run('minimaxRoot(1, -math.inf, math.inf, True, move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb,   bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)', 'restats_depth1_minimaxRoot_square_at')

    enablePrint()

    #turn = change_turn(turn)
    num_movements, movements, is_castling_bool, castling_type, is_a_promotion_bool, promoted_piece, is_enpassant_bool, symbol_to_capture, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = play_move(best_piece, best_move, brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements,
                                                                                                                                                                                                                                                                                                                                                                                                 rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
    enablePrint()
    prev_brd = print_board_ascii(
        prev_brd, brd, halt_time, score)
    blockPrint()
