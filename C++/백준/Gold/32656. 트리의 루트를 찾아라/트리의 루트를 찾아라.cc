# include <iostream>
# include <vector>

using namespace std;
using ll = long long;

const int MAX = 200000;
vector<int> G[MAX+1];
int visit[MAX+1] = {0};

void solve(int cur, int x){
    if (cur != x){
        for (auto& nx: G[cur]){
            if (nx == x) continue;
            if (visit[nx]) continue;
            visit[nx] = 1;
            solve(nx, x);
        }
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;

    for (int i=0; i<N-1; i++){
        int u, v;
        cin >> u >> v;

        G[u].push_back(v);
        G[v].push_back(u);
    }

    int a, b, x;
    cin >> a >> b >> x;

    visit[a] = 1;
    visit[b] = 1;
    solve(a, x);
    solve(b, x);
    visit[x] = 0;

    int ans = 0;
    for (int i=1; i<N+1; i++)
        if (visit[i] == 0)
            ans++;

    cout << ans;
}
