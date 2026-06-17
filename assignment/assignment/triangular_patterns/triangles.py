def left_triangle(rows):
    for i in range(1, rows + 1):
        print("*" * i)

def right_triangle(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + "*" * i)

def inverted_left_triangle(rows):
    for i in range(rows, 0, -1):
        print("*" * i)

def inverted_right_triangle(rows):
    for i in range(rows, 0, -1):
        print(" " * (rows - i) + "*" * i)

def pascals_left_triangle(rows):
    for i in range(1, rows + 1):
        print("*" * i)
    for i in range(rows - 1, 0, -1):
        print("*" * i)

def pascals_right_triangle(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + "*" * i)
    for i in range(rows - 1, 0, -1):
        print(" " * (rows - i) + "*" * i)

def pyramid(rows):
    for i in range(rows):
        print(" " * (rows - i - 1) + "*" * (2 * i + 1))

def inverted_pyramid(rows):
    for i in range(rows):
        print(" " * i + "*" * (2 * (rows - i) - 1))

def diamond(rows):
    for i in range(rows):
        print(" " * (rows - i - 1) + "*" * (2 * i + 1))
    for i in range(rows - 2, -1, -1):
        print(" " * (rows - i - 1) + "*" * (2 * i + 1))

def double_pyramid(rows):
    for i in range(rows):
        left = "*" * (2 * i + 1)
        spaces = " " * (2 * (rows - i))
        print(left + spaces + left)

def inverted_double_pyramid(rows):
    for i in range(rows):
        stars = "*" * (2 * (rows - i) - 1)
        spaces = " " * (2 * (i + 1))
        print(stars + spaces + stars)

def hour_glass(rows):
    for i in range(rows):
        print(" " * i + "*" * (2 * (rows - i) - 1))
    for i in range(1, rows):
        print(" " * (rows - i - 1) + "*" * (2 * i + 1))


# Main Program
print("Choose a Shape")
print("1. Left Triangle")
print("2. Right Triangle")
print("3. Inverted Left Triangle")
print("4. Inverted Right Triangle")
print("5. Pascal's Left Triangle")
print("6. Pascal's Right Triangle")
print("7. Diamond")
print("8. Pyramid")
print("9. Double Pyramid")
print("10. Inverted Pyramid")
print("11. Inverted Double Pyramid")
print("12. Hour Glass")

choice = int(input("\nEnter shape number: "))
rows = int(input("Enter number of rows: "))

if choice == 1:
    left_triangle(rows)
elif choice == 2:
    right_triangle(rows)
elif choice == 3:
    inverted_left_triangle(rows)
elif choice == 4:
    inverted_right_triangle(rows)
elif choice == 5:
    pascals_left_triangle(rows)
elif choice == 6:
    pascals_right_triangle(rows)
elif choice == 7:
    diamond(rows)
elif choice == 8:
    pyramid(rows)
elif choice == 9:
    double_pyramid(rows)
elif choice == 10:
    inverted_pyramid(rows)
elif choice == 11:
    inverted_double_pyramid(rows)
elif choice == 12:
    hour_glass(rows)
else:
    print("Invalid choice!")