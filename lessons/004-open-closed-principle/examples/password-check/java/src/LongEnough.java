class LongEnough implements Rule {
    public String fix(String password) { return password.length() < 8 ? "make it 8 or longer" : ""; }
}
