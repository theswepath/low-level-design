/** The promise: a new width leaves the height alone. */
record Frame(int width, int height) implements Shape {
    Frame withWidth(int newWidth) { return new Frame(newWidth, height); }
}
