#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

void solve() {
    vector<ll> out;

    while (true) {
        int n, p;
        cin >> n >> p;

        if (n == 0 && p == 0) break;

        string cad;
        cin >> cad;

        int s = 0;
        int l = 0;

        for (char c : cad) {
            if (c == '.') {
                s++;
            } else {
                l++;
            }
        }

        if (p == 1) {
            out.push_back(s);
        }
        else if (s == 0) {
            out.push_back(0);
        }
        else {
            int res = 0;
            vector<int> ad(n, 0);
            int temp = 0;

            for (int i = 0; i < n; i++) {
                if (i - p >= 0 && ad[i - p] == 1) {
                    temp--;
                }

                if ((cad[i] == '.' && temp % 2 == 0) ||
                    (cad[i] == 'I' && temp % 2 == 1)) {

                    res++;
                    ad[i] = 1;
                    temp++;
                }
            }

            out.push_back(res);
        }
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