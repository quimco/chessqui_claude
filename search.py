# Implementation of NegaMax funnction:
import evaluation as ev
import pieces_movement_functions as pm
import numpy as np
import board as br
import pandas as pd
from copy import copy
from copy import deepcopy
import classes as cl
import sys
import os


def blockPrint():
    sys.stdout = open(os.devnull, 'w')


def enablePrint():
    sys.stdout = sys.__stdout__


def play_move(piece_symbol, new_position, brd, all_pieces, num_movements,  game_move, turn, captured_pieces, movements, promoted_piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
              phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh):
    piece_name = pm.convert_symbol_to_varnames(piece_symbol)[0]
    # As we don0't want that arguments are changed (ie, current.position of a pice not being updated after play_move, as we have to move pieces with initial board setup, we do shallow copies. With this, the funciotn only modifies the shallow copy, and the original argument remains unmuted)
    rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = copy(
        rqw), copy(kqw), copy(bqw), copy(qw), copy(kw), copy(bkw), copy(kkw), copy(rkw), copy(paw), copy(pbw), copy(pcw), copy(pdw), copy(pew), copy(pfw), copy(pgw), copy(phw), copy(rqb), copy(kqb), copy(bqb), copy(qb), copy(kb), copy(bkb), copy(kkb), copy(rkb), copy(pab), copy(pbb), copy(pcb), copy(pdb), copy(peb), copy(pfb), copy(pgb), copy(
        phb), copy(qwa), copy(qwb), copy(qwc), copy(qwd), copy(qwe), copy(qwf), copy(qwg), copy(qwh), copy(qba), copy(qbb), copy(qbc), copy(qbd), copy(qbe), copy(qbf), copy(qbg), copy(qbh)

    # brd = copy(brd)

    end_game, num_movements, game_move,  turn, new_piece, rkw, rqw, rkb, rqb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = pm.move_piece(vars()[piece_name], new_position,
                                                                                                                                                                             brd, all_pieces, num_movements, game_move, turn, captured_pieces, movements, promoted_piece, rkw, rqw, rkb, rqb, 'pgn_move_to_setup', qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)


def play_all_moves(movements, num_movements):
    captured_pieces = []
    num_movements = 0
    game_move = 0
    turn = "white"
    new_brd = br.board()
    new_brd.squares = np.array([[1, 2, 3, 4, 5, 6, 7, 8], [9, 10, 11, 12, 13, 14, 15, 16], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0], [
        0, 0, 0, 0, 0, 0, 0, 0], [17, 18, 19, 20, 21, 22, 23, 24], [25, 26, 27, 28, 29, 30, 31, 32]], dtype=np.int32)
    col_names = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
    d = dict({'K': ['king', 'k'], 'Q': ['queen', 'q'], 'B': [
        'bishop', 'b'], 'N': ['knight', 'k'], 'R': ['rook', 'r']})
    new_movements = pd.DataFrame(columns=["piece", "num_mov", "prev_row",
                                          "prev_col", "curr_row", "curr_col", "pgn_movement", "game_num_move"])
    new_piece_to_promote = ""
    all_pieces = []
    rqw = cl.rook("rook_queen_white", [0, 0], "Active", "white", 1)
    kqw = cl.knight("knight_queen_white", [0, 1], "Active", "white", 2)
    bqw = cl.bishop("bishop_queen_white", [0, 2], "Active", "white", 3)
    qw = cl.queen("queen_white", [0, 3], "Active", "white", 4)
    kw = cl.king_white("king_white", [0, 4], "Active", "white", 5)
    bkw = cl.bishop("bishop_king_white", [0, 5], "Active", "white", 6)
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
    kqb = cl.knight("knight_queen_black", [7, 1], "Active", "black", 26)
    bqb = cl.bishop("bishop_queen_black", [7, 2], "Active", "black", 27)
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
    for index, row in movements.iterrows():
        position = [row['curr_row'], row['curr_col']]
        piece_symbol = row['piece']
        piece_name = pm.convert_symbol_to_varnames([piece_symbol])[0]

        end_game, num_movements, game_move,  turn, new_piece, rkw, rqw, rkb, rqb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh = pm.move_piece(vars()[piece_name], position,
                                                                                                                                                                                 new_brd, all_pieces, num_movements, game_move, turn, captured_pieces, new_movements, new_piece_to_promote, rkw, rqw, rkb, rqb, 'pgn_move_to_setup', qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
    return new_brd


def negaMax(available_pos_black, available_piece_black, depth, movements, num_movements, brd, all_pieces, game_move, promoted_piece, turn, captured_pieces, pgn_mov,  rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
            phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh):
    blockPrint()
    maxim = - 1000000000

    if (depth == 0):
        score, available_pos_white, available_pos_black, available_piece_white, available_piece_black = ev.position_evaluation(brd.squares, movements, num_movements, brd, turn, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
                                                                                                                               phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
        return score
    else:
        for ii in range(0, len(available_pos_black)):
            turn == 'black'
            play_move([available_piece_black[ii]], available_pos_black[ii], brd, all_pieces, num_movements, game_move, turn, captured_pieces,
                      movements, promoted_piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
            score = -negaMax(available_pos_black, available_piece_black, depth - 1, movements, num_movements, brd, all_pieces, game_move, promoted_piece, turn, captured_pieces, pgn_mov,  rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw,
                             phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh)
            brd = play_all_moves(movements[: -1], num_movements - 1)

            if (score > maxim):
                best_piece = available_piece_black[ii]
                best_movement = available_pos_black[ii]
                maxim = score
                enablePrint()
                print('Best piece so far: ',
                      pm.convert_symbol_to_varnames([best_piece])[0])
                print('Best movement so far: ', best_movement)
                print(maxim)
                blockPrint()
        depth = depth - 1

        enablePrint()
        print('** Final Best piece: ',
              pm.convert_symbol_to_varnames([best_piece])[0])
        print('** Final Best movement:', best_movement)
        print(maxim)
        return maxim
