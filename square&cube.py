# Create a function that returns the square and the cube of a number
def square_and_cube(num):
    square = num * num
    cube = num * num * num
    return square, cube

# Call the function
sqr, cub = square_and_cube(3)

# Print the results
print(f"Square: {sqr}, Cube: {cub}")
print(f"Type of var sqr: {type(sqr)}")
print()