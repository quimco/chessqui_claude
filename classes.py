# Define classes


class piece():

    def __init__(self, name, current_position, status, color, symbol):
        self.name = name
        self.current_position = current_position
        self.status = "Active"
        self.color = color
        self.symbol = symbol

    def get_color(self, symbol):
        if symbol in range(1, 17):
            return("white")
        return("black")

    def new_position(self, new_position, board_status):
        print("Current Position: ", self.current_position)
        print("Wanted New Position: ", new_position)
        self.old_position = self.current_position
        self.current_position = new_position
        print("New Position: ", self.current_position)
        return(self.old_position, self.current_position)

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

    def new_position_posible(self, new_position, board_status):
        # Check iw movement can be done
        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The rook movement is possible? :", self.boundaries_bool)
            return(self.boundaries_bool)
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
            return(self.rook_movement_bool & self.positions_inbetween_bool & self.pieces_different_colors_bool)


class knight(piece):
    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def new_position_posible(self, new_position, board_status):
        # Check iw movement can be done
        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The knight movement is possible? :", self.boundaries_bool)
            return(self.boundaries_bool)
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
            return(self.knight_movement_bool & self.pieces_different_colors_bool)


class bishop(piece):

    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def positions_inbetween(self, new_position, board_status):
        # TODO: This can be simplified to look for coordinates between two pieces and find they are 0. For ALL PIECES one function
        # Check if there are pieces between current and new position:
        # min and max in order range() to work properly
        first_x = min(new_position[0], self.current_position[0])
        second_x = max(new_position[0], self.current_position[0])
        all_x = []
        for i in range(first_x + 1, second_x):
            all_x.append(i)

        first_y = min(new_position[1], self.current_position[1])
        second_y = max(new_position[1], self.current_position[1])
        all_y = []
        for j in range(first_y + 1, second_y):
            all_y.append(j)

        bool_seq = True
        for k in range(0, len(all_x)):
            bool_seq = bool_seq * (board_status[all_x[k], all_y[k]] == 0)

        return(bool_seq)

    def new_position_posible(self, new_position, board_status):
        # Check iw movement can be done
        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The bishop movement is possible? :", self.boundaries_bool)
            return(self.boundaries_bool)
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
            return(self.bishop_movement_bool & self.positions_inbetween_bool & self.pieces_different_colors_bool)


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
            first_x = min(new_position[0], self.current_position[0])
            second_x = max(new_position[0], self.current_position[0])
            all_x = []
            for i in range(first_x + 1, second_x):
                all_x.append(i)

            first_y = min(new_position[1], self.current_position[1])
            second_y = max(new_position[1], self.current_position[1])
            all_y = []
            for j in range(first_y + 1, second_y):
                all_y.append(j)

            bool_seq = True
            for k in range(0, len(all_x)):
                bool_seq = bool_seq * (board_status[all_x[k], all_y[k]] == 0)

            return(bool_seq)

    def new_position_posible(self, new_position, board_status):
        # Check iw movement can be done
        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The queen movement is possible? :", self.boundaries_bool)
            return(self.boundaries_bool)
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
            return(self.queen_movement_bool & self.positions_inbetween_bool & self.pieces_different_colors_bool)


class king(piece):

    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def new_position_posible(self, new_position, board_status):
        # Check iw movement can be done
        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The king movement is possible? :", self.boundaries_bool)
            return(self.boundaries_bool)
        else:
            # Define king movements: Only one square movement is possible:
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
            print("** Movement belongs to piece? :", self.king_movement_bool)
            print("** Is the path free? :", self.positions_inbetween_bool)
            print("** Pieces are of different color? :",
                  self.pieces_different_colors_bool)
            return(self.king_movement_bool & self.positions_inbetween_bool & self.pieces_different_colors_bool)


class pawn(piece):

    def __init__(self, name, current_position, status, color, symbol):
        super().__init__(name,  current_position, status, color, symbol)

    def new_position_posible(self, new_position, board_status):
        # Check iw movement can be done
        # Is the movement within board boundaries?
        self.boundaries_bool = super().position_within_board(new_position)
        if not(self.boundaries_bool):
            print("The pawn movement is possible? :", self.boundaries_bool)
            return(self.boundaries_bool)
        else:
            # Define pawn movements:
            # They move only vertically:
            # We chave to check color to know if it's in starting position and to move only forward:
            if self.color == "white":
                if self.current_position[0] == 1:
                    # moves only in y
                    self.move_vertical_bool = new_position[1] == self.current_position[1]
                    # moves only 1 or 2 and forward
                    self.move_1_or_2_bool = (
                        new_position[0] - self.current_position[0]) in [1, 2]
                    # target square is empty:
                    self.position_empty_bool = super().position_empty(new_position, board_status)
                    # to move 2, no pieces in between:
                    if new_position[0] - self.current_position[0] == 2:
                        self.pos_to_check = [
                            new_position[0] - 1, new_position[1]]
                        self.move_2_posible_bool = super().position_empty(self.pos_to_check, board_status)
                        return(self.move_vertical_bool & self.move_1_or_2_bool & self.position_empty_bool & self.move_2_posible_bool)
                    else:
                        return(self.move_vertical_bool & self.position_empty_bool & self.move_1_or_2_bool)

                else:
                    # moves only forward
                    self.moves_forward = new_position[0] > self.current_position[0]
                    # check if it's trying to capture:
                    self.is_trying_capture_bool = (new_position[0] == self.current_position[0] + 1) & (
                        (new_position[1] == self.current_position[1] + 1) or (new_position[1] == self.current_position[1] - 1))
                    if self.is_trying_capture_bool:
                        if super().position_empty(new_position, board_status):  # if new position is empty, capture not possible
                            print(
                                "Capture movement. Is the other square empty?: ", False)
                            return(False)
                        else:
                            # capture only possible if objective square is occupied by dif color piece:
                            self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                            ).get_color(board_status[self.current_position[0], self.current_position[1]])
                            self.capture_posible_bool = self.pieces_different_colors_bool
                            print(
                                "Capture movement. Is the other square occupied by enemy color?:", self.capture_posible_bool)
                            return(self.capture_posible_bool)
                    else:  # if it is not trying to capture:
                        # Is the objective square empty?(can't be occupupied as capture is diagonal)
                        # With this, we are sure that when apply capture function we are only capturing if it is a capture movement
                        self.position_empty_bool = super().position_empty(new_position, board_status)
                        print(
                            "Pawn_ not a capture; Is the target square empty? ", self.position_empty_bool)
                        # check it moves only in y and one step forward:
                        self.move_one_vert_forward = (new_position[1] == self.current_position[1]) & (
                            new_position[0] - self.current_position[0]) == 1
                        print("Pawn_ moves verically and one step forward? ",
                              self.move_one_vert_forward)
                        return(self.position_empty_bool & self.move_one_vert_forward)
            elif self.color == "black":
                if self.current_position[0] == 6:
                    # moves only in y
                    self.move_vertical_bool = new_position[1] == self.current_position[1]
                    # moves only 1 or 2 and forward
                    self.move_1_or_2_bool = (
                        new_position[0] - self.current_position[0]) in [-1, -2]
                    # target square is empty:
                    self.position_empty_bool = super().position_empty(new_position, board_status)
                    # to move 2, no pieces in between:
                    if new_position[0] - self.current_position[0] == - 2:
                        self.pos_to_check = [
                            new_position[0] + 1, new_position[1]]
                        self.move_2_posible_bool = super().position_empty(self.pos_to_check, board_status)
                        return(self.move_vertical_bool & self.move_1_or_2_bool & self.position_empty_bool & self.move_2_posible_bool)
                    else:
                        return(self.move_vertical_bool & self.position_empty_bool & self.move_1_or_2_bool)

                else:
                    # moves only forward
                    self.moves_forward = new_position[0] < self.current_position[0]
                    # check if it's trying to capture:
                    self.is_trying_capture_bool = (new_position[0] == self.current_position[0] - 1) & (
                        (new_position[1] == self.current_position[1] + 1) or (new_position[1] == self.current_position[1] - 1))
                    if self.is_trying_capture_bool:
                        if super().position_empty(new_position, board_status):  # if new position is empty, capture not possible
                            print(
                                "Capture movement. Is the other square empty?: ", False)
                            return(False)
                        else:
                            # capture only possible if objective square is occupied by dif color piece:
                            self.pieces_different_colors_bool = super().get_color(board_status[new_position[0], new_position[1]]) != super(
                            ).get_color(board_status[self.current_position[0], self.current_position[1]])
                            self.capture_posible_bool = self.pieces_different_colors_bool
                            print(
                                "Capture movement. Is the other square occupied by enemy color?:", self.capture_posible_bool)
                            return(self.capture_posible_bool)
                    else:  # if it is not trying to capture:
                        # Is the objective square empty?(can't be occupupied as capture is diagonal)
                        # With this, we are sure that when apply capture function we are only capturing if it is a capture movement
                        self.position_empty_bool = super().position_empty(new_position, board_status)
                        print(
                            "Pawn_ not a capture; Is the target square empty? ", self.position_empty_bool)
                        # check it moves only in y and one step forward:
                        self.move_one_vert_forward = (new_position[1] == self.current_position[1]) & (
                            new_position[0] - self.current_position[0]) == -1
                        print("Pawn_ moves verically and one step forward? ",
                              self.move_one_vert_forward)
                        return(self.position_empty_bool & self.move_one_vert_forward)
