public class Main {
    public static void main(String[] args) {
        System.out.println("Each server uses its own disk");
        tryIt(new PhotoService(new ServerDisk()), new PhotoService(new ServerDisk()));

        System.out.println("Both servers use one bucket");
        var bucket = new CloudBucket();
        tryIt(new PhotoService(bucket), new PhotoService(bucket));
    }

    private static void tryIt(PhotoService server1, PhotoService server2) {
        server1.upload("ana", "a smiling Ana");
        System.out.println("Server 1 saves ana.jpg");
        System.out.println("Server 2 loads ana.jpg: " + server2.show("ana"));
    }
}
