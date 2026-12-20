class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_hash_map, col_hash_map, box_hash_map = {}, {}, {}
        rows = len(board)
        cols = len(board[0])
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == '.':
                    continue
                value = board[row][col]
                box = (row // 3, col // 3)
                if row not in row_hash_map:
                    row_hash_map[row] = set()
                if col not in col_hash_map:
                    col_hash_map[col] = set()
                if box not in box_hash_map:
                    box_hash_map[box] = set()
                if value in row_hash_map[row] or value in col_hash_map[col] or value in box_hash_map[box]:
                    return False
                row_hash_map[row].add(value)
                col_hash_map[col].add(value)
                box_hash_map[box].add(value)
        return True

        #TC: O(1)
        #SC: O(1)

