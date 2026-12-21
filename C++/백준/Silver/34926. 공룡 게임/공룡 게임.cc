# include <iostream>
# include <vector>
# include <deque>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, K;

    cin >> N >> K;

    vector<char> S(N);

    for (auto& x: S)
        cin >> x;
    
    deque<int> q;
    q.push_back(0);

    vector<bool> visit(N, false);
    visit[0] = true;

    for (int i=0; i<N; i++){
        if (!visit[i]) continue;

        if (i+1 < N && !visit[i+1] && S[i+1] != '#')
            visit[i+1] = true;
        
        if (i+K < N && !visit[i+K] && S[i+K] != '#')
            visit[i+K] = true;
    }

    if (visit[N-1])
        cout << "YES" << '\n';
    else
        cout << "NO" << '\n';
}