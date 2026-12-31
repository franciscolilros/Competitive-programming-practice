#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

void solve() {
    // Ejemplo: suma de un array. Sustituye por tu solución.
    ll n;
    cin >> n;

    for (ll k = 1; k <= n; ++k) {
        ll total = k * k * (k * k - 1) / 2;

        ll atacan = 4 * (k - 1) * (k - 2);

        cout << total - atacan << '\n';
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    // cin >> t;  // borra esta línea si hay un solo caso
    while (t--) solve();
}