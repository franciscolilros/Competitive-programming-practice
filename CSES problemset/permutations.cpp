#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

void solve() {
    // Ejemplo: suma de un array. Sustituye por tu solución.
    ll n;
    cin >> n;
    if (n == 3 || n == 2) {
        cout << "NO SOLUTION\n";
        return;
    }
    for (int i = 2; i <= n; i+=2) cout << i << ' ';
    for (int i = 1; i <= n; i+=2) cout << i << ' ';
    cout << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    // cin >> t;  // borra esta línea si hay un solo caso
    while (t--) solve();
}