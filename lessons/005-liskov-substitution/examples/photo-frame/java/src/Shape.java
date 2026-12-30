/** All that every frame can promise: how big it is, and how much glass it needs. */
interface Shape {
    int width();
    int height();
    default int glass() { return width() * height(); }
}
