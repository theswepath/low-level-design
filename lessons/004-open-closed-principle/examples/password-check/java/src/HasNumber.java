class HasNumber implements Rule {
    public String fix(String password) {
        return password.chars().anyMatch(c -> c >= '0' && c <= '9') ? "" : "add a number";
    }
}
