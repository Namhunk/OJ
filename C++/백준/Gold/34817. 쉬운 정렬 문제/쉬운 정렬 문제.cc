# include <iostream>
# include <vector>
# include <map>
# include <deque>
# include <cmath>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    ll N, K;
    cin >> N >> K;

    vector<ll> A(N, 0);
    for (auto& x: A)
        cin >> x;
    
    ll MAX = -1;
    for (int i=0; i<N; i++){
        if (MAX - A[i] > K){
            cout << "NO";
            return 0;
        }

        MAX = (A[i] > MAX ? A[i] : MAX);
    }
    cout << "YES";

}
