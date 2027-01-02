package main

import "testing"

func check(t *testing.T, got, want string) {
	t.Helper()
	if got != want {
		t.Fatalf("got %q, want %q", got, want)
	}
}

func Test_photo_on_one_disk_is_missing_on_the_other_server(t *testing.T) {
	PhotoService{NewServerDisk()}.Upload("ana", "hi")
	check(t, PhotoService{NewServerDisk()}.Show("ana"), "not found")
}

func Test_shared_bucket_works_from_every_server(t *testing.T) {
	bucket := NewCloudBucket()
	PhotoService{bucket}.Upload("ana", "hi")
	check(t, PhotoService{bucket}.Show("ana"), "hi")
}

func Test_saving_again_replaces_the_old_photo(t *testing.T) {
	bucket := NewCloudBucket()
	PhotoService{bucket}.Upload("ana", "hi")
	PhotoService{bucket}.Upload("ana", "new")
	check(t, PhotoService{bucket}.Show("ana"), "new")
}

type empty struct{}

func (empty) Save(string, string)        {}
func (empty) Load(string) (string, bool) { return "", false }

func Test_service_accepts_a_store_it_has_never_seen(t *testing.T) {
	check(t, PhotoService{empty{}}.Show("ana"), "not found")
}
