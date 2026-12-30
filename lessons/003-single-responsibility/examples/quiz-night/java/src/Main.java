import java.util.List;

public class Main {
    public static void main(String[] args) {
        var owls = new Score("Owls", List.of(8, 6, 7));
        System.out.println(new QuizHost().announce(owls));
        System.out.println(new ScoreSheet().row(owls));
    }
}
