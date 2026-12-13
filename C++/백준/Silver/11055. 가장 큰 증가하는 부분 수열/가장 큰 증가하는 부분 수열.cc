# include <iostream>
# include <vector>
# include <algorithm>

using namespace std;
using ll = long long;

const int MAX = 1e5;
vector<pair<int, ll>> down[MAX+1];
vector<int> up[MAX+1];

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;

    vector<int> A(N, 0);
    vector<int> DP(N, 0);

    for (int i=0; i<N; i++){
        int K;
        cin >> K;

        A[i] = K;
        DP[i] = K;
    }

    for (int i=0; i<N; i++)
    for (int j=0; j<i; j++)
    if (A[j] < A[i])
                DP[i] = max(DP[i], DP[j]+A[i]);
                
    int ans = 0;
    for (int i=0; i<N; i++)
        ans = max(ans, DP[i]);
    
    cout << ans;
    
}
