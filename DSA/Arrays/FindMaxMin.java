 
// Problem: Find Max and Min in Array
// Difficulty: Easy
// Approach: Linear Search
// Time: O(n) | Space: O(1)

public class FindMaxMin {
    
    public static int[] findMaxMin(int[] arr) {
        int max = arr[0];
        int min = arr[0];
        
        for (int num : arr) {
            if (num > max) max = num;
            if (num < min) min = num;
        }
        
        return new int[]{max, min};
    }
    
    public static void main(String[] args) {

        //-----------------Test Cases-------------------------------
        
        int[] result1 = findMaxMin(new int[]{3, 1, 7, 2, 9});
        System.out.println("Max: " + result1[0] + ", Min: " + result1[1]); // Max: 9, Min: 1
        
        int[] result2 = findMaxMin(new int[]{10, 20, 5, 8});
        System.out.println("Max: " + result2[0] + ", Min: " + result2[1]); // Max: 20, Min: 5
        
        int[] result3 = findMaxMin(new int[]{-3, -1, -7});
        System.out.println("Max: " + result3[0] + ", Min: " + result3[1]); // Max: -1, Min: -7
    }
}