import numpy as np
import board as br
import pieces_movement_functions as pm
import classes as cl
import gui as gui


# rqw = cl.rook("rook_queen_white", [0, 0], "Active", "white", 1)
# rkw = cl.rook("rook_king_white", [0, 7], "Active", "white", 8)
# rqb = cl.rook("rook_queen_black", [7, 0], "Active", "black", 25)
# rkb = cl.rook("rook_king_black", [7, 7], "Active", "black", 32)
# kqw = cl.knight("knight_queen_white", [0, 1], "Active", "white", 2)
# bqw = cl.bishop("bishop_queen_white", [0, 2], "Active", "white", 3)
# qqb = cl.queen("queen_black", [7, 4], "Active", "black", 29)
# kkb = cl.king("king_white", [0, 3], "Active", "white", 4)
# pwa = cl.pawn("pawn_a_white", [2, 0], "Active", "white", 9)
# pba = cl.pawn("pawn_a_black", [3, 0], "Active", "black", 17)


rqw = cl.rook("rook_queen_white", [0, 0], "Active", "white", 1)
kqw = cl.knight("knight_queen_white", [0, 1], "Active", "white", 2)
bqw = cl.bishop("bishop_queen_white", [0, 2], "Active", "white", 3)
qw = cl.queen("queen_white", [0, 3], "Active", "white", 4)
kw = cl.king("king_white", [0, 4], "Active", "white", 5)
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

rqb = cl.rook("rook_queen_black", [7, 0], "Active", "black", 17)
kqb = cl.knight("knight_queen_black", [7, 1], "Active", "black", 18)
bqb = cl.bishop("bishop_queen_black", [7, 2], "Active", "black", 19)
qb = cl.queen("queen_black", [7, 3], "Active", "black", 20)
kb = cl.king("king_black", [7, 4], "Active", "black", 21)
bkb = cl.bishop("bishop_king_black", [7, 5], "Active", "black", 22)
kkb = cl.knight("knight_king_black", [7, 6], "Active", "black", 23)
rkb = cl.rook("rook_king_black", [7, 7], "Active", "black", 24)

pab = cl.pawn("pawn_a_black", [6, 0], "Active", "black", 25)
pbb = cl.pawn("pawn_b_black", [6, 1], "Active", "black", 26)
pcb = cl.pawn("pawn_c_black", [6, 2], "Active", "black", 27)
pdb = cl.pawn("pawn_d_black", [6, 3], "Active", "black", 28)
peb = cl.pawn("pawn_e_black", [6, 4], "Active", "black", 29)
pfb = cl.pawn("pawn_f_black", [6, 5], "Active", "black", 30)
pgb = cl.pawn("pawn_g_black", [6, 6], "Active", "black", 31)
phb = cl.pawn("pawn_h_black", [6, 7], "Active", "black", 32)

all_pieces = [rqw, rkw, rqb, rkb]
captured_pieces = []
num_movements = 0

turn = "white"
brd = br.board()
print(brd.squares)

wanted_pos = [3, 0]
piece_to_move = paw


print("**********************************")
print("Turn: ", turn)
print("Number of movements done: ", num_movements)
end_game, num_movements, turn = pm.move_piece(piece_to_move, wanted_pos,
                                              brd, all_pieces, num_movements, turn, captured_pieces)
pp = gui.convert_simbols_to_letter(brd)
print(gui.ascii_draw_chess_position(pp.flatten()))
print("**********************************")
print("Turn: ", turn)
print("Number of movements done: ", num_movements)
wanted_pos = [0, 7]
piece_to_move = rkb
end_game, num_movements, turn = pm.move_piece(piece_to_move, wanted_pos,
                                              brd, all_pieces, num_movements, turn, captured_pieces)

print("**********************************")
print("Turn: ", turn)
print("Number of movements done: ", num_movements)
wanted_pos = [0, 2]
piece_to_move = bqw
end_game, num_movements, turn = pm.move_piece(piece_to_move, wanted_pos,
                                              brd, all_pieces, num_movements, turn, captured_pieces)
gui.convert_simbols_to_letter(brd)
print("**********************************")
print("Turn: ", turn)
print("Number of movements done: ", num_movements)
wanted_pos = [5, 2]
piece_to_move = qb
end_game, num_movements, turn = pm.move_piece(piece_to_move, wanted_pos,
                                              brd, all_pieces, num_movements, turn, captured_pieces)
gui.convert_simbols_to_letter(brd)
print("**********************************")
print("Turn: ", turn)
wanted_pos = [0, 4]
piece_to_move = kkb
end_game, num_movements, turn = pm.move_piece(piece_to_move, wanted_pos,
                                              brd, all_pieces, num_movements, turn, captured_pieces)
gui.convert_simbols_to_letter(brd)
print("**********************************")
print("Turn: ", turn)
