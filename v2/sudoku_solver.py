from playwright.sync_api import sync_playwright

SIZE = 6

def find_empty(board):
    for i in range(SIZE):
        for j in range(SIZE):
            if board[i][j] == 0:
                return (i, j)
    return None

def valid(board, num, pos):
    for i in range(SIZE):
        if board[pos[0]][i] == num and pos[1] != i:
            return False
    for i in range(SIZE):
        if board[i][pos[1]] == num and pos[0] != i:
            return False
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

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_context(storage_state="auth.json").new_page()

    page.goto("https://www.linkedin.com/games/mini-sudoku/")
    page.wait_for_timeout(5000)

    # ✅ One line - finds the correct frame directly
    frame = next((f for f in page.frames if "protechts" not in f.url and "ns1p" not in f.url and len(f.query_selector_all("div.sudoku-cell")) >= 36), None)

    if not frame:
        print("❌ Sudoku frame not found!")
        browser.close()
        exit()

    cells = frame.query_selector_all("div.sudoku-cell")

    # Read board
    board = [[0]*6 for _ in range(6)]
    for i, cell in enumerate(cells[:36]):
        text = cell.inner_text().strip()
        if text.isdigit():
            board[i // 6][i % 6] = int(text)

    print("Board:")
    for r in board:
        print(r)

    # Solve
    if not solve(board):
        print("❌ No solution!")
        browser.close()
        exit()

    print("\nSolved:")
    for r in board:
        print(r)

    # Fill answers
    for i, cell in enumerate(cells[:36]):
        if not cell.inner_text().strip().isdigit():
            cell.click()
            page.wait_for_timeout(200)
            page.keyboard.type(str(board[i // 6][i % 6]))

    print("\n✅ Done!")
    page.wait_for_timeout(3000)
    browser.close()