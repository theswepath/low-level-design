/** Knows the amounts. Change it when the pancakes taste wrong. */
record Recipe(int people) {
    int eggs() { return people; }

    int flourGrams() { return people * 125; }
}
