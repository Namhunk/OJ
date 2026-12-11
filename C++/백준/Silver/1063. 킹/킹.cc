# include <iostream>
# include <map>
# include <string>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    char k, r;
    int kx, ky, rx, ry, N;
    cin >> k >> ky >> r >> ry >> N;

    kx = (int)k - 64;
    rx = (int)r - 64;

    map<string, int> dirs = {
        {"R", 0},
        {"L", 1},
        {"B", 2},
        {"T", 3},
        {"RT", 4},
        {"LT", 5},
        {"RB", 6},
        {"LB", 7}
    };

    int dx[8] = {1, -1, 0, 0, 1, -1, 1, -1};
    int dy[8] = {0, 0, -1, 1, 1, 1, -1, -1};

    for (int i=0; i<N; i++){
        string D;
        cin >> D;
        int d = dirs[D];

        if (!(0 < kx+dx[d] && kx+dx[d] <= 8 && 0 < ky+dy[d] && ky+dy[d] <= 8)) continue;
        if (kx+dx[d] == rx && ky+dy[d] == ry){
            if (!(0 < rx+dx[d] && rx+dx[d] <= 8 && 0 < ry+dy[d] && ry+dy[d] <= 8)) continue;
            rx += dx[d];
            ry += dy[d];
        }

        kx += dx[d];
        ky += dy[d];
    }

    cout << (char)(kx+64) << ky << '\n';
    cout << (char)(rx+64) << ry;

}
