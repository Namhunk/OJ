# include <iostream>
# include <vector>
# include <algorithm>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int L, n;

    cin >> L;
    vector<int> S(L+1, 0);
    for (int i=1; i<L+1; i++)
        cin >> S[i];

    sort(S.begin(), S.end());
    cin >> n;

    int s = -1, e = -1;
    for (int i=0; i<L; i++){
        if (S[i] < n  && n < S[i+1] && S[i]+1 != S[i+1]-1){
            s = S[i]+1; e = S[i+1]-1;
            break;
        }
    }
    
    if (s == -1 || e == -1){
        cout << 0;
    }
    else{
        int l, r, ans;
        l = n - s;
        r = e - n;
        ans = l * (r+1) + r;
        cout << ans;
    }
}