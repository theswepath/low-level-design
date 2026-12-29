import java.util.List;

public class DrinkTest {
    static int failures = 0;

    static void check(String name, Object want, Object got) {
        boolean ok = want.equals(got);
        if (!ok) failures++;
        System.out.println((ok ? "PASS " : "FAIL ") + name + (ok ? "" : " want=" + want + " got=" + got));
    }

    public static void main(String[] args) {
        var shot = new Extra("extra shot", 80);
        check("plain_drink_costs_its_base_price", 400, new Drink("Latte", 400, List.of()).priceCents());
        check("extras_add_to_the_price", 550,
            new Drink("Latte", 400, List.of(new Extra("oat milk", 70), shot)).priceCents());
        check("same_extra_can_be_added_twice", 560, new Drink("Latte", 400, List.of(shot, shot)).priceCents());
        if (failures > 0) System.exit(1);
    }
}
