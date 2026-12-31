# include <iostream>
# include <vector>
# include <queue>
# include <functional>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, M, K, X;
    cin >> N >> M >> K >> X;

    vector<vector<int>> G(N+1);
    for (int i=0; i<M; i++){
        int A, B;
        cin >> A >> B;

        G[A].push_back(B);
    }
    int INF = 1e9;

    vector<int> visit(N+1, INF);
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;

    pq.push({0, X});
    visit[X] = 0;

    while (!pq.empty()){
        int d = pq.top().first, x = pq.top().second;
        pq.pop();

        if (d > visit[x]) continue;

        for (auto& nx: G[x]){
            if (d+1 >= visit[nx]) continue;
            visit[nx] = d+1;
            pq.push({d+1, nx});
        }
    }

    vector<int> ans;
    for (int i=1; i<N+1; i++)
        if (visit[i] == K)
            ans.push_back(i);

    if (ans.size() <= 0)
        cout << -1 << '\n';
    else
        for (auto& x: ans)
            cout << x << '\n';
}