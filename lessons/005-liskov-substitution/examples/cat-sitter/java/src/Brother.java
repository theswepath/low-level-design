/** Keeps the promise, and does a little more. That's fine. */
record Brother(String name) implements Sitter {
    public void visit(Cat cat) {
        cat.bowl = 100;
        cat.treats++;
    }
}
