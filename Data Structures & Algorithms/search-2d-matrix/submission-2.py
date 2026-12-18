class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row_l, row_r = 0, len(matrix) - 1

        while row_l <= row_r:
            row_m = row_l + ((row_r - row_l) // 2)

            if target < matrix[row_m][0]:
                row_r = row_m - 1
            elif target > matrix[row_m][len(matrix[row_m]) - 1]:
                row_l = row_m + 1
            else:
                col_l, col_r = 0, len(matrix[row_m]) - 1
                while col_l <= col_r:
                    col_m = col_l + ((col_r - col_l) // 2)

                    if target < matrix[row_m][col_m]:
                        col_r = col_m - 1
                    elif target > matrix[row_m][col_m]:
                        col_l = col_m + 1
                    else:
                        return True
                return False

        return False