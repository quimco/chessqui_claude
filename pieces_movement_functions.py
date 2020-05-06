import pandas as pd


def create_piece_promoted(new_piece_name, pawn_code, new_position):
    import classes as cl
    row = new_position[0]
    col = new_position[1]
    if row == 7:
        color = "white"
        if new_piece_name == "queen":
            new_piece = cl.queen("queen_new", [row, col], [row, col], "Active", color, int(
                str(40) + str(pawn_code)))
        elif new_piece_name == "knight":
            new_piece = cl.knight("knight_new", [row, col], [row, col], "Active", color, int(
                str(50) + str(pawn_code)))
        elif new_piece_name == "bishop":
            new_piece = cl.bishop("bishop_new", [row, col], [row, col], "Active", color, int(
                str(60) + str(pawn_code)))
    elif row == 0:
        color = "black"
        if new_piece_name == "queen":
            new_piece = cl.queen("queen_new", [row, col], [row, col], "Active", color, int(
                str(70) + str(pawn_code)))
        elif new_piece_name == "knight":
            new_piece = cl.knight("knight_new", [row, col], [row, col], "Active", color, int(
                str(80) + str(pawn_code)))
        elif new_piece_name == "bishop":
            new_piece = cl.bishop("bishop_new", [row, col], [row, col], "Active", color, int(
                str(90) + str(pawn_code)))

    return(new_piece)


def get_position(number, brd):
    import numpy as np
    position = np.where(brd.squares == number)
    pos0 = position[0].item()
    pos1 = position[1].item()
    return([pos0, pos1])


def convert_symbol_to_varnames(wanted_symbols):
    import numpy as np
    all_pieces_names = np.array(["rqw", "kqw", "bqw", "qw", "kw", "bkw", "kkw", "rkw", "paw", "pbw", "pcw", "pdw", "pew", "pfw", "pgw",
                                 "phw", "pab", "pbb", "pcb", "pdb", "peb", "pfb", "pgb", "phb", "rqb", "kqb", "bqb", "qb", "kb", "bkb", "kkb", "rkb",
                                 "qwa", "qwb", "qwc", "qwd", "qwe", "qwf", "qwg", "qwh", "qba", "qbb", "qbc", "qbd", "qbe", "qbf", "qbg", "qbh"])
    all_symbols = np.array([*range(1, 33), *range(409, 417), *range(717, 725)])
    dict_symb_names = dict(zip(all_symbols, all_pieces_names))
    values_wanted = [dict_symb_names[x] for x in wanted_symbols]
    return values_wanted


def convert_simbols_to_letter(board_to_show):
    import numpy as np
    # string_symbols = ["\u2654", " N ", " B ", " Q ", " K ", " B ", " N ", " R ", " P ", " P ", " P ", " P ", " P ", " P ",
    #                  " P ", " P ", " p ", " p ", " p ", " p ", " p ", " p ", " p ", " p ", " r ", " n ", " b ", " q ", " k ", " b ", " n ", " r "]
    string_symbols = [" R ", " N ", " B ", " Q ", " K ", " B ", " N ", " R ", " P ", " P ", " P ", " P ", " P ", " P ",
                      " P ", " P ", " p ", " p ", " p ", " p ", " p ", " p ", " p ", " p ", " r ", " n ", " b ", " q ", " k ", " b ", " n ", " r "]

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


def square_attacked(color, square_to_check, movements, num_movements, brd):

    # TODO: How can initilize pieces and aviod this:
    import classes as cl
    import numpy as np
    from config import rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh
#     rqw = cl.rook("rook_queen_white", [0, 0], [0, 0], "Active", "white", 1)
#     kqw = cl.knight("knight_queen_white", [0, 1], [0, 1], "Active", "white", 2)
#     bqw = cl.bishop("bishop_queen_white", [0, 2], [0, 2], "Active", "white", 3)
#     qw = cl.queen("queen_white", [0, 3], [0, 3], "Active", "white", 4)
#     kw = cl.king_white("king_white", [0, 4], [0, 4], "Active", "white", 5)

#    # bkw = cl.bishop("bishop_king_white", [0, 5], [0, 5], "Active", "white", 6)
#     bkw = cl.bishop("bishop_king_white", [5, 1], [5, 1], "Active", "white", 6)

#     kkw = cl.knight("knight_king_white", [0, 6], [0, 6], "Active", "white", 7)
#     rkw = cl.rook("rook_king_white", [0, 7], [0, 7], "Active", "white", 8)

#     paw = cl.pawn("pawn_a_white", [1, 0], [1, 0], "Active", "white", 9)
#     pbw = cl.pawn("pawn_b_white", [1, 1], [1, 1], "Active", "white", 10)
#     pcw = cl.pawn("pawn_c_white", [1, 2], [1, 2], "Active", "white", 11)
#     pdw = cl.pawn("pawn_d_white", [1, 2], [1, 2], "Active", "white", 12)
#     pew = cl.pawn("pawn_e_white", [1, 4], [1, 4], "Active", "white", 13)
#     pfw = cl.pawn("pawn_f_white", [1, 5], [1, 5], "Active", "white", 14)
#     pgw = cl.pawn("pawn_g_white", [1, 6], [1, 6], "Active", "white", 15)
#     phw = cl.pawn("pawn_h_white", [1, 7], [1, 7], "Active", "white", 16)

#     rqb = cl.rook("rook_queen_black", [7, 0], [7, 0], "Active", "black", 25)
#     # kqb = cl.knight("knight_queen_black", [7, 1], [
#     #                7, 1], "Active", "black", 26)
#     kqb = cl.knight("knight_queen_black", [6, 0], [
#                     6, 0], "Active", "black", 26)

#     # bqb = cl.bishop("bishop_queen_black", [7, 2], [
#     #    7, 2], "Active", "black", 27)
#     bqb = cl.bishop("bishop_queen_black", [6, 2], [
#         6, 2], "Active", "black", 27)

#     qb = cl.queen("queen_black", [7, 3], [7, 3], "Active", "black", 28)
#     kb = cl.king_black("king_black", [7, 4], [7, 4], "Active", "black", 29)
#     bkb = cl.bishop("bishop_king_black", [7, 5], [7, 5], "Active", "black", 30)
#     kkb = cl.knight("knight_king_black", [7, 6], [7, 6], "Active", "black", 31)
#     rkb = cl.rook("rook_king_black", [7, 7], [7, 7], "Active", "black", 32)

#     pab = cl.pawn("pawn_a_black", [6, 0], [6, 0], "Active", "black", 17)
#     pbb = cl.pawn("pawn_b_black", [6, 1], [6, 1], "Active", "black", 18)
#     pcb = cl.pawn("pawn_c_black", [6, 2], [6, 2], "Active", "black", 19)
#     pdb = cl.pawn("pawn_d_black", [6, 3], [6, 3], "Active", "black", 20)
#     peb = cl.pawn("pawn_e_black", [6, 4], [6, 4], "Active", "black", 21)
#     pfb = cl.pawn("pawn_f_black", [6, 5], [6, 5], "Active", "black", 22)
#     pgb = cl.pawn("pawn_g_black", [6, 6], [6, 6], "Active", "black", 23)
#     phb = cl.pawn("pawn_h_black", [6, 7], [6, 7], "Active", "black", 24)

#     qwa = cl.queen("queen_white_a", [7, 0], [7, 0], "Inactive", "white", 409)
#     qwb = cl.queen("queen_white_b", [7, 1], [7, 1], "Inactive", "white", 410)
#     qwc = cl.queen("queen_white_c", [7, 2], [7, 2], "Inactive", "white", 411)
#     qwd = cl.queen("queen_white_d", [7, 3], [7, 3], "Inactive", "white", 412)
#     qwe = cl.queen("queen_white_e", [7, 4], [7, 4], "Inactive", "white", 413)
#     qwf = cl.queen("queen_white_f", [7, 5], [7, 5], "Inactive", "white", 414)
#     qwg = cl.queen("queen_white_g", [7, 6], [7, 6], "Inactive", "white", 415)
#     qwh = cl.queen("queen_white_h", [7, 7], [7, 7], "Inactive", "white", 416)

#     qba = cl.queen("queen_black_a", [0, 0], [0, 0], "Inactive", "black", 717)
#     qbb = cl.queen("queen_black_b", [0, 1], [0, 1], "Inactive", "black", 718)
#     qbc = cl.queen("queen_black_c", [0, 2], [0, 2], "Inactive", "black", 719)
#     qbd = cl.queen("queen_black_d", [0, 3], [0, 3], "Inactive", "black", 720)
#     qbe = cl.queen("queen_black_e", [0, 4], [0, 4], "Inactive", "black", 721)
#     qbf = cl.queen("queen_black_f", [0, 5], [0, 5], "Inactive", "black", 722)
#     qbg = cl.queen("queen_black_g", [0, 6], [0, 6], "Inactive", "black", 723)
#     qbh = cl.queen("queen_black_h", [0, 7], [0, 7], "Inactive", "black", 724)

    pieces_flatten = brd.squares.flatten()
    if color == "white":
        aa = pieces_flatten[(
            pieces_flatten >= 17) & (pieces_flatten <= 32)]
        bb = pieces_flatten[(
            pieces_flatten >= 717) & (pieces_flatten <= 932)]
        pieces_attacking = np.concatenate((aa, bb), axis=None)

    elif color == "black":
        aa = pieces_flatten[(
            pieces_flatten >= 1) & (pieces_flatten <= 16)]
        bb = pieces_flatten[(
            pieces_flatten >= 409) & (pieces_flatten <= 616)]
        pieces_attacking = np.concatenate((aa, bb), axis=None)
    pieces_attacking_names = convert_symbol_to_varnames(
        pieces_attacking)

    for piece in pieces_attacking_names:
        vars()[piece].current_position = get_position(
            vars()[piece].symbol, brd)
    square_is_attacked_bool = False
    for piece in pieces_attacking_names:
        if color == 'white':
            idx = np.where(brd.squares == 5)
            brd.squares[idx] = 0
            square_is_attacked_bool = square_is_attacked_bool or vars()[piece].new_position_posible(
                square_to_check, brd.squares, movements, num_movements, brd)
            brd.squares[idx] = 5
        else:
            idx = np.where(brd.squares == 29)
            brd.squares[idx] = 0
            square_is_attacked_bool = square_is_attacked_bool or vars()[piece].new_position_posible(
                square_to_check, brd.squares, movements, num_movements, brd)
            brd.squares[idx] = 29
    return square_is_attacked_bool


def capture_piece(captured_pieces, captured_piece, all_pieces):
    captured_pieces.append(captured_piece)
    # TODO: this ios higly ineffieient! improve.
    for piece in all_pieces:
        if (piece.symbol == captured_piece):
            piece.status = "Inactive"


def update_movements(old_pos, new_pos, symbol, movements, num_movements, pgn_mov, game_num_move):

    movements.loc[num_movements, ["piece", "num_mov", "prev_row", "prev_col", "curr_row", "curr_col", "pgn_movement", "game_num_move"]] = (symbol, num_movements,
                                                                                                                                           old_pos[0], old_pos[1], new_pos[0], new_pos[1], pgn_mov, game_num_move)
    # row_list = []
    # if num_movements != 1:
    #     for i in range(num_movements-1):
    #         row_list.append({"piece": movements.loc[i, "piece"], "num_mov": movements.loc[i, "num_mov"], "prev_row": movements.loc[i, "prev_row"], "prev_col": movements.loc[i, "prev_col"],
    #                          "curr_row": movements.loc[i, "curr_row"], "curr_col": movements.loc[i, "curr_col"], "pgn_movement": movements.loc[i, "pgn_movement"], "game_num_move": movements.loc[i, "game_num_move"]})

    # dict1 = {"piece": symbol, "num_mov": num_movements, "prev_row": old_pos[0], "prev_col": old_pos[1],
    #          "curr_row": new_pos[0], "curr_col": new_pos[1], "pgn_movement": pgn_mov, "game_num_move": game_num_move}
    # row_list.append(dict1)
    # movements = pd.DataFrame(row_list, columns=[
    #     "piece", "num_mov", "prev_row", "prev_col", "curr_row", "curr_col", "pgn_movement", "game_num_move"])
    return movements
    # movements.append([symbol, num_movements, old_pos[0], old_pos[1],
    #                  new_pos[0], new_pos[1], pgn_mov, game_num_move])


def move_piece(piece_to_move, wanted_pos, brd, all_pieces, num_movements,  game_move, turn, captured_pieces, movements, pgn_mov, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh):
    is_enpassant_bool = False
    castling_type = ""
    is_castling_bool = False
    end_game = False
    new_piece = ""
    is_a_promotion_bool = False
    symbol_to_capture = -1
    promoted_piece = ""
    if piece_to_move == "":  # check if it's tryin to move promoted piece when there has not been promotion actually
        print("Illegal move, there has not been any promotion yet. Try again.")
    else:
        if piece_to_move.color != turn:
            print("It's turn for ", turn, ".Please select a ", turn, "piece.")
        else:
            if piece_to_move.status == "Inactive":
                print(piece_to_move.name,
                      " is not in the board (has been previously captured). Please, choose another piece to move.")
            else:
                if piece_to_move.new_position_posible(wanted_pos, brd.squares, movements, num_movements, brd):
                    is_a_promotion_bool = (piece_to_move.symbol in range(9, 25)) & (
                        (wanted_pos[0] == 0) or (wanted_pos[0] == 7))
                    # "create" new piece if it's a promotion:
                    if is_a_promotion_bool:
                        col_names = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
                        letter = 'w' if turn == 'white' else 'b'
                        new_piece_name = 'q' + letter + \
                            col_names[wanted_pos[1]]
                        promoted_piece = vars()[new_piece_name]
                        promoted_piece.status = "Active"

                    if piece_to_move.new_pos_avoids_check(turn, movements, num_movements, brd, wanted_pos, is_enpassant_bool, castling_type, is_castling_bool, is_a_promotion_bool, promoted_piece):
                        if piece_to_move.color == turn:  # move only if its' your turn
                            # Update turn and number of movement:

                            # check if it's enpassant move if it's a pawn:
                            is_pawn_bool = piece_to_move.symbol in range(9, 25)
                            if is_pawn_bool:
                                is_enpassant_bool = piece_to_move.is_enpassant(
                                    wanted_pos, brd.squares, movements, num_movements)
                                if is_enpassant_bool:
                                    if turn == "white":
                                        symbol_to_capture = brd.squares[wanted_pos[0] -
                                                                        1, wanted_pos[1]]
                                    elif turn == "black":
                                        symbol_to_capture = brd.squares[wanted_pos[0] +
                                                                        1, wanted_pos[1]]
                                    capture_piece(captured_pieces,
                                                  symbol_to_capture, all_pieces)

                            # check if it's castling move if it's a king:
                            is_king_bool = piece_to_move.symbol in [5, 29]
                            if is_king_bool:
                                castling_type, is_castling_bool = piece_to_move.is_castling(
                                    wanted_pos, brd.squares, movements, num_movements, brd)

                            # perform actions once movement is accepted:

                            # perform movement:
                            old_pos, new_pos = piece_to_move.new_position(
                                wanted_pos, brd.squares, is_castling_bool, castling_type)
                            print(piece_to_move.name, "moves to: ", new_pos)

                            if is_castling_bool:
                                __, __ = rkw.new_position(
                                    wanted_pos, brd.squares, is_castling_bool, castling_type)
                                __, __ = rqw.new_position(
                                    wanted_pos, brd.squares, is_castling_bool, castling_type)
                                __, __ = rkb.new_position(
                                    wanted_pos, brd.squares, is_castling_bool, castling_type)
                                __, __ = rqb.new_position(
                                    wanted_pos, brd.squares, is_castling_bool, castling_type)

                            # perform capture if needed:
                            if not piece_to_move.position_empty(wanted_pos, brd.squares):
                                symbol_to_capture = int(brd.squares[wanted_pos[0],
                                                                    wanted_pos[1]])
                                capture_piece(captured_pieces,
                                              symbol_to_capture, all_pieces)
                                print("--It's a capture")

                            # Update board:
                            brd.update_board(old_pos, new_pos,
                                             turn, is_enpassant_bool, piece_to_move.symbol, castling_type, is_castling_bool, is_a_promotion_bool, promoted_piece)

                            # update counters:
                            num_movements += 1
                            if num_movements % 2 == 0:
                                turn = "white"
                            else:
                                turn = "black"
                                game_move += 1
                            movements = update_movements(
                                old_pos, new_pos, piece_to_move.symbol, movements, num_movements, pgn_mov, game_move)

                else:
                    print("Movement Illegal. please choose another movement")

    return is_castling_bool, castling_type, is_a_promotion_bool, promoted_piece, is_enpassant_bool, symbol_to_capture, movements, end_game, num_movements, game_move, turn, new_piece, rqw, kqw, bqw, qw, kw, bkw, kkw, rkw, paw, pbw, pcw, pdw, pew, pfw, pgw, phw, rqb, kqb, bqb, qb, kb, bkb, kkb, rkb, pab, pbb, pcb, pdb, peb, pfb, pgb, phb, qwa, qwb, qwc, qwd, qwe, qwf, qwg, qwh, qba, qbb, qbc, qbd, qbe, qbf, qbg, qbh
