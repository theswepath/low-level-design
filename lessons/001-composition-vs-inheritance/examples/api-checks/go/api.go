package main

// Request is one call to the API. An empty User means nobody is logged in.
type Request struct {
	User            string
	CallsThisMinute int
}

// Check answers with an HTTP status. 200 means "fine, carry on".
type Check interface {
	Status(r Request) int
}

type LoginCheck struct{}

func (LoginCheck) Status(r Request) int {
	if r.User == "" {
		return 401
	}
	return 200
}

// LimitCheck makes sure nobody calls more than 100 times a minute.
type LimitCheck struct{}

func (LimitCheck) Status(r Request) int {
	if r.CallsThisMinute > 100 {
		return 429
	}
	return 200
}

// Api has checks, and asks them in order. The first one that says no decides the answer.
type Api struct {
	Checks []Check
}

func (a Api) Handle(r Request) int {
	for _, check := range a.Checks {
		if status := check.Status(r); status != 200 {
			return status
		}
	}
	return 200
}
