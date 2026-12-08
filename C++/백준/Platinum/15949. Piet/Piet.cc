# include <iostream>
# include <vector>
# include <deque>
# include <map>

using namespace std;
using ll = long long;

vector<vector<char>> arr(100, vector<char>(100, 0));
vector<vector<int>> num(100, vector<int>(100, -1));
map<int, vector<vector<pair<int, int>>>> P;

int dx[4] = {0, 1, 0, -1};
int dy[4] = {1, 0, -1, 0};

pair<int, int> check_best(int x, int y, int dp, int cc){
    int a = dx[dp];
    int b = dy[dp];
    int c = dx[(dp + (cc ? 1 : 3)) % 4];
    int d = dy[(dp + (cc ? 1 : 3)) % 4];

    return {a*x + b*y, c*x + d*y};
}

vector<int> ret_nxt(int N, int M, int key, int dp, int cc){
    int lx = P[key][dp][cc].first;
    int ly = P[key][dp][cc].second;
    int r = dx[dp];
    int c = dy[dp];

    int nx = lx + r, ny = ly + c;

    if (!(0 <= nx && nx < N && 0 <= ny && ny < M && arr[nx][ny] != 'X'))
        return {0, nx, ny};
    
    return {1, nx, ny};
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, M;
    cin >> N >> M;

    for (int i=0; i<N; i++)
        for (int j=0; j<M; j++)
            cin >> arr[i][j];
    
    deque<pair<int, int>> q;
    int cnt = 0;

    for (int i=0; i<N; i++){
        for (int j=0; j<M; j++){
            if (arr[i][j] == 'X' || num[i][j] != -1) continue;
            num[i][j] = cnt;
            vector<vector<pair<int, int>>> best(4, vector<pair<int, int>>(2, {i, j}));
            q.push_back({i, j});

            while (!q.empty()){
                auto [x, y] = q.front();
                q.pop_front();

                for (int k=0; k<4; k++){
                    int nx = x + dx[k], ny = y + dy[k];
                    if (!(0 <= nx && nx < N && 0 <= ny && ny < M && num[nx][ny] == -1)) continue;
                    if (arr[i][j] != arr[nx][ny]) continue;

                    num[nx][ny] = cnt;
                    q.push_back({nx, ny});

                    for (int dp=0; dp<4; dp++)
                        for (int cc=0; cc<2; cc++)
                            if (check_best(nx, ny, dp, cc) > check_best(best[dp][cc].first, best[dp][cc].second, dp, cc)){
                                best[dp][cc].first = nx;
                                best[dp][cc].second = ny;
                            }
                }

            }

            P[cnt] = best;
            cnt++;
        }   
    }

    deque<vector<int>> dq;
    vector<char> ans;
    dq.push_back({0, 0, 0, 0, 0});

    ans.push_back(arr[0][0]);
    while (!dq.empty()){
        int x, y, dp, cc, t;
        x = dq.front()[0]; y = dq.front()[1]; dp = dq.front()[2]; cc = dq.front()[3]; t = dq.front()[4];
        dq.pop_front();
        if (t >= 4) break;
        
        int key = num[x][y];

        vector<int> nxt = ret_nxt(N, M, key, dp, cc);
        
        if (nxt[0]){
            ans.push_back(arr[nxt[1]][nxt[2]]);
            dq.push_back({nxt[1], nxt[2], dp, cc, 0});
            continue;
        }

        cc ^= 1;

        nxt = ret_nxt(N, M, key, dp, cc);
        if (nxt[0]){
            ans.push_back(arr[nxt[1]][nxt[2]]);
            dq.push_back({nxt[1], nxt[2], dp, cc, 0});
            continue;
        }

        dp = (dp + 1) % 4;
        dq.push_back({x, y, dp, cc, t+1});
    }

    for (auto& x: ans)
        cout << x;
}
