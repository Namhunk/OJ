# include <iostream>
# include <vector>
# include <queue>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int F, S, G, U, D;
    cin >> F >> S >> G >> U >> D;

    vector<int> visit(F+1, -1);
    queue<int> q;

    visit[S] = 0;
    q.push(S);

    while (!q.empty()){
        int X = q.front();
        q.pop();

        if (1 <= X+U && X+U <= F && visit[X+U] < 0){
            visit[X+U] = visit[X]+1;
            q.push(X+U);
        }

        if (1 <= X-D && X-D <= F && visit[X-D] < 0){
            visit[X-D] = visit[X]+1;
            q.push(X-D);
        }
    }

    if (visit[G] < 0)
        cout << "use the stairs" << '\n';
    else
        cout << visit[G] << '\n';
        
}