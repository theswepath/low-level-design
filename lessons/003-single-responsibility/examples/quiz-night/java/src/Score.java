import java.util.List;

/** Knows the points. Change it when the quiz rules change. */
record Score(String team, List<Integer> rounds) {
    int total() { return rounds.stream().mapToInt(Integer::intValue).sum(); }
}
