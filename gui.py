
# convert input to fen:


# get from: http://wordaligned.org/articles/drawing-chess-positions.html
# def expand_blanks(fen):
#     '''Expand the digits in an FEN string into spaces

#     >>> expand_blanks("rk4q3")
#     'rk    q   '
#     '''
#     def expand(match):
#         return ' ' * int(match.group(0))
#     return re.compile(r'\d').sub(expand, fen)

import board as br
import numpy as np


def outer_join(sep, ss):
    '''Like string.join, but encloses the result with outer separators.

    Example:
    >>> outer_join('|', ['1', '2', '3'])
    '|1|2|3|'
    '''
    return '%s%s%s' % (sep, sep.join(ss), sep)


def ascii_draw_chess_position(pieces):
    '''Returns an ASCII picture of pieces on a chessboard.'''
    # pieces = expand_blanks(fen).replace('/', '')
    # pieces = ["r", "q", " ", "k", " ", " ", " ", " ", " "]

    divider = '+-+-+-+-+-+-+-+-+\n'
    rows = ((outer_join('|', pieces[r: r + 8]) + '\n')
            for r in range(0, 8 * 8, 8))
    return outer_join(divider, rows)


# fen = "r2q1rk1///"
# print(ascii_draw_chess_position(fen))
brd = br.board()
print(brd.squares)

string_symbols = ["R", "N", "B", "Q", "K", "B", "N", "R", "P", "P", "P", "P", "P", "P",
                  "P", "P", "p", "p", "p", "p", "p", "p", "p", "p", "r", "n", "b", "q", "k", "b", "n", "r"]

print(len(string_symbols))


def convert_simbols_to_letter(brd):
    str_board = brd.squares.astype(str)
    for i in range(1, 65):
        itemindex = np.where(brd.squares == 0)
        str_board[itemindex] = " "
    for i in range(1, 33):
        itemindex = np.where(brd.squares == i)
        str_board[itemindex] = string_symbols[i-1]
        # print(i)

    print(str_board)
    return(str_board)


pp = convert_simbols_to_letter(brd)
print(ascii_draw_chess_position(pp.flatten()))
