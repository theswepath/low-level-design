package main

// FileStore is what the photo service needs, in its own words. Nothing about folders or buckets.
type FileStore interface {
	Save(name, data string)
	Load(name string) (data string, found bool)
}

// ServerDisk stands in for the disk inside one server. Every server has its own.
type ServerDisk struct{ folder map[string]string }

func NewServerDisk() *ServerDisk { return &ServerDisk{map[string]string{}} }

func (d *ServerDisk) Save(name, data string) { d.folder["/photos/"+name] = data }

func (d *ServerDisk) Load(name string) (string, bool) {
	data, found := d.folder["/photos/"+name]
	return data, found
}

// CloudBucket stands in for cloud storage that every server can reach. A real one adds a network, logins and errors.
type CloudBucket struct{ objects map[string]string }

func NewCloudBucket() *CloudBucket { return &CloudBucket{map[string]string{}} }

func (b *CloudBucket) Save(name, data string) { b.objects[name] = data }

func (b *CloudBucket) Load(name string) (string, bool) {
	data, found := b.objects[name]
	return data, found
}

// PhotoService runs on every server.
type PhotoService struct{ Store FileStore }

func (s PhotoService) Upload(user, photo string) { s.Store.Save(user+".jpg", photo) }

func (s PhotoService) Show(user string) string {
	if data, found := s.Store.Load(user + ".jpg"); found {
		return data
	}
	return "not found"
}
