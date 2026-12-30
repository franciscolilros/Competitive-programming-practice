#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

void solve() {
    // Ejemplo: suma de un array. Sustituye por tu solución.
    ll y, x;
    cin >> y >> x;
    ll k = max(y,x);
    if (k%2 == 0) {
        if (y == k) cout << k * k - x + 1 << '\n';
        else cout << (k-1) * (k-1) + y << '\n';
    } else {
        if (x == k) cout << k * k - y + 1 << '\n';
        else cout << (k - 1) * (k - 1) + x << '\n';
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    cin >> t;  // borra esta línea si hay un solo caso
    while (t--) solve();
}