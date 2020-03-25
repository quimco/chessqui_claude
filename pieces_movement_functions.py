def capture_piece(captured_pieces, captured_piece, all_pieces):
    captured_pieces.append(captured_piece)
    for piece in all_pieces:
        if (piece.symbol == captured_piece):
            piece.status = "Inactive"


def move_piece(piece_to_move, wanted_pos, brd, all_pieces, num_movements, turn, captured_pieces):
    if piece_to_move.color != turn:
        print("It's turn for ", turn, ".Please select a ", turn, "piece.")
    else:
        if piece_to_move.status == "Inactive":
            print(piece_to_move.name,
                  " is not in the board (has been previously captured). Please, choose another piece to move.")
        else:
            if piece_to_move.new_position_posible(wanted_pos, brd.squares):
                old_pos, new_pos = piece_to_move.new_position(
                    wanted_pos, brd.squares)
                print(piece_to_move.name, "moves to: ", new_pos)

                if piece_to_move.color == turn:  # move only if its' your turn
                    # if square is epmty, nmove and update board and turn:
                    # Update turn and number of movement:
                    num_movements += 1
                    if num_movements % 2 == 0:
                        turn = "white"
                    else:
                        turn = "black"

                    # if not empty, it's a capture :
                    if (piece_to_move.position_empty(new_pos, brd.squares) == False):
                        capture_piece(captured_pieces,
                                      brd.squares[wanted_pos[0], wanted_pos[1]], all_pieces)
                        # print status
                        # for piece in all_pieces:
                        #    print(piece.name, "-", piece.symbol,
                        #          " :", piece.status)
                        #print("Pieces captured: ", captured_pieces)

                    # Update board:
                    brd.update_board(old_pos, new_pos, piece_to_move.symbol)
            else:
                print("Movement Illegal. please choose another movement")
    end_game = False
    return(end_game, num_movements, turn)
