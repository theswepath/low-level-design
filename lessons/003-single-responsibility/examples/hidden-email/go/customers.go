package main

import "strings"

type Customer struct{ Name, Email string }

func hide(email string) string { return email[:1] + "***" + email[strings.Index(email, "@"):] }

// CustomerText is the version with the bug: the support screen and the cache both use this text.
type CustomerText struct{}

func (CustomerText) Write(c Customer) string { return c.Name + ", " + hide(c.Email) }

// SupportScreen is what the support team sees. Change it when the screen should show something else.
type SupportScreen struct{}

func (SupportScreen) Show(c Customer) string { return c.Name + ", " + hide(c.Email) }

// CachedCustomer knows the text kept in the cache: how to write it, and how to read it back.
type CachedCustomer struct{}

func (CachedCustomer) Write(c Customer) string { return c.Name + ", " + c.Email }

func (CachedCustomer) Read(text string) Customer {
	split := strings.LastIndex(text, ", ")
	return Customer{text[:split], text[split+2:]}
}
