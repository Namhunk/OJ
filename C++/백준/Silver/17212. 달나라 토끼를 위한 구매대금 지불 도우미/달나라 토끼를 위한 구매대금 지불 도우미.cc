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

    int N, MAX=1e9;
    cin >> N;

    vector<int> arr(N+1, MAX);
    arr[0] = 0;

    for (int i=1; i<N+1; i++){
        if (i-1 >= 0)
            arr[i] = min(arr[i], arr[i-1]+1);
        
        if (i-2 >= 0)
            arr[i] = min(arr[i], arr[i-2]+1);
        
        if (i-5 >= 0)
            arr[i] = min(arr[i], arr[i-5]+1);
        
        if (i-7 >= 0)
            arr[i] = min(arr[i], arr[i-7]+1);
    }

    cout << arr[N];

}