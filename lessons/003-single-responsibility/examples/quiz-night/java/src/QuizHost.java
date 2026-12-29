/** For the room. Change it when the jokes get old. */
class QuizHost {
    String announce(Score s) {
        return "The " + s.team() + " have " + s.total() + " points. Well played!";
    }
}
