# include <iostream>
# include <vector>
# include <deque>

using namespace std;
using ll = long long;
int cnt = 0;
vector<ll> diff;

void update(int k, ll v){
    cnt -= (diff[k] < 0);
    diff[k] += v;
    cnt += (diff[k] < 0);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, L;

    cin >> N >> L;
    vector<ll> A(N, 0);

    for (auto& x: A)
        cin >> x;
    
    vector<ll> D(N, 0);
    deque<ll> q;
    for (int i=0; i<N; i++){
        ll cur = A[i];

        while (!q.empty() && A[q.back()] >= cur)
            q.pop_back();
        
        q.push_back(i);

        while (q.front() <= i - L)
            q.pop_front();
        
        D[i] = A[q.front()];
    }

    for (int i=0; i<N; i++)
        cout << D[i] << (i < N-1 ? ' ' : '\n');
}