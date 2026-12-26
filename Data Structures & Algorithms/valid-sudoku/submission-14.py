class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set) #key is row index
        cols = defaultdict(set) #key is col index
        boxes = defaultdict(set) #key is "{row_index % 3}" + "col_index % 3"

        for row in range(len(board)):
            curRow = board[row]

            for col in range(len(curRow)):
                curElement = board[row][col]

                if curElement == ".":
                    continue

                if curElement in rows[row]:
                    return False

                if curElement in cols[col]:
                    return False

                boxIndex = str(row // 3) + str(col // 3)
                if curElement in boxes[boxIndex]:
                    return False

                rows[row].add(curElement)
                cols[col].add(curElement)
                boxes[boxIndex].add(curElement)

        return True

