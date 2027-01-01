import java.util.List;

/** Has checks, and asks them in order. The first one that says no decides the answer. */
// region: api
class Api {
    private final List<Check> checks;

    Api(List<Check> checks) {
        this.checks = List.copyOf(checks);
    }

    int handle(Request request) {
        for (Check check : checks) {
            int status = check.status(request);
            if (status != 200) return status;
        }
        return 200;
    }
}
// endregion
