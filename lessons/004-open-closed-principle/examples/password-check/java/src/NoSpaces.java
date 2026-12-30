class NoSpaces implements Rule {
    public String fix(String password) { return password.contains(" ") ? "leave out the spaces" : ""; }
}
