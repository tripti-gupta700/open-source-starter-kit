 
// Problem: Reverse a String
// Difficulty: Easy
// Approach: Two Pointer / StringBuilder
// Time: O(n) | Space: O(n)

public class ReverseString {

    public static String reverseString(String s) {
        StringBuilder sb = new StringBuilder(s);
        return sb.reverse().toString();
    }

    public static void main(String[] args) {

        //----------------Test Cases---------------------------
        System.out.println(reverseString("hello"));    // olleh
        System.out.println(reverseString("world"));    // dlrow
        System.out.println(reverseString("Java"));     // avaJ
    }
}