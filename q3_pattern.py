import turtle

def draw_fractal_line(t, length, depth):
    """Draws a fractal line with indentation using recursion."""
    if depth == 0:
        t.forward(length)
    else:
        length /= 3
        draw_fractal_line(t, length, depth - 1)
        t.left(60)
        draw_fractal_line(t, length, depth - 1)
        t.right(120)
        draw_fractal_line(t, length, depth - 1)
        t.left(60)
        draw_fractal_line(t, length, depth - 1)

def draw_fractal_polygon(sides, side_length, depth):
    """Draws a fractal polygon with given sides, length, and recursion depth."""
    window = turtle.Screen()
    window.title("Recursive Fractal Pattern")
    t = turtle.Turtle()
    t.speed(0)  # Fastest drawing

    for _ in range(sides):
        draw_fractal_line(t, side_length, depth)
        t.right(360 / sides)

    window.mainloop()

def main():
    # Get user input
    sides = int(input("Enter the number of sides: "))
    length = int(input("Enter the side length (pixels): "))
    depth = int(input("Enter the recursion depth: "))

    draw_fractal_polygon(sides, length, depth)

if __name__ == "__main__":
    main()
