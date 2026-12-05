# include <iostream>
# include <vector>
# include <algorithm>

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

    int N, Q;

    cin >> N >> Q;
    vector<ll> A(N, 0);

    for (auto& x: A)
        cin >> x;

    for (int i=0; i<N-1; i++){
        diff.push_back(A[i+1] - A[i]);
        if (A[i+1] - A[i] < 0){
            cnt++;
        }
    }

    for (int e=0; e<Q; e++){
        int num;
        cin >> num;

        if (num == 1){
            ll i, j, v;
            cin >> i >> j >> v;

            if (i > 1)
                update(i-2, v);
            
            if (j < N)
                update(j-1, -v);
        }
        else {
            cout << (cnt > 0 ? "NO" : "YES") << '\n';
        }
    }
}