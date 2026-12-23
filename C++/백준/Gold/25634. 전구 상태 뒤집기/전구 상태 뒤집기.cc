# include <iostream>
# include <vector>
# include <deque>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    
    cin >> N;

    vector<int> a(N, 0);
    vector<int> b(N, 0);

    for (auto& x: a)
        cin >> x;
    
    for (auto&x : b)
        cin >> x;
    
    ll ans = 0, start = 0, end = 0, add = -1e9;

    for (int i=0; i<N; i++){
        if (b[i] == 1){
            ans += a[i];
            end -= a[i];
        }
        else{
            end += a[i];
        }

        add = (add < end - start ? end-start : add);
        start = (start > end ? end : start);
    }

    cout << ans + add;
}