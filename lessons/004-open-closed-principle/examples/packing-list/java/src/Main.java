import java.util.List;

public class Main {
    public static void main(String[] args) {
        var suitcase = new Suitcase(List.of(new Always(), new Rain(), new Beach()));
        System.out.println("City, rain: " + suitcase.packFor(new Trip("City", true)));
        System.out.println("Beach, sun: " + suitcase.packFor(new Trip("Beach", false)));
    }
}
