import numpy as np
import board as br
import pieces_movement_functions as pm
import classes as cl


rqw = cl.rook("rook_queen_white", [0, 0], "Active", "white", 1)
rkw = cl.rook("rook_king_white", [0, 7], "Active", "white", 8)
rqb = cl.rook("rook_queen_black", [7, 0], "Active", "black", 25)
rkb = cl.rook("rook_king_black", [7, 7], "Active", "black", 32)
kqw = cl.knight("knight_queen_white", [0, 1], "Active", "white", 2)
bqw = cl.bishop("bishop_queen_white", [0, 2], "Active", "white", 3)
qqb = cl.queen("queen_black", [7, 4], "Active", "black", 29)
kkb = cl.king("king_white", [0, 3], "Active", "white", 4)
pwa = cl.pawn("pawn_a_white", [2, 0], "Active", "white", 9)
pba = cl.pawn("pawn_a_black", [3, 0], "Active", "black", 17)

all_pieces = [rqw, rkw, rqb, rkb]
captured_pieces = []
num_movements = 0

turn = "white"
brd = br.board()
print(brd.squares)

wanted_pos = [3, 1]
piece_to_move = pwa


print("**********************************")
print("Turn: ", turn)
print("Number of movements done: ", num_movements)
num_movements, turn = pm.move_piece(piece_to_move, wanted_pos,
                                    brd, all_pieces, num_movements, turn, captured_pieces)
print("**********************************")
print("Turn: ", turn)
print("Number of movements done: ", num_movements)
wanted_pos = [0, 7]
piece_to_move = rkb
num_movements, turn = pm.move_piece(piece_to_move, wanted_pos,
                                    brd, all_pieces, num_movements, turn, captured_pieces)
print("**********************************")
print("Turn: ", turn)
print("Number of movements done: ", num_movements)
wanted_pos = [0, 2]
piece_to_move = bqw
num_movements, turn = pm.move_piece(piece_to_move, wanted_pos,
                                    brd, all_pieces, num_movements, turn, captured_pieces)
print("**********************************")
print("Turn: ", turn)
print("Number of movements done: ", num_movements)
wanted_pos = [5, 2]
piece_to_move = qqb
num_movements, turn = pm.move_piece(piece_to_move, wanted_pos,
                                    brd, all_pieces, num_movements, turn, captured_pieces)
print("**********************************")
print("Turn: ", turn)
wanted_pos = [0, 4]
piece_to_move = kkb
num_movements, turn = pm.move_piece(piece_to_move, wanted_pos,
                                    brd, all_pieces, num_movements, turn, captured_pieces)
print("**********************************")
print("Turn: ", turn)
