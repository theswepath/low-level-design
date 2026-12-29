import java.util.List;

public class Main {
    public static void main(String[] args) {
        var oatMilk = new Extra("oat milk", 70);
        var extraShot = new Extra("extra shot", 80);
        var honey = new Extra("honey", 30);

        System.out.println(new Drink("Latte", 400, List.of()).label());
        System.out.println(new Drink("Latte", 400, List.of(oatMilk, extraShot)).label());
        System.out.println(new Drink("Tea", 300, List.of(honey)).label());
    }
}
