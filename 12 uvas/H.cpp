#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

void solve() {
    vector<ll> out;

    while (true) {
        ll n;
        cin >> n;

        if (n == 0) break;

        ll N = n - 1;
        ll total = 0;
        ll p = 1;

        while (p <= N) {
            ll alto = N / (10 * p);
            ll actual = (N / p) % 10;
            ll bajo = N % p;

            for (int d = 2; d < 10; d++) {
                total += alto * p;

                if (actual > d) {
                    total += p;
                }
                else if (actual == d) {
                    total += bajo + 1;
                }
            }

            p *= 10;
        }

        out.push_back(total);
    }

    for (ll x : out) {
        cout << x << '\n';
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();
}