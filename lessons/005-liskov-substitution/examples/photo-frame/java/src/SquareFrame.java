/** In maths a square is a rectangle. Here it can't keep Frame's promise, so it makes its own. */
record SquareFrame(int side) implements Shape {
    public int width() { return side; }
    public int height() { return side; }
    SquareFrame withSide(int newSide) { return new SquareFrame(newSide); }
}
