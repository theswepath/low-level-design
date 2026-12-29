/** For the traveler. Change it when people want a friendlier screen. */
class TicketScreen {
    String show(Ticket t) {
        int hour = t.hour() % 12 == 0 ? 12 : t.hour() % 12;
        return String.format("To %s at %d:%02d %s", t.city(), hour, t.minute(), t.hour() < 12 ? "AM" : "PM");
    }
}
