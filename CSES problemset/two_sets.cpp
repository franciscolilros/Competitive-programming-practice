
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

void solve() {
    ll n;
    cin >> n;

    if (n % 4 != 0 && n % 4 != 3) {
        cout << "NO\n";
        return;
    }

    cout << "YES\n";

    vector<ll> a, b;

    if (n % 4 == 0) {
        for (ll i = 1; i <= n; i += 4) {
            a.push_back(i);
            a.push_back(i + 3);

            b.push_back(i + 1);
            b.push_back(i + 2);
        }
    } else {
        a.push_back(1);
        a.push_back(2);
        b.push_back(3);

        for (ll i = 4; i <= n; i += 4) {
            a.push_back(i);
            a.push_back(i + 3);

            b.push_back(i + 1);
            b.push_back(i + 2);
        }
    }

    cout << a.size() << '\n';
    for (ll x : a) cout << x << ' ';
    cout << '\n';

    cout << b.size() << '\n';
    for (ll x : b) cout << x << ' ';
    cout << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();
}
