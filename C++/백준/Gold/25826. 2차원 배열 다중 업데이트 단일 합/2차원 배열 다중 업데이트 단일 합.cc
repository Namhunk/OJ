# include <iostream>
# include <vector>
# include <numeric>

using namespace std;
using ll = long long;

ll solve(int n, int m, int a, int b, int c, int d, vector<vector<ll>>& A, vector<vector<ll>>& arr){
    for (int i=1; i<n+2; i++){
        for (int j=1; j<n+2; j++){
            arr[i][j] += (arr[i-1][j] + arr[i][j-1] - arr[i-1][j-1]);
        }
    }

    ll ans = 0;

    for (int i=a+1; i<c+2; i++){
        ans += accumulate(A[i].begin()+b+1, A[i].begin()+d+2, 0LL);
        ans += accumulate(arr[i].begin()+b+1, arr[i].begin()+d+2, 0LL);
    }
    
    return ans;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;

    vector<vector<ll>> A(n+2, vector<ll>(n+2, 0));
    vector<vector<ll>> arr(n+2, vector<ll>(n+2, 0));

    for (int i=1; i<n+1; i++){
        for (int j=1; j<n+1; j++){
            cin >> A[i][j];
        }
    }

    for (int j=0; j<m; j++){
        int num, a, b, c, d, k;
        cin >> num;

        if (num == 1){
            cin >> a >> b >> c >> d >> k;
            arr[a+1][b+1] += k;
            arr[a+1][d+2] -= k;
            arr[c+2][b+1] -= k;
            arr[c+2][d+2] += k;
        }
        else{
            cin >> a >> b >> c >> d;
            cout << solve(n, m, a, b, c, d, A, arr);
        }
    }
}