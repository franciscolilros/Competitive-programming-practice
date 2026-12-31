
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

const ll MOD = 1e9 + 7;

ll potencia(ll base, ll exp) {
    ll resultado = 1;

    while (exp > 0) {
        if (exp % 2 == 1) {
            resultado = (resultado * base) % MOD;
        }

        base = (base * base) % MOD;
        exp /= 2;
    }

    return resultado;
}

void solve() {
    ll n;
    cin >> n;

    cout << potencia(2, n) << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();
}
