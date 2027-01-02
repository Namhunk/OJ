# include <iostream>
# include <vector>
# include <queue>

using namespace std;
using ll = long long;

int solve(int I, pair<int, int> start, pair<int, int> end){
    vector<vector<int>> visit(I, vector<int>(I, -1));
    queue<pair<int, int>> q;

    int dist[2][2] = {{1, 2}, {2, 1}};
    int dirs[4][2] = {{-1, -1}, {-1, 1}, {1, -1}, {1, 1}};
    
    int sx, sy;
    sx = start.first; sy = start.second;

    visit[sx][sy] = 0;
    q.push({sx, sy});

    while (!q.empty()){
        int x, y;
        x = q.front().first; y = q.front().second;
        q.pop();

        if (x == end.first && y == end.second) return visit[x][y];

        for (int i=0; i<2; i++){
            for (int j=0; j<4; j++){
                int nx, ny;
                nx = x + dist[i][0] * dirs[j][0];
                ny = y + dist[i][1] * dirs[j][1];

                if (!(0 <= nx && nx < I && 0 <= ny && ny < I && visit[nx][ny] < 0)) continue;

                visit[nx][ny] = visit[x][y] + 1;
                q.push({nx, ny});
            }
        }
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T, I;
    pair<int, int> start;
    pair<int, int> end;

    cin >> T;

    for (int i=0; i<T; i++){
        cin >> I;
        cin >> start.first >> start.second;
        cin >> end.first >> end.second;

        cout << solve(I, start, end) << '\n';
    }
}