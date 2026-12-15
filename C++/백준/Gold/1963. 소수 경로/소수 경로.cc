# include <iostream>
# include <vector>
# include <map>
# include <deque>
# include <cmath>

using namespace std;
using ll = long long;

const int MAX = 1e4;
vector<bool> arr(MAX+1, true);
vector<int> P;

int solve(int A, int B){
    map<int, int> visit;
    for (auto& x: P)
        visit[x] = 1e5;

    deque<int> q;
    q.push_back(A);
    visit[A] = 0;
    
    while (!q.empty()){
        int x = q.front();
        q.pop_front();

        for (int i=0; i<4; i++){
            for (int j=0; j<10; j++){
                if (i == 0 && j == 0) continue;
                int nx, a, b;
                a = pow(10, 3-i);
                b = pow(10, 3-i+1);
                
                nx = a * j;
                nx += x % a;
                nx += x / b * b;

                if (!arr[nx]) continue;

                if (visit[nx] > visit[x]+1){
                    visit[nx] = visit[x]+1;
                    q.push_back(nx);
                }
            }
        }
    }
    return visit[B];
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    arr[0] = false;
    arr[1] = false;
    for (int i=2; i<MAX+1; i++){
        if (!arr[i]) continue;
        for (int j=i*2; j<MAX+1; j+=i){
            if (arr[j])
                arr[j] = false;
        }

        if (i >= 1000)
            P.push_back(i);
    }

    int T;
    cin >> T;

    for (int i=0; i<T; i++){
        int A, B;
        cin >> A >> B;
        cout << solve(A, B) << '\n';
    }
}
