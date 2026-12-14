# include <iostream>
# include <vector>
# include <algorithm>
# include <cmath>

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

    vector<ll> A(N);
    for (auto& x: A)
        cin >> x;
    
    ll prev = 0, ans=0;

    for (int i=1; i<N; i++){
        ll k = max(0LL, prev+(ll)ceil(log2((double)A[i-1]/A[i])));
        ans += k;
        prev = k;
    }   
    
    cout << ans;
}
