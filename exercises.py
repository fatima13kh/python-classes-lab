class Game:
    def __init__(self):
        self.turn = 'X'  # X goes first
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }

    def print_board(self):
        """Visualize the current state of the game board"""
        b = self.board
        print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        """Update users about the current game status"""
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        """Consolidate rendering of board and messages"""
        self.print_board()
        self.print_message()

    def get_move(self):
        """Handle player input and validate it"""
        valid_moves = ['a1', 'a2', 'a3', 'b1', 'b2', 'b3', 'c1', 'c2', 'c3']
        
        while True:
            move = input(f"Enter a valid move (example: A1): ").lower()
            
            # Check if move is in valid format
            if move not in valid_moves:
                print("Invalid move! Please enter a move like A1, B2, C3, etc.")
                continue
            
            # Check if space is already occupied
            if self.board[move] is not None:
                print("That space is already taken! Choose another one.")
                continue
            
            # Valid move found
            return move

    def check_for_winner(self):
        """Check all possible winning combinations"""
        b = self.board
        
        # Check rows
        winning_combinations = [
            # Rows
            ['a1', 'b1', 'c1'],
            ['a2', 'b2', 'c2'],
            ['a3', 'b3', 'c3'],
            # Columns
            ['a1', 'a2', 'a3'],
            ['b1', 'b2', 'b3'],
            ['c1', 'c2', 'c3'],
            # Diagonals
            ['a1', 'b2', 'c3'],
            ['a3', 'b2', 'c1']
        ]
        
        for combo in winning_combinations:
            if (b[combo[0]] is not None and 
                b[combo[0]] == b[combo[1]] == b[combo[2]]):
                self.winner = b[combo[0]]
                return True
        return False

    def check_for_tie(self):
        """Check if the game ended in a tie"""
        # Check if all spaces are filled and there's no winner
        if all(value is not None for value in self.board.values()) and not self.winner:
            self.tie = True
            return True
        return False

    def switch_turn(self):
        """Alternate between players"""
        self.turn = 'O' if self.turn == 'X' else 'X'

    def play_game(self):
        """Main game loop"""
        print("Welcome to Tic-Tac-Toe!")
        print("Shall we play a game?")
        
        # Game loop continues until there's a winner or tie
        while not self.winner and not self.tie:
            self.render()
            move = self.get_move()
            
            # Update board with player's move
            self.board[move] = self.turn
            
            # Check for winner or tie
            self.check_for_winner()
            self.check_for_tie()
            
            # Switch turns if game is still ongoing
            if not self.winner and not self.tie:
                self.switch_turn()
        
        # Game over shows final state and result
        self.render()


# Create and start the game
if __name__ == "__main__":
    game_instance = Game()
    game_instance.play_game()