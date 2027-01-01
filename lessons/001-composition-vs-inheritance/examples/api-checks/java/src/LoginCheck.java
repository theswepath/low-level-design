class LoginCheck implements Check {
    public int status(Request request) { return request.user().isEmpty() ? 401 : 200; }
}
