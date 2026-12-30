import java.util.ArrayList;
import java.util.List;

/** Goes round the lockers in turn. It trusts the promise, so it never asks which kind it has. */
class Courier {
    final List<String> log = new ArrayList<>();
    int carriedHome = 0;

    void deliver(List<Parcel> parcels, List<Locker> lockers) {
        for (int i = 0; i < parcels.size(); i++) {
            Parcel p = parcels.get(i);
            Locker locker = lockers.get(i % lockers.size());
            if (locker.store(p)) log.add(p.name() + ", " + p.kilos() + " kg: " + locker.name());
            else carriedHome++;
        }
    }
}
