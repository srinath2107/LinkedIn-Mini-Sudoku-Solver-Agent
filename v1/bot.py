from playwright.sync_api import sync_playwright

# -------------------------------
# 6x6 Sudoku Solver
# -------------------------------

SIZE = 6

def find_empty(board):
    for i in range(SIZE):
        for j in range(SIZE):
            if board[i][j] == 0:
                return (i, j)
    return None


def valid(board, num, pos):

    # Row check
    for i in range(SIZE):
        if board[pos[0]][i] == num and pos[1] != i:
            return False

    # Column check
    for i in range(SIZE):
        if board[i][pos[1]] == num and pos[0] != i:
            return False

    # 2x3 box check
    box_x = pos[1] // 3
    box_y = pos[0] // 2

    for i in range(box_y*2, box_y*2 + 2):
        for j in range(box_x*3, box_x*3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False

    return True


def solve(board):

    find = find_empty(board)

    if not find:
        return True

    row, col = find

    for i in range(1, 7):

        if valid(board, i, (row, col)):

            board[row][col] = i

            if solve(board):
                return True

            board[row][col] = 0

    return False


# -------------------------------
# Browser Automation
# -------------------------------

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://www.linkedin.com/games/sudoku/")

    page.wait_for_selector("iframe")

    frame = page.frame_locator("iframe")

    frame.locator("div.sudoku-cell").first.wait_for()

    # 6x6 board
    board = [[0]*6 for _ in range(6)]

    cells = frame.locator("div.sudoku-cell").all()

    # Read numbers
    for index, cell in enumerate(cells[:36]):  # only 36 cells

        row = index // 6
        col = index % 6

        text = cell.inner_text().strip()

        if text != "":
            board[row][col] = int(text)

    # Solve Sudoku
    solve(board)

    # Fill solution
    for index, cell in enumerate(cells[:36]):

        row = index // 6
        col = index % 6

        if cell.inner_text().strip() == "":
            cell.click()
            page.keyboard.type(str(board[row][col]))

    page.wait_for_timeout(3000)

    browser.close()