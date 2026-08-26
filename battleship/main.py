from board.board import draw_board, update_board

def main():
    rounds_left = 3
    while rounds_left > 0:
        print(f"=== * Rounds Left: {rounds_left} * === \n")

        draw_board()
        update_board()

        rounds_left -= 1
    draw_board()
    print(f"=== * Rounds Left: {rounds_left} * ===")
    print("Game over!\n")

if __name__ == "__main__":
    main()
