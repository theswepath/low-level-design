public class Main {
    public static void main(String[] args) {
        System.out.println(new PicnicPlanner(new PhoneApp()).plan("Saturday"));
        System.out.println(new PicnicPlanner(new GrandpasKnee(true)).plan("Saturday"));
    }
}
