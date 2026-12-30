package main

// Shape is all that every frame can promise: how big it is.
type Shape interface {
	Width() int
	Height() int
}

// Glass works for every shape, because it only needs what they all promise.
func Glass(s Shape) int { return s.Width() * s.Height() }

type Frame struct{ width, height int }

func (f Frame) Width() int  { return f.width }
func (f Frame) Height() int { return f.height }

// WithWidth promises that a new width leaves the height alone.
func (f Frame) WithWidth(width int) Frame { return Frame{width, f.height} }

// SquareFrame can't keep Frame's promise, so it makes its own. In maths a square is a rectangle; here it isn't.
type SquareFrame struct{ side int }

func (s SquareFrame) Width() int                    { return s.side }
func (s SquareFrame) Height() int                   { return s.side }
func (s SquareFrame) WithSide(side int) SquareFrame { return SquareFrame{side} }
