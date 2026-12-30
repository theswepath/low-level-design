from frames import Frame, Shape, SquareFrame, glass


def show(name: str, s: Shape) -> None:
    print(f"{name}: {s.width} by {s.height}, glass {glass(s)}")


holiday, square = Frame(30, 20), SquareFrame(20)
show("Holiday photo", holiday)
show("Made wider", holiday.with_width(45))
show("Square photo", square)
show("Made bigger", square.with_side(25))
