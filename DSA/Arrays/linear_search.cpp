// Includes edge case handling and complexity analysis

#include <iostream>
#include <vector>
using namespace std;

/*
 Linear Search Function
 Returns index of target if found, else -1
*/
int linearSearch(vector<int>& arr, int target) {
    
    // Empty array
    if (arr.empty()) {
        return -1;
    }

    for (int i = 0; i < arr.size(); i++) {
        if (arr[i] == target) {
            return i; // returns first occurrence
        }
    }

    // Element not found
    return -1;
}

int main() {
    vector<int> arr = {10, 20, 30, 20, 50};
    int target = 20;

    int result = linearSearch(arr, target);

    if (result != -1) {
        cout << "Element found at index: " << result << endl;
    } else {
        cout << "Element not found" << endl;
    }

    return 0;
}

/*
Time Complexity:
Best Case: O(1) - element at first position
Worst Case: O(n) - element at end or not present
Space Complexity:
O(1) - no extra space used
*/