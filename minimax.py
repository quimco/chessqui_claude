from functools import lru_cache
import cProfile
import re
import evaluation as ev
import numpy as np
import board as br
import pandas as pd
import classes as cl
import pieces_movement_functions as pm
import math
import sys
import os
import itertools
from os import system
from time import sleep
from copy import copy
from copy import deepcopy
### inti vars #################################################################
captured_pieces = []
num_movements = 0
game_move = 0
turn = "white"
brd = br.board()

# brd.squares = np.array([[0, 0, 0, 0, 5, 0, 0, 0, ], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [
#                       0, 0, 0, 0, 0, 0, 0, 0], [0, 6, 0, 0, 0, 0, 0, 0], [26, 0, 27, 0, 0, 0, 0, 0], [25, 0, 0, 0, 29, 0, 0, 0]], dtype=np.int32)

brd.squares = np.array([[0, 0, 0, 0, 5, 0, 0, 0, ], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [
    0, 0, 0, 0, 0, 0, 0, 0], [0, 6, 0, 0, 0, 0, 0, 0], [26, 0, 27, 0, 0, 0, 0, 0], [25, 0, 0, 0, 29, 0, 0, 0]], dtype=np.int8)

# brd.squares = np.array([[1, 2, 3, 4, 5, 6, 7, 8], [9, 10, 11, 12, 13, 14, 15, 16], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [
#     0, 0, 0, 0, 0, 0, 0, 0], [17, 18, 19, 20, 21, 22, 23, 24], [25, 26, 27, 28, 29, 30, 31, 32]], dtype=np.int32)


initial_board = deepcopy(brd)
col_names = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
d = dict({'K': ['king', 'k'], 'Q': ['queen', 'q'], 'B': [
    'bishop', 'b'], 'N': ['knight', 'k'], 'R': ['rook', 'r']})
movements = pd.DataFrame(columns=[
    "piece", "num_mov", "prev_row", "prev_col", "curr_row", "curr_col", "pgn_movement", "game_num_move"])
piece_to_promote = ""

# rqw = cl.rook("rook_queen_white", pm.get_position(1, brd),
#               pm.get_position(1, brd), "Active", "white", 1)
# kqw = cl.knight("knight_queen_white", pm.get_position(2, brd),
#                 pm.get_position(2, brd), "Active", "white", 2)
# bqw = cl.bishop("bishop_queen_white", pm.get_position(3, brd),
#                 pm.get_position(3, brd), "Active", "white", 3)
# qw = cl.queen("queen_white", pm.get_position(4, brd),
#               pm.get_position(4, brd), "Active", "white", 4)
# kw = cl.king_white("king_white", pm.get_position(5, brd),
#                    pm.get_position(5, brd), "Active", "white", 5)
# bkw = cl.bishop("bishop_king_white", pm.get_position(6, brd),
#                 pm.get_position(6, brd), "Active", "white", 6)
# kkw = cl.knight("knight_king_white", pm.get_position(7, brd),
#                 pm.get_position(7, brd), "Active", "white", 7)
# rkw = cl.rook("rook_king_white", pm.get_position(8, brd),
#               pm.get_position(8, brd), "Active", "white", 8)

# paw = cl.pawn("pawn_a_white", pm.get_position(9, brd),
#               pm.get_position(9, brd), "Active", "white", 9)
# pbw = cl.pawn("pawn_b_white", pm.get_position(10, brd),
#               pm.get_position(10, brd), "Active", "white", 10)
# pcw = cl.pawn("pawn_c_white", pm.get_position(11, brd),
#               pm.get_position(11, brd), "Active", "white", 11)
# pdw = cl.pawn("pawn_d_white", pm.get_position(12, brd),
#               pm.get_position(12, brd), "Active", "white", 12)
# pew = cl.pawn("pawn_e_white", pm.get_position(13, brd),
#               pm.get_position(13, brd), "Active", "white", 13)
# pfw = cl.pawn("pawn_f_white", pm.get_position(14, brd),
#               pm.get_position(14, brd), "Active", "white", 14)
# pgw = cl.pawn("pawn_g_white", pm.get_position(15, brd),
#               pm.get_position(15, brd), "Active", "white", 15)
# phw = cl.pawn("pawn_h_white", pm.get_position(16, brd),
#               pm.get_position(16, brd), "Active", "white", 16)

# rqb = cl.rook("rook_queen_black", pm.get_position(25, brd),
#               pm.get_position(25, brd), "Active", "black", 25)
# kqb = cl.knight("knight_queen_black", pm.get_position(26, brd),
#                 pm.get_position(26, brd), "Active", "black", 26)
# bqb = cl.bishop("bishop_queen_black", pm.get_position(27, brd),
#                 pm.get_position(27, brd), "Active", "black", 27)
# qb = cl.queen("queen_black", pm.get_position(28, brd),
#               pm.get_position(28, brd), "Active", "black", 28)
# kb = cl.king_black("king_black", pm.get_position(29, brd),
#                    pm.get_position(29, brd), "Active", "black", 29)
# bkb = cl.bishop("bishop_king_black", pm.get_position(30, brd),
#                 pm.get_position(30, brd), "Active", "black", 30)
# kkb = cl.knight("knight_king_black", pm.get_position(31, brd),
#                 pm.get_position(31, brd), "Active", "black", 31)
# rkb = cl.rook("rook_king_black", pm.get_position(32, brd),
#               pm.get_position(32, brd), "Active", "black", 32)

# pab = cl.pawn("pawn_a_black", pm.get_position(17, brd),
#               pm.get_position(17, brd), "Active", "black", 17)
# pbb = cl.pawn("pawn_b_black", pm.get_position(18, brd),
#               pm.get_position(18, brd), "Active", "black", 18)
# pcb = cl.pawn("pawn_c_black", pm.get_position(19, brd),
#               pm.get_position(19, brd), "Active", "black", 19)
# pdb = cl.pawn("pawn_d_black", pm.get_position(20, brd),
#               pm.get_position(20, brd), "Active", "black", 20)
# peb = cl.pawn("pawn_e_black", pm.get_position(21, brd),
#               pm.get_position(21, brd), "Active", "black", 21)
# pfb = cl.pawn("pawn_f_black", pm.get_position(22, brd),
#               pm.get_position(22, brd), "Active", "black", 22)
# pgb = cl.pawn("pawn_g_black", pm.get_position(23, brd),
#               pm.get_position(23, brd), "Active", "black", 23)
# phb = cl.pawn("pawn_h_black", pm.get_position(24, brd),
#               pm.get_position(24, brd), "Active", "black", 24)

# qwa = cl.queen("queen_white_a", [7, 0], [7, 0], "Inactive", "white", 409)
# qwb = cl.queen("queen_white_b", [7, 1], [7, 1], "Inactive", "white", 410)
# qwc = cl.queen("queen_white_c", [7, 2], [7, 2], "Inactive", "white", 411)
# qwd = cl.queen("queen_white_d", [7, 3], [7, 3], "Inactive", "white", 412)
# qwe = cl.queen("queen_white_e", [7, 4], [7, 4], "Inactive", "white", 413)
# qwf = cl.queen("queen_white_f", [7, 5], [7, 5], "Inactive", "white", 414)
# qwg = cl.queen("queen_white_g", [7, 6], [7, 6], "Inactive", "white", 415)
# qwh = cl.queen("queen_white_h", [7, 7], [7, 7], "Inactive", "white", 416)

# qba = cl.queen("queen_black_a", [0, 0], [0, 0], "Inactive", "black", 717)
# qbb = cl.queen("queen_black_b", [0, 1], [0, 1], "Inactive", "black", 718)
# qbc = cl.queen("queen_black_c", [0, 2], [0, 2], "Inactive", "black", 719)
# qbd = cl.queen("queen_black_d", [0, 3], [0, 3], "Inactive", "black", 720)
# qbe = cl.queen("queen_black_e", [0, 4], [0, 4], "Inactive", "black", 721)
# qbf = cl.queen("queen_black_f", [0, 5], [0, 5], "Inactive", "black", 722)
# qbg = cl.queen("queen_black_g", [0, 6], [0, 6], "Inactive", "black", 723)
# qbh = cl.queen("queen_black_h", [0, 7], [0, 7], "Inactive", "black", 724)

rqw = cl.rook("rook_queen_white", [0, 0], [0, 0], "Active", "white", 1)
kqw = cl.knight("knight_queen_white", [0, 1], [0, 1], "Active", "white", 2)
bqw = cl.bishop("bishop_queen_white", [0, 2], [0, 2], "Active", "white", 3)
qw = cl.queen("queen_white", [0, 3], [0, 3], "Active", "white", 4)
kw = cl.king_white("king_white", [0, 4], [0, 4], "Active", "white", 5)

#bkw = cl.bishop("bishop_king_white", [0, 5], [0, 5], "Active", "white", 6)
bkw = cl.bishop("bishop_king_white", [5, 1], [5, 1], "Active", "white", 6)

kkw = cl.knight("knight_king_white", [0, 6], [0, 6], "Active", "white", 7)
rkw = cl.rook("rook_king_white", [0, 7], [0, 7], "Active", "white", 8)

paw = cl.pawn("pawn_a_white", [1, 0], [1, 0], "Active", "white", 9)
pbw = cl.pawn("pawn_b_white", [1, 1], [1, 1], "Active", "white", 10)
pcw = cl.pawn("pawn_c_white", [1, 2], [1, 2], "Active", "white", 11)
pdw = cl.pawn("pawn_d_white", [1, 2], [1, 2], "Active", "white", 12)
pew = cl.pawn("pawn_e_white", [1, 4], [1, 4], "Active", "white", 13)
pfw = cl.pawn("pawn_f_white", [1, 5], [1, 5], "Active", "white", 14)
pgw = cl.pawn("pawn_g_white", [1, 6], [1, 6], "Active", "white", 15)
phw = cl.pawn("pawn_h_white", [1, 7], [1, 7], "Active", "white", 16)

rqb = cl.rook("rook_queen_black", [7, 0], [7, 0], "Active", "black", 25)
# kqb = cl.knight("knight_queen_black", [7, 1], [
#                 7, 1], "Active", "black", 26)
kqb = cl.knight("knight_queen_black", [6, 0], [
                6, 0], "Active", "black", 26)

# bqb = cl.bishop("bishop_queen_black", [7, 2], [
#                7, 2], "Active", "black", 27)
bqb = cl.bishop("bishop_queen_black", [6, 2], [
                6, 2], "Active", "black", 27)

qb = cl.queen("queen_black", [7, 3], [7, 3], "Active", "black", 28)
kb = cl.king_black("king_black", [7, 4], [7, 4], "Active", "black", 29)
bkb = cl.bishop("bishop_king_black", [7, 5], [7, 5], "Active", "black", 30)
kkb = cl.knight("knight_king_black", [7, 6], [7, 6], "Active", "black", 31)
rkb = cl.rook("rook_king_black", [7, 7], [7, 7], "Active", "black", 32)

pab = cl.pawn("pawn_a_black", [6, 0], [6, 0], "Active", "black", 17)
pbb = cl.pawn("pawn_b_black", [6, 1], [6, 1], "Active", "black", 18)
pcb = cl.pawn("pawn_c_black", [6, 2], [6, 2], "Active", "black", 19)
pdb = cl.pawn("pawn_d_black", [6, 3], [6, 3], "Active", "black", 20)
peb = cl.pawn("pawn_e_black", [6, 4], [6, 4], "Active", "black", 21)
pfb = cl.pawn("pawn_f_black", [6, 5], [6, 5], "Active", "black", 22)
pgb = cl.pawn("pawn_g_black", [6, 6], [6, 6], "Active", "black", 23)
phb = cl.pawn("pawn_h_black", [6, 7], [6, 7], "Active", "black", 24)

qwa = cl.queen("queen_white_a", [7, 0], [7, 0], "Inactive", "white", 409)
qwb = cl.queen("queen_white_b", [7, 1], [7, 1], "Inactive", "white", 410)
qwc = cl.queen("queen_white_c", [7, 2], [7, 2], "Inactive", "white", 411)
qwd = cl.queen("queen_white_d", [7, 3], [7, 3], "Inactive", "white", 412)
qwe = cl.queen("queen_white_e", [7, 4], [7, 4], "Inactive", "white", 413)
qwf = cl.queen("queen_white_f", [7, 5], [7, 5], "Inactive", "white", 414)
qwg = cl.queen("queen_white_g", [7, 6], [7, 6], "Inactive", "white", 415)
qwh = cl.queen("queen_white_h", [7, 7], [7, 7], "Inactive", "white", 416)

qba = cl.queen("queen_black_a", [0, 0], [0, 0], "Inactive", "black", 717)
qbb = cl.queen("queen_black_b", [0, 1], [0, 1], "Inactive", "black", 718)
qbc = cl.queen("queen_black_c", [0, 2], [0, 2], "Inactive", "black", 719)
qbd = cl.queen("queen_black_d", [0, 3], [0, 3], "Inactive", "black", 720)
qbe = cl.queen("queen_black_e", [0, 4], [0, 4], "Inactive", "black", 721)
qbf = cl.queen("queen_black_f", [0, 5], [0, 5], "Inactive", "black", 722)
qbg = cl.queen("queen_black_g", [0, 6], [0, 6], "Inactive", "black", 723)
qbh = cl.queen("queen_black_h", [0, 7], [0, 7], "Inactive", "black", 724)
end_game = False
halt_time = 0
depth = 2
all_pieces = []
promoted_piece = ""
pgn_mov = "pgn_mov"
piece = ""
piece_to_move = []
best_move = []
move = ""
piece = ""
############################################################################


def blockPrint():
    sys.stdout = open(os.devnull, 'w')


def enablePrint():
    sys.stdout = sys.__stdout__


def change_turn(turn):
    if turn == 'white':
        turn = 'black'
    else:
        turn = 'white'
    return turn


def calculate_all_possible_moves(turn, movements, num_movements, brd, game_move, is_enpassant_bool, castling_type, is_castling_bool, is_a_promotion_bool, promoted_piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
                                 phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh):
    all_pos = [[0, 0], [0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7],
               [1, 0], [1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [1, 6], [1, 7],
               [2, 0], [2, 1], [2, 2], [2, 3], [2, 4], [2, 5], [2, 6], [2, 7],
               [3, 0], [3, 1], [3, 2], [3, 3], [3, 4], [3, 5], [3, 6], [3, 7],
               [4, 0], [4, 1], [4, 2], [4, 3], [4, 4], [4, 5], [4, 6], [4, 7],
               [5, 0], [5, 1], [5, 2], [5, 3], [5, 4], [5, 5], [5, 6], [5, 7],
               [6, 0], [6, 1], [6, 2], [6, 3], [6, 4], [6, 5], [6, 6], [6, 7],
               [7, 0], [7, 1], [7, 2], [7, 3], [7, 4], [7, 5], [7, 6], [7, 7]]

    pieces_flatten = brd.squares.flatten()
    available_pos_white = []
    available_piece_white = []
    available_pos_black = []
    available_piece_black = []

    if turn == 'white':
        aa_w = pieces_flatten[(
            pieces_flatten >= 1) & (pieces_flatten <= 16)]
        bb_w = pieces_flatten[(
            pieces_flatten >= 409) & (pieces_flatten <= 616)]
        pieces_attacking_white = np.concatenate((aa_w, bb_w), axis=None)
        pieces_names_white = pm.convert_symbol_to_varnames(
            pieces_attacking_white)
        for piece in pieces_names_white:
            for mov in all_pos:
                if vars()[piece].new_position_posible(mov, brd.squares, movements, num_movements, brd):
                    # TODO: new_pos_avoids_check should be check inside new_position_posible.
                    if vars()[piece].new_pos_avoids_check(turn, movements, num_movements, brd, mov, is_enpassant_bool, castling_type, is_castling_bool, is_a_promotion_bool, promoted_piece):
                        available_pos_white.append(mov)
                        available_piece_white.append(vars()[piece])
        return available_piece_white, available_pos_white

    elif turn == 'black':
        aa_b = pieces_flatten[(
            pieces_flatten >= 17) & (pieces_flatten <= 32)]
        bb_b = pieces_flatten[(
            pieces_flatten >= 717) & (pieces_flatten <= 932)]
        pieces_attacking_black = np.concatenate((aa_b, bb_b), axis=None)
        pieces_names_black = pm.convert_symbol_to_varnames(
            pieces_attacking_black)
        for piece in pieces_names_black:
            for mov in all_pos:
                if vars()[piece].new_position_posible(mov, brd.squares, movements, num_movements, brd):
                    # TODO: new_pos_avoids_check should be check inside new_position_posible.
                    if vars()[piece].new_pos_avoids_check(turn, movements, num_movements, brd, mov, is_enpassant_bool, castling_type, is_castling_bool, is_a_promotion_bool, promoted_piece):
                        available_pos_black.append(mov)
                        available_piece_black.append(vars()[piece])
        return available_piece_black, available_pos_black


def play_move(piece, mov, brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh):
    is_castling_bool, castling_type, is_a_promotion_bool, promoted_piece, is_enpassant_bool, symbol_to_capture, movements,  end_game, num_movements, game_move,  turn, new_piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = pm.move_piece(piece, mov,
                                                                                                                                                                                                                                                                                                                                                                                                                                             brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements, 'pgn_move_to_setup', rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
    return num_movements, movements, is_castling_bool, castling_type, is_a_promotion_bool, promoted_piece, is_enpassant_bool, symbol_to_capture, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh


def undo_move(piece, movements, num_movements, is_castling_bool, castling_type, is_a_promotion_bool, promoted_piece, is_enpassant_bool, symbol_to_capture, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh):
    if is_castling_bool:
        piece.current_position = piece.initial_position

        if castling_type == "king_white_king_side":
            rkw.current_position = [0, 7]
            rkw.old_position = [0, 5]
            piece.old_position = [0, 6]
            brd.squares[0, 4] = 5
            brd.squares[0, 7] = 8
            brd.squares[0, 6] = 0
            brd.squares[0, 5] = 0
        elif castling_type == "king_white_queen_side":
            rqw.current_position = [0, 0]
            rqw.old_position = [0, 3]
            piece.old_position = [0, 2]
            brd.squares[0, 4] = 5
            brd.squares[0, 0] = 1
            brd.squares[0, 2] = 0
            brd.squares[0, 3] = 0
        elif castling_type == "king_black_king_side":
            rkb.current_position = [7, 7]
            rkb.old_position = [7, 5]
            piece.old_position = [7, 6]
            brd.squares[7, 4] = 29
            brd.squares[7, 7] = 32
            brd.squares[7, 6] = 0
            brd.squares[7, 5] = 0
        elif castling_type == "king_black_queen_side":
            rqb.current_position = [7, 0]
            rqb.old_position = [7, 3]
            piece.old_position = [7, 2]
            brd.squares[7, 4] = 29
            brd.squares[7, 0] = 25
            brd.squares[7, 2] = 0
            brd.squares[7, 3] = 0
    elif is_a_promotion_bool:
        promoted_piece.status = "Inactive"
        brd.squares[piece.current_position[0], piece.current_position[1]] = 0
        brd.squares[piece.old_position[0],
                    piece.old_position[1]] = piece.symbol
        piece.current_position = piece.old_position
    elif is_enpassant_bool:
        if piece.current_position[0] == 2:
            brd.squares[piece.old_position[0],
                        piece.old_position[1]] = piece.symbol
            brd.squares[piece.current_position[0],
                        piece.current_position[1]] = 0
            brd.squares[3, piece.current_position[1]] = symbol_to_capture
            old_pawn = pm.convert_symbol_to_varnames(symbol_to_capture)
            vars()[old_pawn].status = "Active"
            piece.current_position[0] = 3
            piece.current_position[1] = piece.old_position[1]
        elif piece.current_position[0] == 5:
            brd.squares[piece.old_position[0],
                        piece.old_position[1]] = piece.symbol
            brd.squares[piece.current_position[0],
                        piece.current_position[1]] = 0
            brd.squares[4, piece.current_position[1]] = symbol_to_capture
            old_pawn = pm.convert_symbol_to_varnames(symbol_to_capture)
            vars()[old_pawn].status = "Active"
            piece.current_position[0] = 4
            piece.current_position[1] = piece.old_position[1]
    else:
        brd.squares[piece.old_position[0],
                    piece.old_position[1]] = piece.symbol
        if symbol_to_capture == -1:
            brd.squares[piece.current_position[0],
                        piece.current_position[1]] = 0
        else:
            brd.squares[piece.current_position[0],
                        piece.current_position[1]] = symbol_to_capture
            old_piece = pm.convert_symbol_to_varnames(
                [symbol_to_capture])[0]
            vars()[old_piece].status = "Active"
        piece.current_position = piece.old_position
        #all_prev_pieces = movements.loc[:, "piece"]
        if piece.symbol in movements["piece"].values:
            all_prev_moves = movements[movements["piece"].values == piece.symbol]
            piece.old_position = [
                all_prev_moves.loc[all_prev_moves.index[-1], 'prev_row'], all_prev_moves.loc[all_prev_moves.index[-1], 'prev_col']]
        else:
            piece.old_position = piece.initial_position
    num_movements = num_movements - 1
    return num_movements, movements, brd.squares, piece


def minimax(depth, alpha, beta, maximizingPlayer, move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh, cache_score=[], cache_pos=[], is_enpassant_bool=False, castling_type="", is_castling_bool=False, is_a_promotion_bool=False,  promoted_piece=""):

    if depth == 0:
        brd_sq_flat = list(brd.squares.flatten())
        if brd_sq_flat in cache_pos:
            idx = cache_pos.index(brd_sq_flat)

            return cache_score[idx], brd, movements, piece, move
        else:
            score, available_pos_white, available_pos_black, available_piece_white, available_piece_black, available_pos_all, available_piece_all = ev.position_evaluation(
                brd.squares, movements, num_movements, brd, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)

            cache_score.append(score)
            cache_pos.append(brd_sq_flat)
        return score, brd, movements,  piece, move
    if maximizingPlayer:
        turn = 'white'
        pos_pieces, pos_movs = calculate_all_possible_moves(turn, movements, num_movements, brd, game_move, is_enpassant_bool, castling_type, is_castling_bool, is_a_promotion_bool, promoted_piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
                                                            phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
        for piece, move in zip(pos_pieces, pos_movs):
            turn = 'white'
            num_movements, movements, is_castling_bool, castling_type, is_a_promotion_bool, promoted_piece, is_enpassant_bool, symbol_to_capture, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = play_move(piece, move, brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements,
                                                                                                                                                                                                                                                                                                                                                                                                         rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
            score, brd, movements,  __, __ = minimax(depth - 1, alpha, beta, False, move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb,
                                                     bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)

            movements.drop(movements.tail(1).index, inplace=True)
            num_movements, movements, brd.squares, piece = undo_move(
                piece, movements, num_movements, is_castling_bool, castling_type, is_a_promotion_bool, promoted_piece, is_enpassant_bool, symbol_to_capture, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)

            score = max(score, alpha)
            alpha = max(alpha, score)
            if beta <= alpha:
                piece_to_move = piece
                best_move = move
                return score, brd, movements, piece, move

        return score, brd, movements,  piece, move

    else:
        turn = 'black'
        pos_pieces, pos_movs = calculate_all_possible_moves(turn, movements, num_movements, brd, game_move, is_enpassant_bool, castling_type, is_castling_bool, is_a_promotion_bool, promoted_piece,   rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
                                                            phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)

        for piece, move in zip(pos_pieces, pos_movs):
            turn = 'black'
            num_movements, movements, is_castling_bool, castling_type, is_a_promotion_bool, promoted_piece, is_enpassant_bool, symbol_to_capture, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = play_move(piece, move, brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements,
                                                                                                                                                                                                                                                                                                                                                                                                         rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)

            # calculate score
            score, brd, movements,  __, __ = minimax(depth - 1, alpha, beta, True, move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb,
                                                     bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)

            num_movements, movements, brd.squares, piece = undo_move(
                piece, movements, num_movements, is_castling_bool, castling_type, is_a_promotion_bool, promoted_piece, is_enpassant_bool, symbol_to_capture, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
            movements.drop(movements.tail(1).index, inplace=True)
            score = min(score, beta)
            beta = min(beta, score)
            if beta <= alpha:
                piece_to_move = piece
                best_move = move
                return score, brd, movements, piece, move
        return score, brd, movements, piece, move


blockPrint()
valor, brd, movements, piece_to_move, best_move = minimax(3, -math.inf, math.inf, True, move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb,
                                                          bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
enablePrint()
print(valor)
print(piece_to_move.name)
print(best_move)
#cProfile.run('minimax(3, -math.inf, math.inf, True, piece_to_move, best_move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)', 'restats_depth3_alphabeta_cache_update_movs_ini_pawn_fixed')
