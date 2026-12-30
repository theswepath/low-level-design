package main

import "strings"

// Rule says what to fix, or gives back an empty text when all is well.
type Rule interface {
	Fix(password string) string
}

type LongEnough struct{}

func (LongEnough) Fix(password string) string {
	if len([]rune(password)) < 8 {
		return "make it 8 or longer"
	}
	return ""
}

type HasNumber struct{}

func (HasNumber) Fix(password string) string {
	if strings.ContainsAny(password, "0123456789") {
		return ""
	}
	return "add a number"
}

type NoSpaces struct{}

func (NoSpaces) Fix(password string) string {
	if strings.Contains(password, " ") {
		return "leave out the spaces"
	}
	return ""
}

// SignUpForm shows what the rules say. A new rule never changes this type.
type SignUpForm struct {
	Rules []Rule
}

func (f SignUpForm) Check(password string) string {
	var fixes []string
	for _, r := range f.Rules {
		if fix := r.Fix(password); fix != "" {
			fixes = append(fixes, fix)
		}
	}
	if len(fixes) == 0 {
		return "looks good"
	}
	return strings.Join(fixes, "; ")
}
