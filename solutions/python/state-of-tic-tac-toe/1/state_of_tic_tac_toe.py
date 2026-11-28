def gamestate(board):
    x_count = 0
    o_count = 0

    # Count X and O
    for row in board:
        x_count += row.count("X")
        o_count += row.count("O")

    # Validate turn order
    if o_count > x_count:
        raise ValueError("Wrong turn order: O started")

    if x_count > o_count + 1:
        raise ValueError("Wrong turn order: X went twice")

    # Collect all winning combinations
    lines = []

    # Rows
    for row in board:
        lines.append(row)

    # Columns
    for col in range(3):
        column = ""
        for row in range(3):
            column += board[row][col]
        lines.append(column)

    # Diagonals
    lines.append(board[0][0] + board[1][1] + board[2][2])
    lines.append(board[0][2] + board[1][1] + board[2][0])

    # Check winners
    x_wins = "XXX" in lines
    o_wins = "OOO" in lines

    if x_wins and o_wins:
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )

    # A winning X must have played one more turn than O
    if x_wins and x_count != o_count + 1:
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )

    # A winning O must have played the same number of turns as X
    if o_wins and x_count != o_count:
        raise ValueError(
            "Impossible board: game should have ended after the game was won"
        )

    if x_wins or o_wins:
        return "win"

    # Check whether empty cells remain
    for row in board:
        if " " in row:
            return "ongoing"

    return "draw"        