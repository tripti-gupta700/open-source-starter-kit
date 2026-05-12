// Problem: Bubble Sort
// Difficulty: Easy
// Approach: Bubble Sort
// Time: O(n^2) | Space: O(1)

public class BubbleSort {

    public static void bubbleSort(int[] arr) {
        int n = arr.length;
        for (int i = 0; i < n - 1; i++) {
            for (int j = 0; j < n - i - 1; j++) {
                if (arr[j] > arr[j + 1]) {
                    int temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                }
            }
        }
    }

    public static void main(String[] args) {

        //-----------Test Case-1------------------------
        int[] arr1 = {64, 34, 25, 12, 22};
        bubbleSort(arr1);
        System.out.print("Sorted: ");
        for (int num : arr1) System.out.print(num + " ");
        System.out.println();

        //-------------Test Case-2----------------------

        int[] arr2 = {5, 1, 4, 2, 8};
        bubbleSort(arr2);
        System.out.print("Sorted: ");
        for (int num : arr2) System.out.print(num + " ");
        System.out.println();
    }
}
