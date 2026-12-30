import java.util.List;

/** One reason to pack something. An empty list means "not this time". */
interface Reason {
    List<String> pack(Trip trip);
}
