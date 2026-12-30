import java.util.List;
import java.util.stream.Collectors;

/** Shows what the rules say. A new rule never changes this class. */
class SignUpForm {
    private final List<Rule> rules;

    SignUpForm(List<Rule> rules) { this.rules = List.copyOf(rules); }

    String check(String password) {
        String fixes = rules.stream().map(r -> r.fix(password))
            .filter(f -> !f.isEmpty()).collect(Collectors.joining("; "));
        return fixes.isEmpty() ? "looks good" : fixes;
    }
}
