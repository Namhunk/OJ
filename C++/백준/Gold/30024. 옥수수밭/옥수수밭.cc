# include <iostream>
# include <vector>
# include <queue>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    priority_queue<vector<int>> pq;

    int N, M;
    cin >> N >> M;

    vector<vector<int>> A(N, vector<int>(M, 0));

    for(int i=0; i<N; i++)
        for (int j=0; j<M; j++)
            cin >> A[i][j];
    
    int K;
    cin >> K;

    vector<vector<int>> visit(N, vector<int>(M, -1));
    for (int j=0; j<M; j++){
        if (visit[0][j] < 0){
            visit[0][j] = 0;
            pq.push({A[0][j], 0, j});
        }

        if (visit[N-1][j] < 0){
            visit[N-1][j] = 0;
            pq.push({A[N-1][j], N-1, j});
        }
    }

    for (int i=0; i<N; i++){
        if (visit[i][0] < 0){
            visit[i][0] = 0;
            pq.push({A[i][0], i, 0});
        }

        if (visit[i][M-1] < 0){
            visit[i][M-1] = 0;
            pq.push({A[i][M-1], i, M-1});
        }
    }

    int dx[4] = {-1, 1, 0, 0};
    int dy[4] = {0, 0, -1, 1};

    int cnt = 0;
    while (cnt < K && !pq.empty()){
        int x = pq.top()[1], y = pq.top()[2];
        pq.pop();
        cnt++;

        cout << x+1 << " " << y+1 << '\n';

        for (int i=0; i<4; i++){
            int nx, ny;
            nx = x+dx[i];
            ny = y+dy[i];

            if (!(0 <= nx && nx < N && 0 <= ny && ny < M)) continue;
            if (visit[nx][ny] < 0){
                visit[nx][ny] = 0;
                pq.push({A[nx][ny], nx, ny});
            }
        }
    }
}