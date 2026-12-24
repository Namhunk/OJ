# include <iostream>
# include <set>
# include <algorithm>
# include <map>
# include <string>

using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;

    map<string, bool> visit;
    set<string, greater<string>> names;

    for (int i=0; i<n; i++){
        string name, v;
        cin >> name >> v;

        visit[name] = (v == "enter" ? 1 : 0);
        names.insert(name);
    }

    for (auto& x: names){
        if (visit[x])
            cout << x << '\n';
    }
}