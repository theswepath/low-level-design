package main

// Cat has a bowl. 100 is full.
type Cat struct {
	Bowl, Treats int
}

func (c *Cat) Eat() { c.Bowl = 0 }

// Sitter makes one promise: after a visit, the bowl is full. How you do it is up to you.
type Sitter interface {
	Name() string
	Visit(cat *Cat)
}

type Neighbor string

func (n Neighbor) Name() string { return string(n) }
func (Neighbor) Visit(cat *Cat) { cat.Bowl = 100 }

// Brother keeps the promise, and does a little more. That's fine.
type Brother string

func (b Brother) Name() string { return string(b) }
func (Brother) Visit(cat *Cat) {
	cat.Bowl = 100
	cat.Treats++
}

// Feeder is a machine, and it can stand in too. It tops the bowl up, a scoop at a time.
type Feeder string

func (f Feeder) Name() string { return string(f) }
func (Feeder) Visit(cat *Cat) {
	for cat.Bowl < 100 {
		cat.Bowl = min(100, cat.Bowl+30)
	}
}
