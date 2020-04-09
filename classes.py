# Define classes

import numpy as np
from pieces_movement_functions import square_attacked
from pieces_movement_functions import get_position


class piece():

    def __init__(self, name, current_position, status, color, symbol):
        self.name = name
        self.current_position = current_position
        self.status = "Active"
        self.color = color
        self.symbol = symbol

    def get_color(self, symbol):
        if symbol in range(1, 17) or symbol in range(400, 700):
            return("white")
        elif symbol in range(17, 33) or symbol in range(700, 1000):
            return("black")

    def new_position(self, new_position, board_status, is_castling_bool, castling_type):
        print("Current Position: ", self.current_position)
        print("Wanted New Position: ", new_position)
        if not is_castling_bool:
            self.old_position = self.current_position
            self.current_position = new_position
            print("New Position: ", self.current_position)
        elif is_castling_bool:
            print("Castling: ", castling_type)
            if castling_type == "king_white_king_side":
                self.old_position = self.current_position
                if self.name == "rook_king_white":
                    self.current_position = [0, 5]
                elif self.name == "king_white":
                    self.current_position = new_position
            elif castling_type == "king_white_queen_side":
                self.old_position = self.current_position
                if self.name == "rook_queen_white":
                    self.current_position = [0, 3]
                elif self.name == "king_white":
                    self.current_position = new_position
            elif castling_type == "king_black_king_side":
                self.old_position = self.current_position
                if self.name == "rook_king_black":
                    self.current_position = [7, 5]
                elif self.name == "king_black":
                    self.current_position = new_position
            elif castling_type == "king_black_queen_side":
                self.old_position = self.current_position
                if self.name == "rook_queen_black":
                    self.current_position = [7, 3]
                elif self.name == "king_black":
                    self.current_position = new_position
        return(self.old_position, self.current_position)

    def new_pos_avoids_check(self, turn, movements, num_movements, brd, new_position, is_enpassant_bool, castling_type, is_castling_bool, is_a_promotion_bool, promoted_piece):
        import copy

        aux_board = copy.deepcopy(brd)
        aux_board.update_board(self.current_position, new_position, turn,
                               is_enpassant_bool, self.symbol, castling_type, is_castling_bool, is_a_promotion_bool, promoted_piece)
        if turn == "white":
            king_symbol = 5
        else:
            king_symbol = 29
        pos_king = get_position(king_symbol, aux_board)
        king_in_check_bool = square_attacked(
            turn, pos_king, movements, num_movements, aux_board)
        print("Movement avoids check?:", not king_in_check_bool)
        return(not king_in_check_bool)

    @classmethod
    def position_within_board(cls, position):
        return((0 <= position[0] < 8) & (0 <= position[1] < 8))

    @classmethod
    def position_empty(cls, position, board_status):
        return(board_status[position[0], position[1]] == 0)


class rook(piece):

    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def positions_inbetween(self, new_position, board_status):
        # TODO: This can be simplified to look for coordinates between two pieces and find they are 0. For ALL PIECES one function
        # Check if there are pieces between current and new position:
        is_horitzontal = new_position[0] == self.current_position[0]
        if is_horitzontal:
            # min and max in order range() to work properly
            first = min(new_position[1], self.current_position[1])
            second = max(new_position[1], self.current_position[1])
            # bool_seq will only be True at end of loop if all squares are 0:
            bool_seq = True
            for i in range(first+1, second):
                bool_seq = bool_seq * \
                    (board_status[self.current_position[0], i] == 0)
            return(bool_seq)
        else:
            # min and max in order range() to work properly
            first = min(new_position[0], self.current_position[0])
            second = max(new_position[0], self.current_position[0])
            bool_seq = True
            for i in range(first+1, second):
                bool_seq = bool_seq * \
                    (board_status[i, self.current_position[1]] == 0)
            return(bool_seq)

    def new_position_posible(self, new_position, board_status, movements, num_movements, brd):
        # Check iw movement can be done
        self.piece_active_bool = self.status == "Active"
        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The rook movement is possible? :", self.boundaries_bool)
            return(self.piece_active_bool & self.boundaries_bool)
        else:
            # Define Rook movements:
            # If one of two coordinates are equal, it means it's moving vertically or horitzontally correctly:
            self.rook_movement_bool = (new_position[0] == self.current_position[0]) or (
                new_position[1] == self.current_position[1])
            # Are there pieces inbetween two positions?
            self.positions_inbetween_bool = self.positions_inbetween(
                new_position, board_status)
            # Is the objective square empty or owned by a piece of different color?
            if super().position_empty(new_position, board_status):
                self.pieces_different_colors_bool = True
            else:
                self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                ).get_color(board_status[self.current_position[0], self.current_position[1]])
            print("** Movement belongs to piece? :", self.rook_movement_bool)
            print("** Is the path free? :", self.positions_inbetween_bool)
            print("** Pieces are of different color? :",
                  self.pieces_different_colors_bool)
            return(self.piece_active_bool & self.rook_movement_bool & self.positions_inbetween_bool & self.pieces_different_colors_bool)


class knight(piece):
    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def new_position_posible(self, new_position, board_status, movements, num_movements, brd):
        # Check iw movement can be done
        # Is the movement within board boundaries?
        self.piece_active_bool = self.status == "Active"
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The knight movement is possible? :", self.boundaries_bool)
            return(self.piece_active_bool & self.boundaries_bool)
        else:
            # Define Knight movements:
            # Available movements:
            self.available_coord = [[1, 2], [2, 1], [-1, 2],
                                    [-2, 1], [1, -2], [2, -1], [-1, -2], [-2, -1]]
            self.knight_movement_bool = False
            for coord in self.available_coord:
                self.knight_movement_bool = self.knight_movement_bool or (new_position[0] == self.current_position[0] + coord[0]
                                                                          ) & (new_position[1] == self.current_position[1] + coord[1])

            # Is the objective square empty or owned by a piece of different color?
            if super().position_empty(new_position, board_status):
                self.pieces_different_colors_bool = True
            else:
                self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                ).get_color(board_status[self.current_position[0], self.current_position[1]])
            print("** Movement belongs to piece? :", self.knight_movement_bool)
            print("** Pieces are of different color? :",
                  self.pieces_different_colors_bool)
            return(self.piece_active_bool & self.knight_movement_bool & self.pieces_different_colors_bool)


class bishop(piece):

    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def positions_inbetween(self, new_position, board_status):
        # TODO: This can be simplified to look for coordinates between two pieces and find they are 0. For ALL PIECES one function
        # Check if there are pieces between current and new position:
        all_x = []
        stepx = 1 if new_position[0] > self.current_position[0] else -1
        for i in range(self.current_position[0] + stepx, new_position[0], stepx):
            all_x.append(i)

        all_y = []
        stepy = 1 if new_position[1] > self.current_position[1] else -1

        for j in range(self.current_position[1] + stepy, new_position[1], stepy):
            all_y.append(j)

        bool_seq = True
        for k in range(0, len(all_x)):
            bool_seq = bool_seq * (board_status[all_x[k], all_y[k]] == 0)

        return(bool_seq)

    def new_position_posible(self, new_position, board_status, movements, num_movements, brd):
        # Check iw movement can be done
        self.piece_active_bool = self.status == "Active"

        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The bishop movement is possible? :", self.boundaries_bool)
            return(self.piece_active_bool & self.boundaries_bool)
        else:
            # Define bishop movements:
            # Dist in x == Dist in y, in absolute.
            self.bishop_movement_bool = abs(
                new_position[0] - self.current_position[0]) == abs(new_position[1] - self.current_position[1])
            # Are there pieces inbetween two positions? Check only if movement is posible!!
            if self.bishop_movement_bool:
                self.positions_inbetween_bool = self.positions_inbetween(
                    new_position, board_status)
            else:
                self.positions_inbetween_bool = False

            # Is the objective square empty or owned by a piece of different color?
            if super().position_empty(new_position, board_status):
                self.pieces_different_colors_bool = True
            else:
                self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                ).get_color(board_status[self.current_position[0], self.current_position[1]])

            print("** Movement belongs to piece? :", self.bishop_movement_bool)
            print("** Is the path free? :", self.positions_inbetween_bool)
            print("** Pieces are of different color? :",
                  self.pieces_different_colors_bool)
            return(self.piece_active_bool & self.bishop_movement_bool & self.positions_inbetween_bool & self.pieces_different_colors_bool)


class queen(piece):

    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def positions_inbetween(self, new_position, board_status):
        # TODO: This can be simplified to look for coordinates between two pieces and find they are 0. For ALL PIECES one function
        # Check if there are pieces between current and new position:
        # First we check if it moves like a rook or like a bishop , and apply its algorithm:
        self.is_rook_like_move = (new_position[0] == self.current_position[0]) or (
            new_position[1] == self.current_position[1])
        if self.is_rook_like_move:
            is_horitzontal = new_position[0] == self.current_position[0]
            if is_horitzontal:
                # min and max in order rnage() to work properly
                first = min(new_position[1], self.current_position[1])
                second = max(new_position[1], self.current_position[1])
                # bool_seq will only be True at end of loop if all squares are 0:
                bool_seq = True
                for i in range(first+1, second):
                    bool_seq = bool_seq * \
                        (board_status[self.current_position[0], i] == 0)
                return(bool_seq)
            else:
                # min and max in order rnage() to work properly
                first = min(new_position[0], self.current_position[0])
                second = max(new_position[0], self.current_position[0])
                bool_seq = True
                for i in range(first+1, second):
                    bool_seq = bool_seq * \
                        (board_status[i, self.current_position[1]] == 0)
            return(bool_seq)
        else:
            # min and max in order range() to work properly
            all_x = []
            stepx = 1 if new_position[0] > self.current_position[0] else -1
            for i in range(self.current_position[0] + stepx, new_position[0], stepx):
                all_x.append(i)

            all_y = []
            stepy = 1 if new_position[1] > self.current_position[1] else -1

            for j in range(self.current_position[1] + stepy, new_position[1], stepy):
                all_y.append(j)

            bool_seq = True
            for k in range(0, len(all_x)):
                bool_seq = bool_seq * (board_status[all_x[k], all_y[k]] == 0)

            return(bool_seq)

    def new_position_posible(self, new_position, board_status, movements, num_movements, brd):
        # Check if movement can be done
        self.piece_active_bool = self.status == "Active"
        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The queen movement is possible? :", self.boundaries_bool)
            return(self.piece_active_bool & self.boundaries_bool)
        else:
            # Define queen movements (Rook-like or Bishop-like):
            # Rook: If one of two coordinates are equal, it means it's moving vertically or horitzontally correctly:
            self.queen_rook_like_movement_bool = (new_position[0] == self.current_position[0]) or (
                new_position[1] == self.current_position[1])
            # Bishop:  Dist in x == Dist in y, in absolute.
            self.queen_bishop_like_movement_bool = abs(
                new_position[0] - self.current_position[0]) == abs(new_position[1] - self.current_position[1])
            # move ok if Rook OR Bishop like movement:
            self.queen_movement_bool = self.queen_rook_like_movement_bool or self.queen_bishop_like_movement_bool

            # Are there pieces inbetween two positions? Check only if movement is posible!!
            if self.queen_movement_bool:
                self.positions_inbetween_bool = self.positions_inbetween(
                    new_position, board_status)
            else:
                self.positions_inbetween_bool = False

            # Is the objective square empty or owned by a piece of different color?
            if super().position_empty(new_position, board_status):
                self.pieces_different_colors_bool = True
            else:
                self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                ).get_color(board_status[self.current_position[0], self.current_position[1]])
            print("** Movement belongs to piece? :", self.queen_movement_bool)
            print("** Is the path free? :", self.positions_inbetween_bool)
            print("** Pieces are of different color? :",
                  self.pieces_different_colors_bool)
            return(self.piece_active_bool & self.queen_movement_bool & self.positions_inbetween_bool & self.pieces_different_colors_bool)


class king_white(piece):
    from pieces_movement_functions import square_attacked

    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def is_castling(self, new_position, board_status, movements, num_movements, brd):
        if (self.symbol == 5) & (new_position[1] == 6):
            self.castling_type = "king_white_king_side"
            # Rule 1: King has not previous moves:
            self.no_previous_king_moves_bool = not (
                self.symbol in movements["piece"].values)
            # Rule 2: Rook has not previous moves:
            self.no_previous_rook_moves_bool = not (
                8 in movements["piece"].values)
            # Rule 3: Rook exists (is active)
            self.rook_exists_bool = (8 in board_status)
            # Rule 4: King and rook path is free
            self.path_empty = (board_status[0,
                                            5] == 0) & (board_status[0, 6] == 0)
            # Rule 5: King path is not attacked
            self.path_free_bool = (not square_attacked(self.color, [0, 5], movements, num_movements, brd)) & (
                not square_attacked(self.color, [0, 6], movements, num_movements, brd))
            # Rule 6: King is not in check
            self.not_in_check = not square_attacked(
                self.color, [0, 4], movements, num_movements, brd)
            return(self.castling_type, self.no_previous_king_moves_bool & self.no_previous_rook_moves_bool & self.rook_exists_bool & self.path_empty & self.path_free_bool & self.not_in_check)

        elif (self.symbol == 5) & (new_position[1] == 2):
            self.castling_type = "king_white_queen_side"
            # Rule 1: King has not previous moves:
            self.no_previous_king_moves_bool = not (
                self.symbol in movements["piece"].values)
            # Rule 2: Rook has not previous moves:
            self.no_previous_rook_moves_bool = not (
                1 in movements["piece"].values)
            # Rule 3: Rook exists (is active)
            self.rook_exists_bool = (1 in board_status)
            # Rule 4: King and rook path is free
            self.path_empty = (board_status[0,
                                            1] == 0) & (board_status[0, 2] == 0) & (board_status[0, 3] == 0)
            # Rule 5: King path is not attacked
            self.path_free_bool = (not square_attacked(self.color, [0, 2], movements, num_movements, brd)) & (
                not square_attacked(self.color, [0, 3], movements, num_movements, brd))
            # Rule 6: King is not in check
            self.not_in_check = not square_attacked(
                self.color, [0, 4], movements, num_movements, brd)

            return(self.castling_type, self.no_previous_king_moves_bool & self.no_previous_rook_moves_bool & self.rook_exists_bool & self.path_empty & self.path_free_bool & self.not_in_check)

        return("", False)

    def new_position_posible(self, new_position, board_status, movements, num_movements, brd):
        # Check iw movement can be done
        self.piece_active_bool = self.status == "Active"

        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The king movement is possible? :", self.boundaries_bool)
            return(self.piece_active_bool & self.boundaries_bool)
        else:
            # Define king movements: Only one square movement is possible if not castling:
            self.trying_castling_bool = (new_position[0] - self.current_position[0] == 0) & (abs(
                new_position[1] - self.current_position[1]) == 2)  # movement is lateral and dist == 2
            if not self.trying_castling_bool:
                self.king_movement_bool = (abs(new_position[0] - self.current_position[0]) in [
                    0, 1]) and (abs(new_position[1] - self.current_position[1]) in [0, 1])

                # Are there pieces inbetween two positions? not need to check
                self.positions_inbetween_bool = True

                # Is the objective square empty or owned by a piece of different color?
                if super().position_empty(new_position, board_status):
                    self.pieces_different_colors_bool = True
                else:
                    self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                    ).get_color(board_status[self.current_position[0], self.current_position[1]])
                print("** Movement belongs to piece? :",
                      self.king_movement_bool)
                print("** Is the path free? :", self.positions_inbetween_bool)
                print("** Pieces are of different color? :",
                      self.pieces_different_colors_bool)
                return(self.piece_active_bool & self.king_movement_bool & self.positions_inbetween_bool & self.pieces_different_colors_bool)
            elif self.trying_castling_bool:
                print("Trying Castling")
                __, is_castling_bool = self.is_castling(
                    new_position, board_status, movements, num_movements, brd)
                return(self.piece_active_bool & is_castling_bool)


class king_black(piece):
    from pieces_movement_functions import square_attacked

    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def is_castling(self, new_position, board_status, movements, num_movements, brd):
        if (self.symbol == 29) & (new_position[1] == 6):
            self.castling_type = "king_black_king_side"
            # Rule 1: King has not previous moves:
            self.no_previous_king_moves_bool = not (
                self.symbol in movements["piece"].values)
            # Rule 2: Rook has not previous moves:
            self.no_previous_rook_moves_bool = not (
                32 in movements["piece"].values)
            # Rule 3: Rook exists (is active)
            self.rook_exists_bool = (32 in board_status)
            # Rule 4: King and rook path is free
            self.path_empty = (board_status[7,
                                            5] == 0) & (board_status[7, 6] == 0)
            # Rule 5: King path is not attacked
            self.path_free_bool = (not square_attacked(self.color, [7, 5], movements, num_movements, brd)) & (
                not square_attacked(self.color, [7, 6], movements, num_movements, brd))
            # Rule 6: King is not in check
            self.not_in_check = not square_attacked(
                self.color, [7, 4], movements, num_movements, brd)
            return(self.castling_type, self.no_previous_king_moves_bool & self.no_previous_rook_moves_bool & self.rook_exists_bool & self.path_empty & self.path_free_bool & self.not_in_check)

        elif (self.symbol == 29) & (new_position[1] == 2):
            self.castling_type = "king_black_queen_side"
            # Rule 1: King has not previous moves:
            self.no_previous_king_moves_bool = not (
                self.symbol in movements["piece"].values)
            # Rule 2: Rook has not previous moves:
            self.no_previous_rook_moves_bool = not (
                25 in movements["piece"].values)
            # Rule 3: Rook exists (is active)
            self.rook_exists_bool = (25 in board_status)
            # Rule 4: King and rook path is free
            self.path_empty = (board_status[7,
                                            1] == 0) & (board_status[7, 2] == 0) & (board_status[7, 3] == 0)
            # Rule 5: King path is not attacked
            self.path_free_bool = (not square_attacked(self.color, [7, 2], movements, num_movements, brd)) & (
                not square_attacked(self.color, [7, 3], movements, num_movements, brd))
            # Rule 6: King is not in check
            self.not_in_check = not square_attacked(
                self.color, [7, 4], movements, num_movements, brd)

            return(self.castling_type, self.no_previous_king_moves_bool & self.no_previous_rook_moves_bool & self.rook_exists_bool & self.path_empty & self.path_free_bool & self.not_in_check)

        return("", False)

    def new_position_posible(self, new_position, board_status, movements, num_movements, brd):
        # Check iw movement can be done
        self.piece_active_bool = self.status == "Active"

        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The king movement is possible? :", self.boundaries_bool)
            return(self.piece_active_bool & self.boundaries_bool)
        else:
            # Define king movements: Only one square movement is possible if not castling:
            self.trying_castling_bool = (new_position[0] - self.current_position[0] == 0) & (abs(
                new_position[1] - self.current_position[1]) == 2)  # movement is lateral and dist == 2
            if not self.trying_castling_bool:
                self.king_movement_bool = (abs(new_position[0] - self.current_position[0]) in [
                    0, 1]) and (abs(new_position[1] - self.current_position[1]) in [0, 1])

                # Are there pieces inbetween two positions? not need to check
                self.positions_inbetween_bool = True

                # Is the objective square empty or owned by a piece of different color?
                if super().position_empty(new_position, board_status):
                    self.pieces_different_colors_bool = True
                else:
                    self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                    ).get_color(board_status[self.current_position[0], self.current_position[1]])
                print("** Movement belongs to piece? :",
                      self.king_movement_bool)
                print("** Is the path free? :", self.positions_inbetween_bool)
                print("** Pieces are of different color? :",
                      self.pieces_different_colors_bool)
                return(self.piece_active_bool & self.king_movement_bool & self.positions_inbetween_bool & self.pieces_different_colors_bool)
            elif self.trying_castling_bool:
                print("Trying Castling")
                __, is_castling_bool = self.is_castling(
                    new_position, board_status, movements, num_movements, brd)
                return(self.piece_active_bool & is_castling_bool)


class pawn(piece):

    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def is_enpassant(self, new_position, board_status, movements, num_movements):
        if self.color == "white":
            # pawn in row 4
            self.position_in_4_bool = self.current_position[0] == 4
            # check if it's trying to capture:
            self.is_trying_capture_bool = (new_position[0] == self.current_position[0] + 1) & (
                (new_position[1] == self.current_position[1] + 1) or (new_position[1] == self.current_position[1] - 1))
            # initilize aoerture befor to fales
            self.aperture_before_bool = False
            if self.is_trying_capture_bool:
                # if new position is empty, check if it's enpassant:
                if super().position_empty(new_position, board_status):
                    # Is there a pawn  apperture before?
                    self.prev_mov_piece = movements.loc[num_movements, "piece"]
                    self.prev_mov_distance = movements.loc[num_movements,
                                                           "curr_row"] - movements.loc[num_movements, "prev_row"]
                    self.aperture_before_bool = (self.prev_mov_piece in range(
                        17, 25)) & (self.prev_mov_distance == -2)
                    print("Is it an enpasssant move?",
                          self.aperture_before_bool)
            return(self.position_in_4_bool & self.is_trying_capture_bool & self.aperture_before_bool)
        elif self.color == "black":
            # pawn in row 3
            self.position_in_3_bool = self.current_position[0] == 3
            # check if it's trying to capture:
            self.is_trying_capture_bool = (new_position[0] == self.current_position[0] - 1) & (
                (new_position[1] == self.current_position[1] + 1) or (new_position[1] == self.current_position[1] - 1))
            # initilize aoerture befor to fales
            self.aperture_before_bool = False
            if self.is_trying_capture_bool:
                # if new position is empty, check if it's enpassant:
                if super().position_empty(new_position, board_status):
                    # Is there a pawn  apperture before?
                    self.prev_mov_piece = movements.loc[num_movements, "piece"]
                    self.prev_mov_distance = movements.loc[num_movements,
                                                           "curr_row"] - movements.loc[num_movements, "prev_row"]
                    self.aperture_before_bool = (self.prev_mov_piece in range(
                        9, 17)) & (self.prev_mov_distance == 2)
                    print("Is it an enpasssant move?",
                          self.aperture_before_bool)
            return(self.position_in_3_bool & self.is_trying_capture_bool & self.aperture_before_bool)

    def new_position_posible(self, new_position, board_status, movements, num_movements, brd):
        # Check iw movement can be done
        self.piece_active_bool = self.status == "Active"

        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The pawn movement is possible? :", self.boundaries_bool)
            return(self.piece_active_bool & self.boundaries_bool)
        else:
            # Define pawn movements:
            if self.color == "white":
                # check if it's trying to capture:
                self.is_trying_capture_bool = (new_position[0] == self.current_position[0] + 1) & (
                    (new_position[1] == self.current_position[1] + 1) or (new_position[1] == self.current_position[1] - 1))
                if self.is_trying_capture_bool:
                    if super().position_empty(new_position, board_status):
                        # if new position is empty, capture  possible only if is enpassant:
                        self.is_enpassant_bool = self.is_enpassant(
                            new_position, board_status, movements, num_movements)
                        return(self.piece_active_bool & self.is_enpassant_bool)
                    else:
                        # capture only possible if objective square is occupied by dif color piece:
                        self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                        ).get_color(board_status[self.current_position[0], self.current_position[1]])
                        self.capture_posible_bool = self.pieces_different_colors_bool
                        return(self.piece_active_bool & self.capture_posible_bool)
                else:  # if it is not trying to capture:
                    # moves only forward
                    self.moves_forward_bool = (new_position[0] > self.current_position[0]) & (
                        new_position[1] == self.current_position[1])
                    # Is the objective square empty?(can't be occupupied as capture is diagonal)
                    # With this, we are sure that when apply capture function we are only capturing if it is a capture movement
                    self.position_empty_bool = super().position_empty(new_position, board_status)
                    print(
                        "Pawn_ not a capture; Is the target square empty? ", self.position_empty_bool)
                    # check it moves only in y and one step forward or 2 if first move:
                    if self.current_position[0] == 1:
                        # moves only 1 or 2 and forward
                        self.move_1_or_2_bool = (
                            new_position[0] - self.current_position[0]) in [1, 2]
                        self.move_vert_forward_bool = new_position[1] == self.current_position[1]
                        # to move 2, no pieces in between:
                        if new_position[0] - self.current_position[0] == 2:
                            self.pos_to_check = [
                                new_position[0] - 1, new_position[1]]
                            self.move_2_posible_bool = super().position_empty(self.pos_to_check, board_status)
                            return(self.piece_active_bool & self.move_1_or_2_bool & self.move_vert_forward_bool & self.position_empty_bool & self.move_2_posible_bool & self.moves_forward_bool)
                        else:
                            return(self.piece_active_bool & self.move_1_or_2_bool & self.move_vert_forward_bool & self.position_empty_bool & self.moves_forward_bool)
                    elif self.current_position[0] != 1:
                        self.move_1_bool = (
                            new_position[0] - self.current_position[0]) == 1
                    return(self.piece_active_bool & self.position_empty_bool & self.moves_forward_bool & self.move_1_bool)
            elif self.color == "black":
                # check if it's trying to capture:
                self.is_trying_capture_bool = (new_position[0] == self.current_position[0] - 1) & (
                    (new_position[1] == self.current_position[1] + 1) or (new_position[1] == self.current_position[1] - 1))
                if self.is_trying_capture_bool:
                    if super().position_empty(new_position, board_status):
                        # if new position is empty, capture  possible only if is enpassant:
                        self.is_enpassant_bool = self.is_enpassant(
                            new_position, board_status, movements, num_movements)
                        return(self.piece_active_bool & self.is_enpassant_bool)
                    else:
                        # capture only possible if objective square is occupied by dif color piece:
                        self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                        ).get_color(board_status[self.current_position[0], self.current_position[1]])
                        self.capture_posible_bool = self.pieces_different_colors_bool
                        return(self.piece_active_bool & self.capture_posible_bool)
                else:  # if it is not trying to capture:
                    # moves only forward
                    self.moves_forward_bool = (new_position[0] < self.current_position[0]) & (
                        new_position[1] == self.current_position[1])
                    # Is the objective square empty?(can't be occupupied as capture is diagonal)
                    # With this, we are sure that when apply capture function we are only capturing if it is a capture movement
                    self.position_empty_bool = super().position_empty(new_position, board_status)
                    print(
                        "Pawn_ not a capture; Is the target square empty? ", self.position_empty_bool)
                    # check it moves only in y and one step forward or 2 if first move:
                    if self.current_position[0] == 6:
                        # moves only 1 or 2 and forward
                        self.move_1_or_2_bool = (
                            new_position[0] - self.current_position[0]) in [-1, -2]
                        self.move_vert_forward_bool = new_position[1] == self.current_position[1]
                        # to move 2, no pieces in between:
                        if new_position[0] - self.current_position[0] == -2:
                            self.pos_to_check = [
                                new_position[0] + 1, new_position[1]]
                            self.move_2_posible_bool = super().position_empty(self.pos_to_check, board_status)
                            return(self.piece_active_bool & self.move_1_or_2_bool & self.move_vert_forward_bool & self.position_empty_bool & self.move_2_posible_bool & self.moves_forward_bool)
                        else:
                            return(self.piece_active_bool & self.move_1_or_2_bool & self.move_vert_forward_bool & self.position_empty_bool & self.moves_forward_bool)
                    elif self.current_position[0] != 6:
                        self.move_1_bool = (
                            new_position[0] - self.current_position[0]) == -1
                    return(self.piece_active_bool & self.position_empty_bool & self.moves_forward_bool & self.move_1_bool)
                # if self.current_position[0] == 6:
                #     # moves only in y
                #     self.move_vertical_bool = new_position[1] == self.current_position[1]
                #     # moves only 1 or 2 and forward
                #     self.move_1_or_2_bool = (
                #         new_position[0] - self.current_position[0]) in [-1, -2]
                #     # target square is empty:
                #     self.position_empty_bool = super().position_empty(new_position, board_status)
                #     # to move 2, no pieces in between:
                #     if new_position[0] - self.current_position[0] == - 2:
                #         self.pos_to_check = [
                #             new_position[0] + 1, new_position[1]]
                #         self.move_2_posible_bool = super().position_empty(self.pos_to_check, board_status)
                #         return(self.move_vertical_bool & self.move_1_or_2_bool & self.position_empty_bool & self.move_2_posible_bool)
                #     else:
                #         return(self.move_vertical_bool & self.position_empty_bool & self.move_1_or_2_bool)

                # else:
                #     # moves only forward
                #     self.moves_forward = new_position[0] < self.current_position[0]
                #     # check if it's trying to capture:
                #     self.is_trying_capture_bool = (new_position[0] == self.current_position[0] - 1) & (
                #         (new_position[1] == self.current_position[1] + 1) or (new_position[1] == self.current_position[1] - 1))
                #     if self.is_trying_capture_bool:
                #         if super().position_empty(new_position, board_status):  # if new position is empty, capture not possible
                #             # if new position is empty, capture  possible only if is enpassant:
                #             self.is_enpassant_bool = self.is_enpassant(
                #                 new_position, board_status, movements, num_movements)
                #             return(self.is_enpassant_bool)
                #         else:
                #             # capture only possible if objective square is occupied by dif color piece:
                #             self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                #             ).get_color(board_status[self.current_position[0], self.current_position[1]])
                #             self.capture_posible_bool = self.pieces_different_colors_bool
                #             return(self.capture_posible_bool)
                #     else:  # if it is not trying to capture:
                #         # Is the objective square empty?(can't be occupupied as capture is diagonal)
                #         # With this, we are sure that when apply capture function we are only capturing if it is a capture movement
                #         self.position_empty_bool = super().position_empty(new_position, board_status)
                #         # check it moves only in y and one step forward:
                #         self.move_one_vert_forward = (new_position[1] == self.current_position[1]) & (
                #             new_position[0] - self.current_position[0]) == -1
                #         return(self.position_empty_bool & self.move_one_vert_forward)
