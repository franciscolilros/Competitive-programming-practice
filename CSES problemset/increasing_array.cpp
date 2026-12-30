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

    ll n;
    cin >> n;
    ll cur = 0;
    ll a, res = 0;
    for (int i = 0; i < n; ++i) {
        cin >> a;
        if (a < cur) {
            res += (cur - a);
        } else {
            cur = a;
        }
    }
    cout << res << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    // cin >> t;  // borra esta línea si hay un solo caso
    while (t--) solve();
}