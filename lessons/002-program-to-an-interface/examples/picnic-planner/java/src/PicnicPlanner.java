/** Asks for a chance of rain. It never asks where the number came from. */
class PicnicPlanner {
    private final Forecast forecast;

    PicnicPlanner(Forecast forecast) { this.forecast = forecast; }

    String plan(String day) {
        int chance = forecast.rainChance(day);
        String idea = chance < 50 ? "pack the sandwiches" : "eat on the sofa";
        return day + ": " + chance + "% chance of rain, " + idea;
    }
}
