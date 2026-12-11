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

    int N, M, K, S, T;
    cin >> N >> M >> K >> S >> T;

    for (int i=0; i<M; i++){
        ll a, b, t;
        cin >> a >> b >> t;

        down[a].push_back({b, t});
        up[b].push_back(a);
        
    }

    vector<vector<ll>> arr(K+1, vector<ll>(N+1, -1));
    arr[0][S] = 0;
    for (int k=0; k<K+1; k++){
        for (int x=1; x<N+1; x++){
            if (arr[k][x] < 0) continue;

            int nx, nt;
            for (int i=0; i<down[x].size(); i++){
                nx = down[x][i].first; nt = down[x][i].second;
                arr[k][nx] = max(arr[k][nx], arr[k][x] + nt);
            }

            if (k >= K) continue;

            for (int i=0; i<up[x].size(); i++){
                nx = up[x][i];
                arr[k+1][nx] = max(arr[k+1][nx], arr[k][x]);
            }
        }
    }

    ll ans = -1;
    for (int k=0; k<K+1; k++)
        ans = max(ans, arr[k][T]);
    
    cout << ans;

}
