# include <iostream>
# include <vector>
# include <algorithm>
# include <deque>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    // N 가로, M 세로
    int N, M;
    cin >> N >> M;

    vector<vector<int>> arr(M, vector<int>(N, 0));
    vector<vector<int>> visit(M, vector<int>(N, 0));

    for (int i=0; i<M; i++)
        for (int j=0; j<N; j++)
            cin >> arr[i][j];


    int dx[4] = {0, 1};
    int dy[4] = {1, 0};

    deque<pair<int, int>> q;
    visit[0][0] = 1;
    q.push_back({0, 0});

    while (q.size()){
        auto [x, y] = q.front();
        q.pop_front();

        for (int i=0; i<2; i++){
            int nx, ny;
            nx = x+dx[i]; ny = y+dy[i];

            if (!(0 <= nx && nx < M && 0 <= ny && ny < N && visit[nx][ny] == 0)) continue;
            if (!arr[nx][ny]) continue;

            visit[nx][ny] = 1;
            q.push_back({nx, ny});
        }

    }

    cout << (visit[M-1][N-1] ? "Yes" : "No");
    
}

/*
진우가 거래소로 도착할 수 있는지

진우의 출발지점 0, 0
도착지점 N-1, M-1
*/