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

        vector<ll> dp(51, 0);
        ll mejor = 0;
        ll ans = 0;

        for (int i = 0; i < n; i++) {
            int idx = i % 51;

            if (dp[idx] > mejor) {
                mejor = dp[idx];
            }

            dp[idx] = 0;

            ll x;
            cin >> x;

            if (x != 0) {
                ll cand = mejor + x;

                if (cand > ans) {
                    ans = cand;
                }

                if (i + x < n) {
                    int nxt = (i + x) % 51;

                    if (cand > dp[nxt]) {
                        dp[nxt] = cand;
                    }
                }
            }
        }

        out.push_back(ans);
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