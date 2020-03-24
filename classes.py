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
