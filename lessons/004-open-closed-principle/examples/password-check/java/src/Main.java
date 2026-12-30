import java.util.List;

public class Main {
    public static void main(String[] args) {
        var form = new SignUpForm(List.of(new LongEnough(), new HasNumber(), new NoSpaces()));
        for (String password : List.of("sunflower", "rose 7", "sunflower42"))
            System.out.println(password + ": " + form.check(password));
    }
}
