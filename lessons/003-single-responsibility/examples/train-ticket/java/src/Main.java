public class Main {
    public static void main(String[] args) {
        var ticket = new Ticket("Leeds", 18, 5);
        System.out.println(new TicketScreen().show(ticket));
        System.out.println("Gate code: " + new GateCode().of(ticket));
    }
}
