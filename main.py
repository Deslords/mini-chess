"""Interface CLI minimale pour jouer a mini-chess.
Usage: python3 main.py
Coup format: e2e4
"""
from chess import Board


def main():
    board = Board()
    print('Bienvenue sur mini-chess !')
    while True:
        print('\n' + board.render())
        print(f"Tour: {'Blancs' if board.to_move=='w' else 'Noirs'}")
        cmd = input('Entrez un coup (e2e4) ou "quit": ').strip()
        if cmd.lower() in ('quit','exit'):
            print('Au revoir')
            break
        if len(cmd) != 4:
            print('Format invalide. Utilisez e2e4.')
            continue
        from_sq = cmd[0:2]
        to_sq = cmd[2:4]
        ok,msg = board.make_move(from_sq,to_sq)
        if not ok:
            print('Erreur:', msg)
        else:
            # very simple: continue
            pass

if __name__ == '__main__':
    main()
