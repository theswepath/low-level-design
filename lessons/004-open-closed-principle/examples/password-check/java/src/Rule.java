/** One rule. It says what to fix, or gives back an empty text when all is well. */
interface Rule {
    String fix(String password);
}
