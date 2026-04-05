// Problem: Valid Parentheses
// Difficulty: Intermediate
// Approach: Stack
// Time Complexity: O(n)
// Space Complexity: O(n)

#include <iostream>
#include <stack>
#include <string>
#include <vector>

using namespace std;

class Solution {
public:
    bool isValid(string s) {
        stack<char> st;
        for (char c : s) {
            if (c == '(' || c == '{' || c == '[') {
                st.push(c);
            } else {
                if (st.empty()) {
                    return 0;
                } else if (c == ')') {
                    if (st.top() != '(') return 0;
                } else if (c == '}') {
                    if (st.top() != '{') return 0;
                } else if (c == ']') {
                    if (st.top() != '[') return 0;
                }
                st.pop();
            }
        }
        return st.empty();
    }
};

// ---- Test Cases ----
int main() {
    Solution sol;
    vector<pair<string, bool>> test_cases = {
        {"()", true},
        {"()[]{}", true},
        {"(]", false},
        {"([)]", false},
        {"{[]}", true},
        {"(", false},
        {"]", false}
    };

    cout << "=== Valid Parentheses Test Results ===" << endl;
    for (auto& tc : test_cases) {
        bool result = sol.isValid(tc.first);
        string status = (result == tc.second) ? "PASS" : "FAIL";
        cout << "Input: '" << tc.first << "' | Expected: " << tc.second << " | Result: " << result << " | " << status << endl;
    }
    return 0;
}
