import java.util.List;

public class Main {
    public static void main(String[] args) {
        var menu = new Api(List.of(new LimitCheck()));
        var orders = new Api(List.of(new LoginCheck(), new LimitCheck()));

        System.out.println("GET /menu, no login: " + menu.handle(new Request("", 1)));
        System.out.println("GET /orders, no login: " + orders.handle(new Request("", 1)));
        System.out.println("GET /orders, Ana: " + orders.handle(new Request("Ana", 2)));
        System.out.println("GET /orders, Ana, call number 500: " + orders.handle(new Request("Ana", 500)));
    }
}
