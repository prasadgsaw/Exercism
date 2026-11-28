def saddle_points(matrix):
    if len({len(row) for row in matrix}) > 1:
        raise ValueError("irregular matrix")

    if not matrix:
        return []

    row_maximums = [max(row) for row in matrix]
    column_minimums = [
        min(row[i] for row in matrix)
        for i in range(len(matrix[0]))
    ]

    result = []

    for row_index in range(len(matrix)):
        for column_index in range(len(matrix[0])):
            value = matrix[row_index][column_index]

            if value == row_maximums[row_index] and value == column_minimums[column_index]:
                result.append({
                    "row": row_index+1, "column": column_index+1
                })

    return result