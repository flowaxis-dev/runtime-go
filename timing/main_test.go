package main

import "testing"

func TestID(t *testing.T) {
	if len(id()) != 36 {
		t.Fatal("id")
	}
}
