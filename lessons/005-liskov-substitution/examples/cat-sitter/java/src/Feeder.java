/** A machine can stand in too. It tops the bowl up, a scoop at a time. */
record Feeder(String name) implements Sitter {
    public void visit(Cat cat) {
        while (cat.bowl < 100) cat.bowl = Math.min(100, cat.bowl + 30);
    }
}
