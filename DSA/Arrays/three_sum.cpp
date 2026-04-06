/*
 * Problem: 3Sum (LeetCode #15)
 * Difficulty: Medium
 *
 * Given an integer array nums, return all triplets [nums[i], nums[j], nums[k]]
 * such that i != j, i != k, j != k, and nums[i] + nums[j] + nums[k] == 0.
 * The solution set must not contain duplicate triplets.
 *
 * Approach: Sorting + Two Pointers
 * Time Complexity  : O(n²)
 * Space Complexity : O(1) — excluding output array
 *
 * Author: Purvanshi Girdhar
 */

#include <vector>
#include <algorithm>
using namespace std;

class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        vector<vector<int>> result;
        int n = nums.size();

        // Step 1: Sort the array
        // Sorting allows us to use two pointers and easily skip duplicates
        sort(nums.begin(), nums.end());

        // Step 2: Fix one element and find the other two using two pointers
        for (int i = 0; i < n - 2; i++) {

            // Skip duplicate values for the fixed element
            // to avoid duplicate triplets in the result
            if (i > 0 && nums[i] == nums[i - 1]) continue;

            int left = i + 1;
            int right = n - 1;

            // Step 3: Two pointer approach
            while (left < right) {
                int sum = nums[i] + nums[left] + nums[right];

                if (sum == 0) {
                    // Found a valid triplet
                    result.push_back({nums[i], nums[left], nums[right]});

                    // Skip duplicates for left pointer
                    while (left < right && nums[left] == nums[left + 1]) left++;

                    // Skip duplicates for right pointer
                    while (left < right && nums[right] == nums[right - 1]) right--;

                    // Move both pointers inward
                    left++;
                    right--;

                } else if (sum < 0) {
                    // Sum is too small, move left pointer right to increase sum
                    left++;

                } else {
                    // Sum is too large, move right pointer left to decrease sum
                    right--;
                }
            }
        }

        return result;
    }
};

/*
 * Example Walkthrough:
 * Input : nums = [-1, 0, 1, 2, -1, -4]
 * Sorted: [-4, -1, -1, 0, 1, 2]
 *
 * i=0, nums[i]=-4 → left=1, right=5 → sum=-4+-1+2=-3 (too small) → left++
 * i=1, nums[i]=-1 → left=2, right=5 → sum=-1+-1+2=0  → found! [-1,-1,2]
 *                 → left=3, right=4 → sum=-1+0+1=0    → found! [-1,0,1]
 * i=2, nums[i]=-1 → duplicate, skip
 *
 * Output: [[-1,-1,2], [-1,0,1]]
 */