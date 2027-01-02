import unittest

from photos import CloudBucket, PhotoService, ServerDisk


class PhotoTest(unittest.TestCase):
    def test_photo_on_one_disk_is_missing_on_the_other_server(self):
        PhotoService(ServerDisk()).upload("ana", "hi")
        self.assertEqual(PhotoService(ServerDisk()).show("ana"), "not found")

    def test_shared_bucket_works_from_every_server(self):
        bucket = CloudBucket()
        PhotoService(bucket).upload("ana", "hi")
        self.assertEqual(PhotoService(bucket).show("ana"), "hi")

    def test_saving_again_replaces_the_old_photo(self):
        bucket = CloudBucket()
        PhotoService(bucket).upload("ana", "hi")
        PhotoService(bucket).upload("ana", "new")
        self.assertEqual(PhotoService(bucket).show("ana"), "new")

    def test_service_accepts_a_store_it_has_never_seen(self):
        class Empty:
            def save(self, name, data):
                pass

            def load(self, name):
                return None

        self.assertEqual(PhotoService(Empty()).show("ana"), "not found")


if __name__ == "__main__":
    unittest.main()
