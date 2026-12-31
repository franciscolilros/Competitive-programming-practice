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

        vector<ll> nums(n);
        for (ll &x : nums) cin >> x;

        sort(all(nums));

        ll s = 0;
        int p = 0;
        ll tam = nums[0];

        while (p < n) {
            if (tam + s < nums[p]) {
                tam += nums[p] - s - tam;
            }

            s += nums[p];
            p++;
        }

        out.push_back(tam);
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