// Problem: Count Vowels in a String
// Difficulty: Easy
// Approach: Linear Search
// Time: O(n) | Space: O(1)

public class CountVowels {
    
    public static int countVowels(String s) {
        int count = 0;
        String vowels = "aeiouAEIOU";
        
        for (char c : s.toCharArray()) {
            if (vowels.indexOf(c) != -1) {
                count++;
            }
        }
        
        return count;
    }
    
    public static void main(String[] args) {
        
        //------------------Test Cases------------------------
        
        System.out.println(countVowels("hello"));        // 2
        System.out.println(countVowels("programming"));  // 3
        System.out.println(countVowels("AEIOU"));        // 5
    }
} 
