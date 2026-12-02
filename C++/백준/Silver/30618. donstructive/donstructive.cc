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

    for (int i=1; i<N+1; i+=2)
        cout << i << ' ';
    
    int s = (N % 2 == 0 ? N : N-1); // 짝수일때 N, 홀수일때 N-1
    for (int i=s; i > 0; i-=2)
        cout << i << (i > 2 ? ' ' : '\n');
}