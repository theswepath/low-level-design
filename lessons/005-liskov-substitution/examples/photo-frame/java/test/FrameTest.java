import java.util.List;

/** Dependency-free tests, so all you need is a JDK. */
public class FrameTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        check("wider_frame_keeps_its_height", new Frame(45, 20), new Frame(30, 20).withWidth(45));

        var bigger = new SquareFrame(20).withSide(25);
        check("square_changes_both_sides", List.of(25, 25), List.of(bigger.width(), bigger.height()));

        List<Shape> shapes = List.of(new Frame(30, 20), new SquareFrame(20));
        check("glass_works_for_every_shape", 1000, shapes.stream().mapToInt(Shape::glass).sum());

        if (failures > 0) System.exit(1);
    }
}
