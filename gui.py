import board as br
import numpy as np
from os import system
from time import sleep
import sys
import os


def blockPrint():
    sys.stdout = open(os.devnull, 'w')


def enablePrint():
    sys.stdout = sys.__stdout__


brd = br.board()

string_symbols = [" R ", " N ", " B ", " Q ", " K ", " B ", " N ", " R ", " P ", " P ", " P ", " P ", " P ", " P ",
                  " P ", " P ", " p ", " p ", " p ", " p ", " p ", " p ", " p ", " p ", " r ", " n ", " b ", " q ", " k ", " b ", " n ", " r "]


def convert_simbols_to_letter(board_to_show):
    str_board = board_to_show.astype(str)
    for i in range(1, 65):
        itemindex = np.where(board_to_show == 0)
        str_board[itemindex] = "   "
    for i in range(1, 33):
        itemindex = np.where(board_to_show == i)
        str_board[itemindex] = string_symbols[i-1]
        # print(i)
    # Cases when promoting. We cover all possible cases
    # TODO: this is highly inefficient. Recode!
    for i in range(409, 417):
        itemindex = np.where(board_to_show == i)
        str_board[itemindex] = " Q "
    for i in range(509, 517):
        itemindex = np.where(board_to_show == i)
        str_board[itemindex] = " N "
    for i in range(609, 617):
        itemindex = np.where(board_to_show == i)
        str_board[itemindex] = " B "
    for i in range(717, 725):
        itemindex = np.where(board_to_show == i)
        str_board[itemindex] = " q "
    for i in range(817, 825):
        itemindex = np.where(board_to_show == i)
        str_board[itemindex] = " n "
    for i in range(917, 925):
        itemindex = np.where(board_to_show == i)
        str_board[itemindex] = " b "
    return(str_board)


def print_ascii_by_one(idx_higlight, curr_state):
    kk = 0
    print('+---+---+---+---+---+---+---+---+')
    for ii in range(8):
        for jj in range(8):
            if ((ii != idx_higlight[0][0]) or (jj != idx_higlight[1][0])) & ((ii != idx_higlight[0][1]) or (jj != idx_higlight[1][1])):
                print('|' + curr_state[ii, jj], end='')
                kk += 1
                if kk % 8 == 0:
                    print('|\n' + '+---+---+---+---+---+---+---+---+')
            elif ((ii == idx_higlight[0][0]) & (jj == idx_higlight[1][0])) or ((ii == idx_higlight[0][1]) & (jj == idx_higlight[1][1])):
                print('|' + '\x1b[6;37;44m' +
                      curr_state[ii, jj] + '\x1b[0m', end='')
                kk += 1
                if kk % 8 == 0:
                    print('|\n' + '+---+---+---+---+---+---+---+---+')


def print_board_ascii(prev_brd, brd, halt_time):
    board_to_show = np.zeros((8, 8), dtype=np.int32)
    for i in range(0, 8):
        board_to_show[i, ] = brd.squares[7-i, ]
    brd_change = prev_brd - board_to_show
    idx_higlight = np.where(brd_change != 0)
    curr_state = convert_simbols_to_letter(board_to_show)
    system('clear')
    enablePrint()
    print_ascii_by_one(idx_higlight, curr_state)
    sleep(halt_time)
    blockPrint()
    return board_to_show
