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

brd.squares = np.array([[0, 0, 0, 0, 5, 0, 0, 0, ], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [
                       0, 0, 0, 0, 0, 0, 0, 0], [0, 6, 0, 0, 0, 0, 0, 0], [26, 0, 27, 0, 0, 0, 0, 0], [25, 0, 0, 0, 29, 0, 0, 0]], dtype=np.int32)

brd.squares = np.array([[0, 0, 0, 0, 5, 0, 0, 0, ], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [
                       0, 0, 0, 0, 0, 0, 0, 0], [0, 6, 0, 0, 0, 0, 0, 0], [26, 0, 27, 0, 0, 0, 0, 0], [25, 0, 0, 0, 29, 0, 0, 0]], dtype=np.int32)

initial_board = deepcopy(brd)
col_names = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
d = dict({'K': ['king', 'k'], 'Q': ['queen', 'q'], 'B': [
    'bishop', 'b'], 'N': ['knight', 'k'], 'R': ['rook', 'r']})
movements = pd.DataFrame(columns=[
    "piece", "num_mov", "prev_row", "prev_col", "curr_row", "curr_col", "pgn_movement", "game_num_move"])
piece_to_promote = ""

rqw = cl.rook("rook_queen_white", [0, 0], "Active", "white", 1)
kqw = cl.knight("knight_queen_white", [0, 1], "Active", "white", 2)
bqw = cl.bishop("bishop_queen_white", [0, 2], "Active", "white", 3)
qw = cl.queen("queen_white", [0, 3], "Active", "white", 4)
kw = cl.king_white("king_white", [0, 4], "Active", "white", 5)
bkw = cl.bishop("bishop_king_white", [5, 1], "Active", "white", 6)
kkw = cl.knight("knight_king_white", [0, 6], "Active", "white", 7)
rkw = cl.rook("rook_king_white", [0, 7], "Active", "white", 8)

paw = cl.pawn("pawn_a_white", [1, 0], "Active", "white", 9)
pbw = cl.pawn("pawn_b_white", [1, 1], "Active", "white", 10)
pcw = cl.pawn("pawn_c_white", [1, 2], "Active", "white", 11)
pdw = cl.pawn("pawn_d_white", [1, 3], "Active", "white", 12)
pew = cl.pawn("pawn_e_white", [1, 4], "Active", "white", 13)
pfw = cl.pawn("pawn_f_white", [1, 5], "Active", "white", 14)
pgw = cl.pawn("pawn_g_white", [1, 6], "Active", "white", 15)
phw = cl.pawn("pawn_h_white", [1, 7], "Active", "white", 16)

rqb = cl.rook("rook_queen_black", [7, 0], "Active", "black", 25)
kqb = cl.knight("knight_queen_black", [6, 0], "Active", "black", 26)
bqb = cl.bishop("bishop_queen_black", [6, 2], "Active", "black", 27)
qb = cl.queen("queen_black", [7, 3], "Active", "black", 28)
kb = cl.king_black("king_black", [7, 4], "Active", "black", 29)
bkb = cl.bishop("bishop_king_black", [7, 5], "Active", "black", 30)
kkb = cl.knight("knight_king_black", [7, 6], "Active", "black", 31)
rkb = cl.rook("rook_king_black", [7, 7], "Active", "black", 32)

pab = cl.pawn("pawn_a_black", [6, 0], "Active", "black", 17)
pbb = cl.pawn("pawn_b_black", [6, 1], "Active", "black", 18)
pcb = cl.pawn("pawn_c_black", [6, 2], "Active", "black", 19)
pdb = cl.pawn("pawn_d_black", [6, 3], "Active", "black", 20)
peb = cl.pawn("pawn_e_black", [6, 4], "Active", "black", 21)
pfb = cl.pawn("pawn_f_black", [6, 5], "Active", "black", 22)
pgb = cl.pawn("pawn_g_black", [6, 6], "Active", "black", 23)
phb = cl.pawn("pawn_h_black", [6, 7], "Active", "black", 24)

qwa = cl.queen("queen_white_a", [7, 0], "Inactive", "white", 409)
qwb = cl.queen("queen_white_b", [7, 1], "Inactive", "white", 410)
qwc = cl.queen("queen_white_c", [7, 2], "Inactive", "white", 411)
qwd = cl.queen("queen_white_d", [7, 3], "Inactive", "white", 412)
qwe = cl.queen("queen_white_e", [7, 4], "Inactive", "white", 413)
qwf = cl.queen("queen_white_f", [7, 5], "Inactive", "white", 414)
qwg = cl.queen("queen_white_g", [7, 6], "Inactive", "white", 415)
qwh = cl.queen("queen_white_h", [7, 7], "Inactive", "white", 416)

qba = cl.queen("queen_black_a", [0, 0], "Inactive", "black", 717)
qbb = cl.queen("queen_black_b", [0, 1], "Inactive", "black", 718)
qbc = cl.queen("queen_black_c", [0, 2], "Inactive", "black", 719)
qbd = cl.queen("queen_black_d", [0, 3], "Inactive", "black", 720)
qbe = cl.queen("queen_black_e", [0, 4], "Inactive", "black", 721)
qbf = cl.queen("queen_black_f", [0, 5], "Inactive", "black", 722)
qbg = cl.queen("queen_black_g", [0, 6], "Inactive", "black", 723)
qbh = cl.queen("queen_black_h", [0, 7], "Inactive", "black", 724)

end_game = False
halt_time = 0
depth = 2
all_pieces = []
promoted_piece = ""
pgn_mov = "pgn_mov"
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


def calculate_all_possible_moves(turn, movements, num_movements, brd, game_move, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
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
                    available_pos_black.append(mov)
                    available_piece_black.append(vars()[piece])
        return available_piece_black, available_pos_black


def play_move(piece, mov, brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements, promoted_piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh):
    # As we don0't want that arguments are changed (ie, current.position of a pice not being updated after play_move, as we have to move pieces with initial board setup, we do shallow copies. With this, the funciotn only modifies the shallow copy, and the original argument remains unmuted)
    rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = copy(
        rqw), copy(kqw), copy(bqw), copy(qw), copy(kw), copy(bkw), copy(kkw), copy(rkw), copy(paw), copy(pbw), copy(pcw), copy(pdw), copy(pew), copy(pfw), copy(pgw), copy(phw), copy(rqb), copy(kqb), copy(bqb), copy(qb), copy(kb), copy(bkb), copy(kkb), copy(rkb), copy(pab), copy(pbb), copy(pcb), copy(pdb), copy(peb), copy(pfb), copy(pgb), copy(
        phb), copy(qwa), copy(qwb), copy(qwc), copy(qwd), copy(qwe), copy(qwf), copy(qwg), copy(qwh), copy(qba), copy(qbb), copy(qbc), copy(qbd), copy(qbe), copy(qbf), copy(qbg), copy(qbh)

    # brd = copy(brd)

    end_game, num_movements, game_move,  turn, new_piece, rkw, rqw, rkb, rqb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = pm.move_piece(piece, mov,
                                                                                                                                                                             brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements, promoted_piece, rkw, rqw, rkb, rqb, 'pgn_move_to_setup', qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
    return(num_movements)


def play_all_moves(movements, num_movements, initial_board, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh):
    captured_pieces = []
    num_movements = 0
    game_move = 0
    turn = "white"
    new_brd = br.board()
    new_brd.squares = np.array([[0, 0, 0, 0, 5, 0, 0, 0, ], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [
        0, 0, 0, 0, 0, 0, 0, 0], [0, 6, 0, 0, 0, 0, 0, 0], [26, 0, 27, 0, 0, 0, 0, 0], [25, 0, 0, 0, 29, 0, 0, 0]], dtype=np.int32)

    pieces_flatten = new_brd.squares.flatten()
    pieces_flatten_no0 = pieces_flatten[pieces_flatten != 0]
    pieces_names = pm.convert_symbol_to_varnames(
        pieces_flatten_no0)

    for piece in pieces_names:
        vars()[piece].current_position = pm.get_position(
            vars()[piece].symbol, new_brd)

    col_names = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
    d = dict({'K': ['king', 'k'], 'Q': ['queen', 'q'], 'B': [
        'bishop', 'b'], 'N': ['knight', 'k'], 'R': ['rook', 'r']})
    new_movements = pd.DataFrame(columns=["piece", "num_mov", "prev_row",
                                          "prev_col", "curr_row", "curr_col", "pgn_movement", "game_num_move"])
    new_piece_to_promote = ""
    all_pieces = []

    for index, row in movements.iterrows():
        position = [row['curr_row'], row['curr_col']]
        piece_symbol = row['piece']
        piece_name = pm.convert_symbol_to_varnames([piece_symbol])[0]

        end_game, num_movements, game_move,  turn, new_piece, rkw, rqw, rkb, rqb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = pm.move_piece(vars()[piece_name], position,
                                                                                                                                                                                 new_brd, all_pieces, num_movements, game_move, turn, captured_pieces, new_movements, new_piece_to_promote, rkw, rqw, rkb, rqb, 'pgn_move_to_setup', qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
    return new_brd


piece_to_move = []
best_move = []


def minimax(depth, maximizingPlayer, piece_to_move, best_move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh):
    # blockPrint()

    if depth == 0:
        score, available_pos_white, available_pos_black, available_piece_white, available_piece_black, available_pos_all, available_piece_all = ev.position_evaluation(
            brd.squares, movements, num_movements, brd, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
        enablePrint()
        # print(brd.squares)
        # print(score)
        # print(turn)
        # sleep(0.3)
        blockPrint()
        return score, brd
    if maximizingPlayer:
        turn = 'white'
        valor = -math.inf
        pos_pieces, pos_movs = calculate_all_possible_moves(turn, movements, num_movements, brd, game_move, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
                                                            phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
        for piece, move in zip(pos_pieces, pos_movs):
            turn = 'white'
            num_movements = play_move(piece, move, brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements, promoted_piece,
                                      rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
            score, brd = minimax(depth - 1, False, piece_to_move, best_move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb,
                                 bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)

            piece.current_position = piece.old_position
            movements.drop(movements.tail(1).index, inplace=True)
            num_movements = num_movements - 1
            brd = play_all_moves(
                movements, num_movements, initial_board, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
            # valor = max(score, valor)
            if score > valor:
                # update valor with score:
                valor = score
                piece_to_move = piece
                best_move = move
                enablePrint()
                print(valor)
                print(piece_to_move.name)
                print(best_move)
                blockPrint()

        return valor, brd

    else:
        turn = 'black'
        valor = math.inf
        pos_pieces, pos_movs = calculate_all_possible_moves(turn, movements, num_movements, brd, game_move,  rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
                                                            phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)

        for piece, move in zip(pos_pieces, pos_movs):
            turn = 'black'
            # play move of piece (piece, mov)
            # rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = copy(
            #     rqw), copy(kqw), copy(bqw), copy(qw), copy(kw), copy(bkw), copy(kkw), copy(rkw), copy(paw), copy(pbw), copy(pcw), copy(pdw), copy(pew), copy(pfw), copy(pgw), copy(phw), copy(rqb), copy(kqb), copy(bqb), copy(qb), copy(kb), copy(bkb), copy(kkb), copy(rkb), copy(pab), copy(pbb), copy(pcb), copy(pdb), copy(peb), copy(pfb), copy(pgb), copy(
            #     phb), copy(qwa), copy(qwb), copy(qwc), copy(qwd), copy(qwe), copy(qwf), copy(qwg), copy(qwh), copy(qba), copy(qbb), copy(qbc), copy(qbd), copy(qbe), copy(qbf), copy(qbg), copy(qbh)

            # end_game, num_movements, game_move,  turn, new_piece, rkw, rqw, rkb, rqb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = pm.move_piece(
            #     piece, move, brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements, promoted_piece, rkw, rqw, rkb, rqb, 'pgn_move_to_setup', qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
            num_movements = play_move(piece, move, brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements, promoted_piece,
                                      rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)

            # calulate score
            score, brd = minimax(depth - 1, True, piece_to_move, best_move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb,
                                 bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)

            piece.current_position = piece.old_position
            movements.drop(movements.tail(1).index, inplace=True)
            num_movements = num_movements - 1
            brd = play_all_moves(
                movements, num_movements, initial_board, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
            # valor = min(score, valor)
            if score < valor:
                # update valor with score:
                valor = score
                # enablePrint()
                # print(valor)
                # print(piece_to_move)
                # print(best_move)
                # blockPrint()

        return valor, brd


# valor, brd = minimax(2, True, piece_to_move, best_move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb,
#                     bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
cProfile.run('minimax(2, True, piece_to_move, best_move, movements, num_movements, initial_board, brd, turn, game_move, piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)', 'restats2')
