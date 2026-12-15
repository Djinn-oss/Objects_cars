import Object_Cars.Cars;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        Cars car1 = new Cars("BMW", "Red", "X5", 200);
        System.out.println(car1.name + " " + car1.model + ", цвет: " + car1.color + ", скорость: " + car1.max_speed);

        Cars car2 = new Cars("Mercedes", "Blue", "CLS", 300);
        System.out.println(car2.name + " " + car2.model + ", цвет: " + car2.color + ", скорость: " + car2.max_speed);
    }
}