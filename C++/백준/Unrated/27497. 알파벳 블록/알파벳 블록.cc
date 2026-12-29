# include <iostream>
# include <vector>
# include <deque>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;

    vector<int> stack;
    deque<char> dq;

    for (int i=0; i<N; i++){
        int num;
        char v;

        cin >> num;

        if (num == 1){
            cin >> v;
            dq.push_back(v);
            stack.push_back(1);
        }
        else if (num == 2){
            cin >> v;
            dq.push_front(v);
            stack.push_back(2);
        }
        else{
            if (!stack.empty()){
                if (stack.back() == 1){
                    dq.pop_back();
                }
                else{
                    dq.pop_front();
                }
                stack.pop_back();
            }
        }

    }

    if (dq.size() == 0)
        cout << 0;
    else
        for (auto& x: dq)
            cout << x;
            
}