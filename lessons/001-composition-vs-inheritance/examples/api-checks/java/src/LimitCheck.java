/** Nobody may call more than 100 times a minute. */
class LimitCheck implements Check {
    public int status(Request request) { return request.callsThisMinute() > 100 ? 429 : 200; }
}
