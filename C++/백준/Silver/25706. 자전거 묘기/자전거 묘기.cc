# include <iostream>
# include <vector>
# include <algorithm>

using namespace std;
using ll = long long;

const int MAX = 1e6;
int arr[MAX+1] = {0};
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;

    vector<int> arr(N+1, 0);
    for (int i=1; i<N+1; i++){
        cin >> arr[i];
    }

    vector<int> DP(N+1, 0);
    DP[N] = 1;

    for (int i=N-1; i>0; i--){
        int nxt = arr[i];

        if (nxt+i+1 <= N)
            DP[i] = DP[nxt+i+1] + 1;
        else
            DP[i] = 1;
    }

    for (int i=1; i<N+1; i++)
        cout << DP[i] << (i < N ? ' ' : '\n');

}