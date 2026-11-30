# include <iostream>
# include <vector>
# include <numeric>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;

    vector<int> A(N, 0);
    for (auto& x: A)
        cin >> x;

    int ans = 0, prev = 0;
    for (int j=0; j<N; j++){
        if (A[j] > prev)
            ans += (A[j] - prev);

        prev = A[j];
    }

    cout << ans;

}