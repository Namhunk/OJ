# include <iostream>
# include <vector>
# include <deque>
# include <string>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    deque<char> left;
    deque<char> right;

    string S;
    cin >> S;

    for (int i=0; i<S.size(); i++)
        left.push_back(S[i]);

    int M;
    cin >> M;

    for (int i=0; i<M; i++){
        char x;
        cin >> x;

        if (x == 'L' && !left.empty()){
            right.push_front(left.back());
            left.pop_back();
        }

        if (x == 'D' && !right.empty()){
            left.push_back(right.front());
            right.pop_front();
        }

        if (x == 'B' && !left.empty()){
            left.pop_back();
        }

        if (x == 'P'){
            char y;
            cin >> y;

            left.push_back(y);
        }
    }

    for (auto& x: left)
        cout << x;
    
    for (auto& x: right)
        cout << x;
}