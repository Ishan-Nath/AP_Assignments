package AP_Assignments;

import java.util.ArrayList;
import java.util.Scanner;

public class BookSearch {
    public static void main(String[] args) {
        
        // Create ArrayList to store book titles
        ArrayList<String> books = new ArrayList<>();

        // Add at least 5 books
        books.add("The Alchemist");
        books.add("Atomic Habits");
        books.add("The Power of Habit");
        books.add("Introduction to Algorithms");
        books.add("Clean Code");

        // Take input from user
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter a word to search in book titles: ");
        String searchWord = sc.nextLine().toLowerCase();

        System.out.println("\nBooks containing \"" + searchWord + "\":");

        boolean found = false;

        // Search for books containing the word
        for (String book : books) {
            if (book.toLowerCase().contains(searchWord)) {
                System.out.println(book);
                found = true;
            }
        }

        if (!found) {
            System.out.println("No matching books found.");
        }

        sc.close();
    }
}
