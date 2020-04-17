# Evaluation
# Implementation of evaluation function based on Claude Shannon formulation in 1949:
# f(p) = 200(K-K')
#        + 9(Q-Q')
#        + 5(R-R')
#        + 3(B-B' + N-N')
#        + 1(P-P')
#        - 0.5(D-D' + S-S' + I-I')
#        + 0.1(M-M') + ...

# KQRBNP = number of kings, queens, rooks, bishops, knights and pawns
# D,S,I = doubled, blocked and isolated pawns
# M = Mobility (the number of legal moves)

from collections import Counter
from pieces_movement_functions import convert_simbols_to_letter
import numpy as np


def count_isolated_pawns(brd_strings, turn):
    # get columns with pawns:
    if turn == 'white':
        idx_pawns = np.where(brd_strings == ' P ')
    else:
        idx_pawns = np.where(brd_strings == ' p ')
    cols_pawns = sorted(idx_pawns[1])
    cols_isolated = []

    for col_pawn in cols_pawns:
        if col_pawn == 0:
            if (col_pawn + 1 not in cols_pawns):
                cols_isolated.append(col_pawn)
        elif col_pawn == 7:
            if (col_pawn - 1 not in cols_pawns):
                cols_isolated.append(col_pawn)
        elif (col_pawn - 1 not in cols_pawns) and (col_pawn + 1 not in cols_pawns):
            cols_isolated.append(col_pawn)
    return len(cols_isolated)


def count_doubled_pawns(brd_strings, turn):
    if turn == 'white':
        idx_pawns = np.where(brd_strings == ' P ')
    else:
        idx_pawns = np.where(brd_strings == ' p ')
    cols_pawns = sorted(idx_pawns[1])
    dd = Counter(cols_pawns)
    rep_cols = [dd[i] for i in dd if dd[i] > 1]
    return len(rep_cols)


def count_pieces(brd_status):
    brd_strings = convert_simbols_to_letter(brd_status)
    brd_strings_list = brd_strings.tolist()
    brd_strings_flat = [
        item for sublist in brd_strings_list for item in sublist]
    num_isolated_pawns_white = count_isolated_pawns(brd_strings, 'white')
    num_isolated_pawns_black = count_isolated_pawns(brd_strings, 'black')
    num_doubled_pawns_white = count_doubled_pawns(brd_strings, 'white')
    num_doubled_pawns_black = count_doubled_pawns(brd_strings, 'black')

    count = Counter(brd_strings_flat)
    pieces_score = 200 * (count[' K '] - count[' k ']) + 9 * (count[' Q '] - count[' q ']) + 5 * (count[' R '] - count[' r ']) + 3 * ((count[' B '] - count[' b ']) + (count[' N '] -
                                                                                                                                                                       count[' n '])) + 1 * (count[' P '] - count[' p ']) - 0.5 * ((num_doubled_pawns_white - num_doubled_pawns_black) + (num_isolated_pawns_white - num_isolated_pawns_black))

    return pieces_score
