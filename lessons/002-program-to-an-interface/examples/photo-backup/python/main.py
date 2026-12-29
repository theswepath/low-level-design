from backup import CloudFolder, MemoryCard, PhotoBackup

photos = ["beach.jpg", "dog.jpg", "birthday.jpg"]
print(PhotoBackup(MemoryCard(2)).run(photos))
print(PhotoBackup(CloudFolder()).run(photos))
