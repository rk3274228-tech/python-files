# def half_pyramid(rows):
#     for i in range(1, rows + 1):
#         print('*' * i)

# half_pyramid(5)

# def inverted_pyramid(rows):
#     for i in range(rows - 1, -1, -1):
#         # Print leading spaces
#         print(' ' * (rows - i - 1), end='')
        
#         # Print stars
#         print('*' * (2 * i + 1))

# inverted_pyramid(5)

# def number_pyramid(rows):
#     for i in range(1, rows + 1):
#         # Print leading spaces
#         print(' ' * (rows - i), end='')
        
#         # Print numbers for the current row
#         for j in range(1, i + 1):
#             print(j, end=' ')
#         print() # Move to the next line

# number_pyramid(5)


# def hollow_square(size):
#     # Loop through rows
#     for i in range(size):
#         # Loop through columns
#         for j in range(size):
#             # Print a star if it's the first/last row or first/last column
#             if i == 0 or i == size - 1 or j == 0 or j == size - 1:
#                 print('* ', end='')
#             else:
#                 # Print a space for the hollow middle
#                 print('  ', end='')
#         # Move to the next line after each row
#         print()

# hollow_square(6)

# Floyd's Triangle (Right-Angled Increasing Numbers)

# This is a right-angled triangle where the numbers increase sequentially.

# ```python
# def floyds_triangle(rows):
#     num = 1
#     for i in range(1, rows + 1):
#         for j in range(i):
#             print(num, end=' ')
#             num += 1
#         print() # Newline for the next row

# floyds_triangle(5)

# print(17//2)
# print(17/2)
# print(17%2)