package main

import "fmt"

type PhotoStore interface {
	Name() string
	// Save returns false when there is no room left.
	Save(photo string) bool
}

type MemoryCard struct{ RoomLeft int }

func (*MemoryCard) Name() string { return "Memory card" }

func (m *MemoryCard) Save(photo string) bool {
	if m.RoomLeft == 0 {
		return false
	}
	m.RoomLeft--
	return true
}

// CloudFolder is a pretend cloud that always has room. A real one would upload the photo.
type CloudFolder struct{}

func (CloudFolder) Name() string           { return "Cloud folder" }
func (CloudFolder) Save(photo string) bool { return true }

// PhotoBackup knows how to back up photos. It doesn't know where they end up.
type PhotoBackup struct{ Store PhotoStore }

func (b PhotoBackup) Run(photos []string) string {
	saved := 0
	for _, photo := range photos {
		if b.Store.Save(photo) {
			saved++
		}
	}
	return fmt.Sprintf("%s: %d saved, %d did not fit", b.Store.Name(), saved, len(photos)-saved)
}
