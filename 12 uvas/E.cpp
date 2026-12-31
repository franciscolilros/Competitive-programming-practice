#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

void solve() {
    vector<ll> out;

    while (true) {
        int n;
        cin >> n;

        if (n == 0) break;

        vector<ll> notas(n);
        for (ll &x : notas) cin >> x;

        map<ll, int> c;
        int m = 0;

        for (int i = 0; i < n; i++) {
            c[notas[i] - i]++;

            if (c[notas[i] - i] > m) {
                m = c[notas[i] - i];
            }
        }

        out.push_back(n - m);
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