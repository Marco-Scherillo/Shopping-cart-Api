import random
import socket

def make_move(board, space, player):
    board[space] = player
    return board

def check_win(board):
    equiv = lambda x, y, z: x == y == z

    for i in range(3):
        if equiv(*board[3*i:3*(i+1)]) or equiv(board[0+i], board[3+i], board[6+i]):
            return True
    
    if equiv(board[0], board[4], board[8]) or equiv(board[2], board[4], board[6]):
        return True
    
    return False

def print_board(board):
    for i in range(3):
        print(" {0} | {1} | {2} ".format(*board[3*i: 3*(i+1)]))
        if i != 2:
            print("---|---|---")
    
    return

def valid_move(board, move):
    # given 
    spaces = set(range(9))
    if move not in set(map(str, spaces)):
        # if its not a number 0-8
        return False
    
    space = int(move)
    if space not in spaces:
        # invalid chosen space because number out of range
        return False
    
    if board[space] not in spaces:
        # invalid choice because player already used this space
        return False
    
    return True
    
game_board = list(range(9))

# -------------------------------------- #
# --------- MODIFY BELOW HERE ---------- #

def game_loop(sock, is_host, player_chars):
    game_board = list(range(9))
    turn = 0  # Player 1 always starts

    while True:
        print_board(game_board)

        if (is_host and turn == 0) or (not is_host and turn == 1):
            move = input(f"Your turn ({player_chars[turn]}), enter your move: ")
            while not valid_move(game_board, move):
                move = input(f"Invalid move. Try again: ")
            send_message(sock, move)
        else:
            print("Waiting for opponent's move...")
            move = receive_message(sock)
            print(f"Opponent played: {move}")

        game_board = make_move(game_board, int(move), player_chars[turn])

        if check_win(game_board):
            print_board(game_board)
            if (is_host and turn == 0) or (not is_host and turn == 1):
                print("\nYou win!")
            else:
                print("\nYou lose!")
            
            send_message(sock, "GG")
            break

        turn = (turn + 1) % 2

    print("Game Over. Closing connection.")
    sock.close()


def send_message(sock, message):
    sock.sendall(message.encode())

def receive_message(sock):
    return sock.recv(1024).decode()



def main():
    print("Welcome to Tic-Tac-Toe!")
    mode = input("Type 'host' to host a game, or 'join' to join a game: ").strip().lower()

    if mode == "host":
        host_name = input("Enter your name: ")
        char = input('Enter the char you want to be: ')
        port = int(input("Enter the port number to host the game: "))
        server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_sock.bind(('', port))
        server_sock.listen(1)
        print(f"Waiting for a connection on port {port}...")
        conn, addr = server_sock.accept()
        print(f"Connection established with {addr}.")

        send_message(conn, host_name)
        other_player_name = receive_message(conn)
        send_message(conn, char)
        other_player_char = receive_message(conn)
        print(f"Playing against {other_player_name}-> {other_player_char}. You are Player 1.")

        players_char = [ char, other_player_char]

        game_loop(conn, True, players_char)

    elif mode == "join":
        client_name = input("Enter the your name: ")
        client_char = input('Pick a char to be: ')
        host_ip = input("Enter the host's IP address: ")
        port = int(input("Enter the host's port number: "))
        client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_sock.connect((host_ip, port))
        print("Connected to the host!")

        send_message(client_sock, client_name)
        host_name = receive_message(client_sock)
        send_message(client_sock, client_char)
        host_char = receive_message(client_sock)
        print(f"Playing against {host_name} --> {host_char}. You are Player 2.")

        players_char = [ host_char, client_char]

        game_loop(client_sock, False, players_char)
    else:
        print("Invalid option. Exiting.")

if __name__ == "__main__":
    main()

    
