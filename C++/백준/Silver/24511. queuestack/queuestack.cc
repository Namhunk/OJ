# include <iostream>
# include <vector>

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
    
    vector<ll> B(N, 0);
    for (auto& x: B)
        cin >> x;
    
    int M;
    cin >> M;
    
    vector<ll> C(M, 0);
    for (auto& x: C)
        cin >> x;
    
    vector<ll> ans;
    for (int i=N-1; i>=0; i--)
        if (A[i] == 0)
            ans.push_back(B[i]);
    
    for (int i=0; i<M; i++)
        ans.push_back(C[i]);
    
    int L = ans.size();
    for (int i=0; i<M; i++)
        cout << ans[i] << (i<M-1 ? ' ' : '\n');

}