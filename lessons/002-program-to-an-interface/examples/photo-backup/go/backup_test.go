package main

import "testing"

var photos = []string{"a.jpg", "b.jpg"}

func check(t *testing.T, got, want string) {
	t.Helper()
	if got != want {
		t.Fatalf("got %q, want %q", got, want)
	}
}

func Test_counts_saved_photos(t *testing.T) {
	check(t, PhotoBackup{CloudFolder{}}.Run(photos), "Cloud folder: 2 saved, 0 did not fit")
}

func Test_reports_photos_that_did_not_fit(t *testing.T) {
	check(t, PhotoBackup{&MemoryCard{1}}.Run(photos), "Memory card: 1 saved, 1 did not fit")
}

type brokenDisk struct{}

func (brokenDisk) Name() string     { return "Broken disk" }
func (brokenDisk) Save(string) bool { return false }

func Test_backup_works_with_any_store(t *testing.T) {
	check(t, PhotoBackup{brokenDisk{}}.Run(photos), "Broken disk: 0 saved, 2 did not fit")
}
