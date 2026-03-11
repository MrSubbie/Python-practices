import pygame
import chess

pygame.init()

# Constants
WIDTH, HEIGHT = 800, 800
SQUARE_SIZE = WIDTH // 8

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_BROWN = (240, 217, 181)
DARK_BROWN = (181, 136, 99)
HIGHLIGHT = (0, 255, 0)

# Piece symbols
PIECES = {
    'P': '♙', 'R': '♖', 'N': '♘', 'B': '♗', 'Q': '♕', 'K': '♔',
    'p': '♟', 'r': '♜', 'n': '♞', 'b': '♝', 'q': '♛', 'k': '♚'
}

# Font
font = pygame.font.SysFont('segoeuisymbol', 60)

# Board
board = chess.Board()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chess Game")

selected_square = None
valid_moves = []

def draw_board():
    for row in range(8):
        for col in range(8):
            color = LIGHT_BROWN if (row + col) % 2 == 0 else DARK_BROWN
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_pieces():
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece:
            row, col = divmod(square, 8)
            text = font.render(PIECES[piece.symbol()], True, WHITE if piece.color else BLACK)
            screen.blit(text, (col * SQUARE_SIZE + 10, row * SQUARE_SIZE + 10))

def highlight_moves():
    if selected_square is not None:
        pygame.draw.rect(screen, HIGHLIGHT, (selected_square % 8 * SQUARE_SIZE, selected_square // 8 * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 3)
        for move in valid_moves:
            to_square = move.to_square
            row, col = divmod(to_square, 8)
            pygame.draw.circle(screen, HIGHLIGHT, (col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2), 10)

def get_square_from_mouse(pos):
    x, y = pos
    col = x // SQUARE_SIZE
    row = y // SQUARE_SIZE
    return row * 8 + col

running = True
while running:
    draw_board()
    draw_pieces()
    highlight_moves()
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            square = get_square_from_mouse(event.pos)
            if selected_square is None:
                piece = board.piece_at(square)
                if piece and piece.color == board.turn:
                    selected_square = square
                    valid_moves = [m for m in board.legal_moves if m.from_square == square]
            else:
                move = chess.Move(selected_square, square)
                if move in board.legal_moves:
                    board.push(move)
                    if board.is_checkmate():
                        print("Checkmate!")
                        running = False
                    elif board.is_stalemate():
                        print("Stalemate!")
                        running = False
                    elif board.is_check():
                        print("Check!")
                selected_square = None
                valid_moves = []

pygame.quit()