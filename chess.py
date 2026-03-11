"""Logique minimale du jeu d'echec pour l'exemple mini-chess.
Fichier simple, non exhaustif, conçu pour l'usage pédagogique / demo.
"""
from copy import deepcopy

FILES = 'abcdefgh'
RANKS = '12345678'

class Piece:
    def __init__(self, kind, color):
        self.kind = kind  # 'P','R','N','B','Q','K'
        self.color = color  # 'w' or 'b'

    def symbol(self):
        return self.kind if self.color == 'w' else self.kind.lower()

    def __repr__(self):
        return f"{self.color}{self.kind}"

class Board:
    def __init__(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.to_move = 'w'
        self.setup()

    def setup(self):
        # Pawns
        for i in range(8):
            self.board[6][i] = Piece('P','w')
            self.board[1][i] = Piece('P','b')
        # Rooks
        self.board[7][0] = Piece('R','w')
        self.board[7][7] = Piece('R','w')
        self.board[0][0] = Piece('R','b')
        self.board[0][7] = Piece('R','b')
        # Knights
        self.board[7][1] = Piece('N','w')
        self.board[7][6] = Piece('N','w')
        self.board[0][1] = Piece('N','b')
        self.board[0][6] = Piece('N','b')
        # Bishops
        self.board[7][2] = Piece('B','w')
        self.board[7][5] = Piece('B','w')
        self.board[0][2] = Piece('B','b')
        self.board[0][5] = Piece('B','b')
        # Queens
        self.board[7][3] = Piece('Q','w')
        self.board[0][3] = Piece('Q','b')
        # Kings
        self.board[7][4] = Piece('K','w')
        self.board[0][4] = Piece('K','b')

    def in_bounds(self, r, f):
        return 0 <= r < 8 and 0 <= f < 8

    def get(self, square):
        r,f = self.square_to_coord(square)
        return self.board[r][f]

    def set(self, square, piece):
        r,f = self.square_to_coord(square)
        self.board[r][f] = piece

    def square_to_coord(self, sq):
        if len(sq) != 2:
            raise ValueError('Bad square')
        file = FILES.index(sq[0])
        rank = RANKS.index(sq[1])
        # convert to board row/col: rank '8' -> row 0
        row = 8 - (rank + 1)
        col = file
        return row, col

    def coord_to_square(self, row, col):
        return f"{FILES[col]}{8-row}"

    def is_empty(self, row, col):
        return self.board[row][col] is None

    def moves_for_piece(self, row, col):
        p = self.board[row][col]
        if not p:
            return []
        moves = []
        if p.kind == 'P':
            dir = -1 if p.color == 'w' else 1
            # one step
            r1 = row + dir
            if self.in_bounds(r1, col) and self.is_empty(r1, col):
                moves.append((r1,col))
                # two steps from starting
                start_row = 6 if p.color == 'w' else 1
                r2 = row + (2*dir)
                if row == start_row and self.in_bounds(r2,col) and self.is_empty(r2,col):
                    moves.append((r2,col))
            # captures
            for dc in (-1,1):
                c1 = col + dc
                if self.in_bounds(r1, c1) and not self.is_empty(r1,c1):
                    target = self.board[r1][c1]
                    if target.color != p.color:
                        moves.append((r1,c1))
        elif p.kind == 'N':
            deltas = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]
            for dr,dc in deltas:
                r1,c1 = row+dr, col+dc
                if self.in_bounds(r1,c1):
                    t = self.board[r1][c1]
                    if t is None or t.color != p.color:
                        moves.append((r1,c1))
        elif p.kind in ('B','R','Q'):
            directions = []
            if p.kind in ('B','Q'):
                directions += [(-1,-1),(-1,1),(1,-1),(1,1)]
            if p.kind in ('R','Q'):
                directions += [(-1,0),(1,0),(0,-1),(0,1)]
            for dr,dc in directions:
                r1,c1 = row+dr, col+dc
                while self.in_bounds(r1,c1):
                    t = self.board[r1][c1]
                    if t is None:
                        moves.append((r1,c1))
                    else:
                        if t.color != p.color:
                            moves.append((r1,c1))
                        break
                    r1 += dr; c1 += dc
        elif p.kind == 'K':
            for dr in (-1,0,1):
                for dc in (-1,0,1):
                    if dr==0 and dc==0: continue
                    r1,c1 = row+dr, col+dc
                    if self.in_bounds(r1,c1):
                        t = self.board[r1][c1]
                        if t is None or t.color != p.color:
                            moves.append((r1,c1))
        return moves

    def legal_moves_from(self, sq):
        try:
            row,col = self.square_to_coord(sq)
        except ValueError:
            return []
        p = self.board[row][col]
        if not p or p.color != self.to_move:
            return []
        coords = self.moves_for_piece(row,col)
        return [self.coord_to_square(r,c) for r,c in coords]

    def make_move(self, from_sq, to_sq):
        # returns True if move applied, False otherwise
        try:
            fr,fc = self.square_to_coord(from_sq)
            tr,tc = self.square_to_coord(to_sq)
        except ValueError:
            return False, 'Mauvais format de case'
        p = self.board[fr][fc]
        if not p:
            return False, 'Pas de piece a la case de depart'
        if p.color != self.to_move:
            return False, "Ce n'est pas le tour de cette couleur"
        legal = self.moves_for_piece(fr,fc)
        if (tr,tc) not in legal:
            return False, 'Coup illegal pour cette piece'
        # apply
        captured = self.board[tr][tc]
        self.board[tr][tc] = p
        self.board[fr][fc] = None
        # pawn promotion
        if p.kind == 'P':
            if (p.color == 'w' and tr == 0) or (p.color == 'b' and tr == 7):
                self.board[tr][tc] = Piece('Q', p.color)
        # swap turn
        self.to_move = 'b' if self.to_move == 'w' else 'w'
        return True, 'Ok'

    def render(self):
        lines = []
        for r in range(8):
            row = self.board[r]
            parts = []
            for c in range(8):
                p = row[c]
                parts.append(p.symbol() if p else '.')
            lines.append(f"{8-r}  " + ' '.join(parts))
        lines.append('   ' + ' '.join(list(FILES)))
        return '\n'.join(lines)

    def find_kings(self):
        kings = {'w':None,'b':None}
        for r in range(8):
            for c in range(8):
                p = self.board[r][c]
                if p and p.kind=='K':
                    kings[p.color] = (r,c)
        return kings

    def copy(self):
        return deepcopy(self)


if __name__ == '__main__':
    b = Board()
    print(b.render())

