#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

void solve() {
    // Ejemplo: suma de un array. Sustituye por tu solución.
    // int n;
    // cin >> n;
    // vector<ll> a(n);
    // for (ll &x : a) cin >> x;
    // cout << accumulate(all(a), 0LL) << '\n';

    string s;
    cin >> s;
    int max_len = 1, cur = 1;
    for (int i = 1; i < (int)s.size(); ++i) {
        if (s[i] == s[i-1]) {
            ++cur;
            max_len = max(max_len, cur);
        } else {
            cur = 1;
        }
    }
    cout << max_len << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    // cin >> t;  // borra esta línea si hay un solo caso
    while (t--) solve();
}