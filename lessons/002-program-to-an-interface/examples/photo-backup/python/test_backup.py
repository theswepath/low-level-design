import unittest

from backup import CloudFolder, MemoryCard, PhotoBackup

PHOTOS = ["a.jpg", "b.jpg"]


class PhotoBackupTest(unittest.TestCase):
    def test_counts_saved_photos(self):
        self.assertEqual(PhotoBackup(CloudFolder()).run(PHOTOS), "Cloud folder: 2 saved, 0 did not fit")

    def test_reports_photos_that_did_not_fit(self):
        self.assertEqual(PhotoBackup(MemoryCard(1)).run(PHOTOS), "Memory card: 1 saved, 1 did not fit")

    def test_backup_works_with_any_store(self):
        class BrokenDisk:
            name = "Broken disk"

            def save(self, photo):
                return False

        self.assertEqual(PhotoBackup(BrokenDisk()).run(PHOTOS), "Broken disk: 0 saved, 2 did not fit")
