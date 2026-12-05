# I had Claude grab all of the relevant stuff from the chapter, the
# exercises are marked with a to do so it's highlighted
# I am disappointed that there was no answerable questions for me to
# come up with a wacky character for

import math
from copy import copy, deepcopy

try:
    from jupyturtle import make_turtle, jumpto, moveto, forward, left, right

    def done():
        """jupyturtle needs no event loop, so there's nothing to do."""

except ImportError:
    import turtle as _turtle

    _pen = None

    def make_turtle(delay=0, width=400, height=300):
        """Clear the canvas and return a fresh turtle facing east at the
        center of the canvas (like jupyturtle)."""
        global _pen
        screen = _turtle.Screen()
        screen.setup(width + 40, height + 40)
        screen.setworldcoordinates(0, height, width, 0)
        if _pen is None:
            _pen = _turtle.Turtle()
        _pen.reset()
        _pen.speed('fastest')
        jumpto(width / 2, height / 2)
        return _pen

    def jumpto(x, y):
        """Move to (x, y) without drawing."""
        _pen.penup()
        _pen.goto(x, y)
        _pen.pendown()

    def moveto(x, y):
        """Move to (x, y), drawing a line."""
        _pen.goto(x, y)

    def forward(distance):
        _pen.forward(distance)

    # The y-axis is flipped, so the built-in turtle's left/right would look
    # mirrored on screen. Swapping them makes turns match jupyturtle.
    def left(angle):
        _pen.right(angle)

    def right(angle):
        _pen.left(angle)

    def done():
        """Keep the turtle window open (if one was opened) until it is closed."""
        if _pen is not None:
            _turtle.done()


# ---------------------------------------------------------------------------
# 16.1 Creating a Point  /  16.3 Equivalence and identity
# ---------------------------------------------------------------------------
class Point:
    """Represents a point in 2-D space."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'Point({self.x}, {self.y})'

    def translate(self, dx, dy):
        self.x += dx
        self.y += dy

    def translated(self, dx=0, dy=0):
        point = copy(self)
        point.translate(dx, dy)
        return point

    def __eq__(self, other):
        return (self.x == other.x) and (self.y == other.y)


# ---------------------------------------------------------------------------
# 16.2 Creating a Line
# ---------------------------------------------------------------------------
class Line:
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2

    def __str__(self):
        return f'Line({self.p1}, {self.p2})'

    def draw(self):
        jumpto(self.p1.x, self.p1.y)
        moveto(self.p2.x, self.p2.y)

    # TODO Exercise 16.10.2
    def __eq__(self, other):
        if self.p1 == other.p1:
            if self.p2 == other.p2:
                return True
        if self.p1 == other.p2:
            if self.p2 == other.p1:
                return True
        return False

    # TODO Exercise 16.10.3
    def midpoint(self):
        return Point((self.p2.x + self.p1.x) / 2, (self.p2.y + self.p1.y) / 2)


# ---------------------------------------------------------------------------
# 16.4 Creating a Rectangle  /  16.5 Changing rectangles
# ---------------------------------------------------------------------------
class Rectangle:
    """Represents a rectangle.

    attributes: width, height, corner.
    """
    def __init__(self, width, height, corner):
        self.width = width
        self.height = height
        self.corner = corner

    def __str__(self):
        return f'Rectangle({self.width}, {self.height}, {self.corner})'

    def make_points(self):
        p1 = self.corner
        p2 = p1.translated(self.width, 0)
        p3 = p2.translated(0, self.height)
        p4 = p3.translated(-self.width, 0)
        return p1, p2, p3, p4

    def make_lines(self):
        p1, p2, p3, p4 = self.make_points()
        return Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)

    def draw(self):
        lines = self.make_lines()
        for line in lines:
            line.draw()

    def grow(self, dwidth, dheight):
        self.width += dwidth
        self.height += dheight

    def translate(self, dx, dy):
        self.corner.translate(dx, dy)

    # TODO Exercise 16.10.4
    def midpoint(self):
        return Line(self.corner, Point(self.width + self.corner.x, self.height + self.corner.y)).midpoint()

    # TODO Exercise 16.10.5
    # (The book's outline calls this make_diagonals, but its prose and test
    # code call it make_cross, so it's named make_cross here.)
    def make_cross(self):
        l1, l2, l3, l4 = self.make_lines()
        return [Line(l1.midpoint(), l3.midpoint()), Line(l2.midpoint(), l4.midpoint())]


# ---------------------------------------------------------------------------
# 16.10.6 Circle
# ---------------------------------------------------------------------------
def draw_circle(radius):
    """Helper from the book (a version of the Chapter 4 circle function)."""
    circumference = 2 * math.pi * radius
    n = 30
    length = circumference / n
    angle = 360 / n
    left(angle / 2)
    for i in range(n):
        forward(length)
        left(angle)


# TODO Exercise 16.10.6: write a Circle class with attributes center
# (a Point) and radius (a number), plus __init__, __str__, and draw.
class Circle:
    def __init__(self, center, radius):
        self.center = center
        self.radius = radius

    def __str__(self):
        return f'Circle({self.center}, {self.radius})'

    def draw(self):
        jumpto(self.center.x, self.center.y + self.radius)
        circumference = 2 * math.pi * self.radius
        n = 30
        length = circumference / n
        angle = 360 / n
        left(angle / 2)
        for i in range(n):
            forward(length)
            left(angle)


# ---------------------------------------------------------------------------
# Test code from the book for each exercise
# ---------------------------------------------------------------------------
def test_16_10_2():
    start1 = Point(0, 0)
    start2 = Point(0, 0)
    end = Point(200, 100)

    line_a = Line(start1, end)
    line_b = Line(start2, end)
    print(line_a == line_b)    # should be True

    line_c = Line(end, start1)
    print(line_a == line_c)    # should be True

    print(line_b == line_c)    # should be True

    line_d = Line(start1, start2)
    print(line_a == line_d)    # should be False


def test_16_10_3():
    start = Point(0, 0)
    end1 = Point(300, 0)
    end2 = Point(0, 150)
    line1 = Line(start, end1)
    line2 = Line(start, end2)

    mid1 = line1.midpoint()
    print(mid1)                # should be Point(150.0, 0.0)

    mid2 = line2.midpoint()
    print(mid2)                # should be Point(0.0, 75.0)

    line3 = Line(mid1, mid2)

    make_turtle()
    for shape in [line1, line2, line3]:
        shape.draw()


def test_16_10_4():
    # line1 and line2 come from the 16.10.3 test code
    start = Point(0, 0)
    line1 = Line(start, Point(300, 0))
    line2 = Line(start, Point(0, 150))

    corner = Point(30, 20)
    rectangle = Rectangle(100, 80, corner)

    mid = rectangle.midpoint()
    print(mid)                 # should be Point(80.0, 60.0)

    diagonal = Line(corner, mid)

    make_turtle()
    for shape in [line1, line2, rectangle, diagonal]:
        shape.draw()


def test_16_10_5():
    corner = Point(30, 20)
    rectangle = Rectangle(100, 80, corner)

    lines = rectangle.make_cross()

    make_turtle()
    rectangle.draw()
    for line in lines:
        line.draw()


def test_16_10_6():
    corner = Point(20, 20)
    rectangle = Rectangle(100, 100, corner)

    center = rectangle.midpoint()
    radius = rectangle.height / 2

    circle = Circle(center, radius)
    print(circle)              # should be Circle(Point(70.0, 70.0), 50.0)

    make_turtle(delay=0.01)
    rectangle.draw()
    circle.draw()


if __name__ == '__main__':
    #test_16_10_2()
    #test_16_10_3()
    #test_16_10_4()
    #test_16_10_5()
    #test_16_10_6()
    done()
