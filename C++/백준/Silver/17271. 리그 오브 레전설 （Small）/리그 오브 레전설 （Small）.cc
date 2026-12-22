# include <iostream>
# include <vector>
# include <deque>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, M, MOD = 1000000007;

    cin >> N >> M;

    vector<ll> arr(N+1, 0);

    for (int i=0; i<M; i++)
        arr[i] = 1;
    
    for (int i=M; i<N+1; i++)
        arr[i] = (arr[i-M] % MOD + arr[i-1] % MOD) % MOD;
    
    cout << arr[N];
}