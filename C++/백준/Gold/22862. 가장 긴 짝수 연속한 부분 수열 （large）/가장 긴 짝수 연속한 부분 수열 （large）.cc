# include <iostream>
# include <vector>

using namespace std;
using ll = long long;


int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, K;
    cin >> N >> K;

    vector<int> S(N, 0);
    for (auto& x: S)
        cin >> x;
    
    vector<int> arr = {0};
    int cnt = 0;

    for (int i=0; i<N; i++){
        if (S[i] % 2 == 0){
            cnt++;
        }
        else{
            arr.push_back(cnt);
            cnt = 0;
        }
    }

    if (cnt > 0)
        arr.push_back(cnt);

    int M = arr.size();
    for (int i=1; i<M; i++)
        arr[i] = arr[i] + arr[i-1];
    
    int ans = 0;
    for (int i=0; i<M; i++){
        int cur = arr[i] - arr[(i-(K+1) >= 0 ? i-(K+1) : 0)];

        if (cur > ans)
            ans = cur;
    }
    cout << ans;
}
