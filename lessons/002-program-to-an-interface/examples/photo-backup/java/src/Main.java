import java.util.List;

public class Main {
    public static void main(String[] args) {
        var photos = List.of("beach.jpg", "dog.jpg", "birthday.jpg");
        System.out.println(new PhotoBackup(new MemoryCard(2)).run(photos));
        System.out.println(new PhotoBackup(new CloudFolder()).run(photos));
    }
}
