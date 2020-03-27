def capture_piece(captured_pieces, captured_piece, all_pieces):
    captured_pieces.append(captured_piece)
    # TODO: this ios higly ineffieient! improve.
    for piece in all_pieces:
        if (piece.symbol == captured_piece):
            piece.status = "Inactive"


def update_movements(old_pos, new_pos, symbol, movements, num_movements):
    movements.loc[num_movements] = [symbol, num_movements,
                                    old_pos[0], old_pos[1], new_pos[0], new_pos[1]]
    print("Movements so far:")
    print(movements)


def move_piece(piece_to_move, wanted_pos, brd, all_pieces, num_movements, turn, captured_pieces, movements):
    if piece_to_move.color != turn:
        print("It's turn for ", turn, ".Please select a ", turn, "piece.")
    else:
        if piece_to_move.status == "Inactive":
            print(piece_to_move.name,
                  " is not in the board (has been previously captured). Please, choose another piece to move.")
        else:
            if piece_to_move.new_position_posible(wanted_pos, brd.squares, movements, num_movements):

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
                        else:
                            # if not empty, it's a capture:
                            if not piece_to_move.position_empty(wanted_pos, brd.squares):
                                symbol_to_capture = brd.squares[wanted_pos[0],
                                                                wanted_pos[1]]
                                capture_piece(captured_pieces,
                                              symbol_to_capture, all_pieces)
                    else:
                        # if not empty, it's a capture:
                        is_enpassant_bool = False
                        if not piece_to_move.position_empty(wanted_pos, brd.squares):
                            symbol_to_capture = brd.squares[wanted_pos[0],
                                                            wanted_pos[1]]
                            capture_piece(captured_pieces,
                                          symbol_to_capture, all_pieces)

                    # perform movement:
                    old_pos, new_pos = piece_to_move.new_position(
                        wanted_pos, brd.squares)
                    print(piece_to_move.name, "moves to: ", new_pos)

                    # Update board:
                    brd.update_board(old_pos, new_pos,
                                     turn, is_enpassant_bool, piece_to_move.symbol)

                    # update counters:
                    num_movements += 1
                    if num_movements % 2 == 0:
                        turn = "white"
                    else:
                        turn = "black"

                    # update movements history
                    update_movements(
                        old_pos, new_pos, piece_to_move.symbol, movements, num_movements)

            else:
                print("Movement Illegal. please choose another movement")
    end_game = False
    return(end_game, num_movements, turn)
