// Problem: Linear Search
// Difficulty: Easy
// Approach: Linear Search
// Time: O(n) | Space: O(1)

public class LinearSearch {

    public static int linearSearch(int[] arr, int target) {
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == target) {
                return i; // target found, return index 
            }
        }
        return -1; // if target not found
    }

    public static void main(String[] args) {
        int[] arr = {10, 20, 30, 40, 50};

        //------------------Test Cases---------------------------
        
        System.out.println(linearSearch(arr, 30));  // 2
        System.out.println(linearSearch(arr, 10));  // 0
        System.out.println(linearSearch(arr, 99));  // -1
    }
}
