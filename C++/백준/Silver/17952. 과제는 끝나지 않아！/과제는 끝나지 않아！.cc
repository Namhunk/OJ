# include <iostream>
# include <vector>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;

    vector<pair<int, int>> stack;
    ll ans = 0;

    for (int i=0; i<N; i++){
        int num;
        cin >> num;

        if (num == 0){
            if (!stack.empty())
                stack.back().second -= 1;
        }
        else{
            int A, T;
            cin >> A >> T;
            stack.push_back({A, T-1});
        }

        if (!stack.empty() && stack.back().second == 0){
            int a = stack.back().first, b = stack.back().second;
            stack.pop_back();

            ans += a;
        }
    }

    cout << ans << '\n';
}