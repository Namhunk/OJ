# include <iostream>
# include <vector>
# include <string>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string S;
    cin >> S;

    int N = S.size();

    vector<char> stack;
    int ans = 0;

    stack.push_back(S[0]);
    
    for (int i=1; i<N; i++){
        if (S[i] == ')'){
            stack.pop_back();

            if (S[i-1] == '('){
                ans += stack.size();
            }
            else{
                ans ++;
            }
        }
        else{
            stack.push_back(S[i]);
        }
    }

    cout << ans;
}