public class Main {
    public static void main(String[] args) {
        var holiday = new Frame(30, 20);
        var square = new SquareFrame(20);
        show("Holiday photo", holiday);
        show("Made wider", holiday.withWidth(45));
        show("Square photo", square);
        show("Made bigger", square.withSide(25));
    }

    private static void show(String name, Shape s) {
        System.out.println(name + ": " + s.width() + " by " + s.height() + ", glass " + s.glass());
    }
}
