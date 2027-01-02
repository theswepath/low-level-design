from photos import CloudBucket, PhotoService, ServerDisk


def try_it(server1: PhotoService, server2: PhotoService) -> None:
    server1.upload("ana", "a smiling Ana")
    print("Server 1 saves ana.jpg")
    print("Server 2 loads ana.jpg:", server2.show("ana"))


print("Each server uses its own disk")
try_it(PhotoService(ServerDisk()), PhotoService(ServerDisk()))

print("Both servers use one bucket")
bucket = CloudBucket()
try_it(PhotoService(bucket), PhotoService(bucket))
