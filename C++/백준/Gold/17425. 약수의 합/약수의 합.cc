# include <iostream>
# include <vector>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    const int MAX = 1e6;
    vector<ll> P(MAX+1, 1);
    P[0] = 0;

    for (int i=2; i<MAX+1; i++){
        for (int j=i; j<MAX+1; j+=i){
            P[j] += i;
        }
    }

    for (int i=1; i<MAX+1; i++)
        P[i] = P[i] + P[i-1];

    int T;
    cin >> T;

    for (int i=0; i<T; i++){
        int N;
        cin >> N;

        cout << P[N] << '\n';
    }
}

/*
N의 약수들을 구함

N의 모든 약수의 합은 f(N)
x보다 작거나 같은 모든 자연수 y의 f(y)를 더한 값은 g(x)로 표현

g(x) = f(1) + f(2) + f(3) + ... + f(x)

에테체?
*/