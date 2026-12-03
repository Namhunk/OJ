# include <iostream>
# include <vector>
# include <utility>
# include <algorithm>

using namespace std;
using ll = long long;

int visit[100001] = {0};
vector<pair<int, int>> ans;
vector<pair<int, int>> G[1000001];
vector<int> stack;
int idx = 0;

int solve(int x, int be){
    idx++;
    visit[x] = idx;
    int low = idx;

    for (auto& nxt: G[x]){
        auto [nx, ce] = nxt;
        
        if (be == ce) continue;
        if (visit[nx] == 0){
            stack.push_back(ce);
            int lx = solve(nx, ce);
            low = min(low, lx);
            if (lx >= visit[x]){
                vector<int> temp;

                while (1){
                    int e = stack.back();
                    stack.pop_back();
                    temp.push_back(e);

                    if (e == ce) break;
                }
                if (temp.size() < 2){
                    int l, r;
                    l = (x < nx ? x : nx);
                    r = (x > nx ? x : nx);
                    ans.push_back({l, r});
                }
            }
        }
        else if (visit[x] >= visit[nx]){
            stack.push_back(ce);
            low = min(low, visit[nx]);
        }
    }
    
    return low;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int V;
    ll E;
    cin >> V >> E;

    for (int i=0; i<E; i++){
        int A, B;
        cin >> A >> B;
        G[A].push_back({B, i});
        G[B].push_back({A, i});
    }

    for (int i=1; i<V+1; i++){
        if (visit[i] == 0)
            solve(i, -1);
    }

    int k = ans.size();
    cout << k << '\n';
    sort(ans.begin(), ans.end());
    for (int i=0; i<k; i++)
        cout << ans[i].first << ' ' << ans[i].second << '\n';
}