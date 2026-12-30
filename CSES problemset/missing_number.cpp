#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

void solve() {
    ll n;
    cin >> n;
    ll expected_sum = n * (n+1) / 2;
    ll actual_sum = 0;
    for (int i = 0; i < n - 1; ++i) {
        ll x;
        cin >> x;
        actual_sum += x;
    }
    cout << expected_sum - actual_sum << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 1;
    // cin >> t;  // borra esta línea si hay un solo caso
    while (t--) solve();
}