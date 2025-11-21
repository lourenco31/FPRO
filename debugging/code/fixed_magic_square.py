def magic(mat):
    """
    >>> print(magic([[8, 1, 6], [3, 5, 7], [4, 9, 2]]))
    True
    >>> print(magic([[8, 1, 6], [3, 6, 7], [4, 9, 2]]))
    False
    >>> print(magic([[16, 2, 12], [6, 10, 14], [8, 18, 4]]))
    True
    >>> print(magic([[8, 3, 4], [1, 5, 9], [6, 7, 2]]))
    True
    >>> print(magic([[9, 1, 6], [3, 6, 7], [4, 9, 3]]))
    False
    >>> print(magic([[17, 24, 1, 8, 15], [23, 5, 7, 14, 16], [4, 6, 13, 20, 22], [10, 12, 19, 21, 3], [11, 18, 25, 2, 9]]))
    True
    >>> print(magic([[17, 24, 1, 8, 15], [23, 5, 7, 14, 16], [5, 7, 14, 21, 23], [10, 12, 19, 21, 3], [11, 18, 25, 2, 9]]))
    False
    >>> print(magic([[17, 24, 2, 8, 15], [23, 5, 8, 14, 16], [4, 6, 14, 20, 22], [10, 12, 20, 21, 3], [11, 18, 26, 2, 9]]))
    False
    >>> print(magic([[16, 2, 12], [6, 10, 14], [8, 18, 4]]))
    True
    >>> print(magic([[34, 48, 2, 16, 30], [46, 10, 14, 28, 32], [8, 12, 26, 40, 44], [20, 24, 38, 42, 6], [22, 36, 50, 4, 18]]))
    True
    >>> print(magic([[18, 24, 1, 8, 15], [23, 6, 7, 14, 16], [4, 6, 14, 20, 22], [10, 12, 19, 22, 3], [11, 18, 25, 2, 10]]))
    False
    >>> print(magic([[17, 24, 1, 8, 16], [23, 5, 7, 15, 16], [4, 6, 14, 20, 22], [10, 13, 19, 21, 3], [12, 18, 25, 2, 9]]))
    False
    >>> print(magic([[17, 24, 1, 8, 15], [23, 5, 7, 14, 16], [5, 7, 14, 21, 23], [10, 12, 19, 21, 3], [11, 18, 25, 2, 9]]))
    False
    >>> print(magic([[17, 24, 2, 8, 15], [23, 5, 8, 14, 16], [4, 6, 14, 20, 22], [10, 12, 20, 21, 3], [11, 18, 26, 2, 9]]))
    False
    >>> print(magic([[1, 1, 1], [0, 0, 0], [2, 2, 2]]))
    False
    >>> print(magic([[1, 1, 1], [1, 2, 0], [1, 0, 2]]))
    False
    >>> print(magic([[1, 0, 2], [1, 0, 2], [1, 0, 2]]))
    False
    """
    n = len(mat)
    
    # Calculate the target sum from first row
    target = 0
    for j in range(n):
        target += mat[0][j]
    
    # Check all rows
    for i in range(n):
        row_sum = 0
        for j in range(n):
            row_sum += mat[i][j]
        if row_sum != target:
            return False
    
    # Check all columns
    for j in range(n):
        col_sum = 0
        for i in range(n):
            col_sum += mat[i][j]
        if col_sum != target:
            return False
    
    # Check main diagonal (top-left to bottom-right)
    diag1_sum = 0
    for i in range(n):
        diag1_sum += mat[i][i]
    if diag1_sum != target:
        return False
    
    # Check secondary diagonal (top-right to bottom-left)
    diag2_sum = 0
    for i in range(n):
        diag2_sum += mat[i][n-1-i]
    if diag2_sum != target:
        return False
    
    return True