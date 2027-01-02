package main

import "fmt"

func tryIt(server1, server2 PhotoService) {
	server1.Upload("ana", "a smiling Ana")
	fmt.Println("Server 1 saves ana.jpg")
	fmt.Println("Server 2 loads ana.jpg:", server2.Show("ana"))
}

func main() {
	fmt.Println("Each server uses its own disk")
	tryIt(PhotoService{NewServerDisk()}, PhotoService{NewServerDisk()})

	fmt.Println("Both servers use one bucket")
	bucket := NewCloudBucket()
	tryIt(PhotoService{bucket}, PhotoService{bucket})
}
