/** Needs one number from a ride. Pedals or an engine? Not its problem. */
record TripToWork(int km) {
    String plan(Ride ride) {
        return "Leave " + ride.minutesFor(km) + " minutes before work";
    }
}
