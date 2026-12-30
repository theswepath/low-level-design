import java.util.List;

public class Main {
    public static void main(String[] args) {
        var days = List.of("Monday", "Tuesday", "Wednesday");
        List<Sitter> sitters = List.of(new Neighbor("Joy"), new Brother("Andre"), new Feeder("Feeder"));
        for (int i = 0; i < days.size(); i++) {
            var cat = new Cat();
            sitters.get(i).visit(cat);
            System.out.println(days.get(i) + ": " + sitters.get(i).name() + " came, bowl at " + cat.bowl + ", treats " + cat.treats);
        }
    }
}
