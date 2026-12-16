# include <iostream>
# include <vector>
# include <set>
# include <string>
# include <deque>

using namespace std;
using ll = long long;

const int MAX = 1e6;
int arr[MAX+1] = {0};
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, MOD = 15746;
    cin >> N;

    vector<int> DP(N+1, 0);
    DP[1] = 1;
    DP[2] = 2;

    for (int i=3; i<N+1; i++)
        DP[i] = (DP[i-1] % MOD + DP[i-2] % MOD) % MOD;

    cout << DP[N];

}