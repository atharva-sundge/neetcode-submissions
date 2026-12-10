class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        l = 0
        h = m * n - 1

        while l <= h:
            mid = (l + h)//2
            r,c = mid//n, mid%n
            guess = matrix[r][c]

            if guess == target:
                return True
            elif guess < target:
                l = mid + 1
            else:
                h = mid- 1

        return False 

        