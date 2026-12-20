# include <iostream>
# include <vector>
# include <string>

using namespace std;
using ll = long long;

const int MAX = 1e6;
int arr[MAX+1] = {0};
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;

    string S;
    cin >> S;

    vector<int> arr(N+1, 0);
    int r = N-1;
    while (r >= 0){
        int m = 1;
        arr[r] = arr[r+1]+1;

        for (int i=1; i<3; i++){
            if (r-i < 0) break;
            if (S[r-i] == '0') continue;
            int cur = stoi(S.substr(r-i, i+1));
            if (!(1 <= cur && cur <= 641)) break;
            arr[r-i] = arr[r];
            m = i+1;
        }

        r -= m;
    }

    cout << arr[0];
}