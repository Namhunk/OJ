# include <iostream>
# include <vector>

using namespace std;
using ll = long long;

const int MAX = 1e6;
int arr[MAX+1] = {0};
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, MOD = 15746;
    cin >> N;

    vector<ll> DP(N+2, 0);
    DP[1] = 1;
    DP[2] = 1;

    for (int i=3; i<N+1; i++)
        DP[i] = DP[i-1] + DP[i-2];

    cout << DP[N];

}