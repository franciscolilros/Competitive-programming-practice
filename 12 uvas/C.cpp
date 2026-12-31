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

        vector<ll> l(n);
        for (ll &x : l) cin >> x;

        if (n == 3) {
            out.push_back(l[0] + l[2]);
            continue;
        }

        ll m = *max_element(all(l));
        int i = max_element(all(l)) - l.begin();

        ll s1 = 0;
        if (i > 0 && i < n - 1) {
            s1 = l[i - 1] + l[i + 1];
        }

        vector<ll> temp;
        for (int j = 0; j < n; j++) {
            if (j != i - 1 && j != i && j != i + 1) {
                temp.push_back(l[j]);
            }
        }

        ll res = m + *max_element(all(temp));
        res = max(s1, res);

        out.push_back(res);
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