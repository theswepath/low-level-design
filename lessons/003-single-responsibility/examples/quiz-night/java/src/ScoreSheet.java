import java.util.stream.Collectors;

/** For the spreadsheet. Change it when the columns change. */
class ScoreSheet {
    String row(Score s) {
        return s.team() + ";" + s.rounds().stream().map(String::valueOf).collect(Collectors.joining(";"));
    }
}
