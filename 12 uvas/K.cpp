#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

const uint32_t BIT[32] = {
    1u << 0, 1u << 1, 1u << 2, 1u << 3,
    1u << 4, 1u << 5, 1u << 6, 1u << 7,
    1u << 8, 1u << 9, 1u << 10, 1u << 11,
    1u << 12, 1u << 13, 1u << 14, 1u << 15,
    1u << 16, 1u << 17, 1u << 18, 1u << 19,
    1u << 20, 1u << 21, 1u << 22, 1u << 23,
    1u << 24, 1u << 25, 1u << 26, 1u << 27,
    1u << 28, 1u << 29, 1u << 30, 1u << 31
};

bool check(ll mid, const vector<int>& events, int k, int d) {
    int cnt[1001] = {};
    uint32_t m1[32] = {};
    uint32_t m0 = 0;

    ll cur = mid;
    int usados = 0;

    for (int ev : events) {
        if (ev > 0) {
            int c = cnt[ev];
            cnt[ev] = c + 1;

            if (!c) {
                int b = ev >> 5;
                m1[b] |= BIT[ev & 31];
                m0 |= BIT[b];
            }

            cur -= d;
        }
        else {
            cur += (ll)ev * d;
        }

        while (cur <= 0) {
            if (!m0 || usados == k) {
                return false;
            }

            int b = 31 - __builtin_clz(m0);

            uint32_t mb = m1[b];
            int r = 31 - __builtin_clz(mb);

            int v = (b << 5) | r;

            int take = cnt[v];
            int rem = k - usados;

            if (take > rem) {
                take = rem;
            }

            ll need = (-cur) / v + 1;

            if (take > need) {
                take = (int)need;
            }

            int nc = cnt[v] - take;
            cnt[v] = nc;

            if (!nc) {
                mb ^= BIT[r];
                m1[b] = mb;

                if (!mb) {
                    m0 ^= BIT[b];
                }
            }

            cur += (ll)take * v;
            usados += take;
        }
    }

    return true;
}

void solve() {
    vector<ll> out;

    while (true) {
        int n;
        if (!(cin >> n)) break;

        int k, d;
        cin >> k >> d;

        if (d == 0 || k == 0) {
            for (int i = 0; i < n; i++) {
                int x;
                cin >> x;
            }

            out.push_back(d == 0 ? 1 : 1LL + (ll)n * d);
            continue;
        }

        vector<int> events;
        int all_cnt[1001] = {};

        int gap = 0;
        ll pref = 0;
        ll min_pref = 0;
        int num_pos = 0;

        for (int i = 0; i < n; i++) {
            int x;
            cin >> x;

            if (x > 0) {
                if (gap) {
                    events.push_back(-gap);
                    gap = 0;
                }

                events.push_back(x);
                all_cnt[x]++;
                num_pos++;
                pref += x - d;
            }
            else {
                gap++;
                pref -= d;
            }

            if (pref < min_pref) {
                min_pref = pref;
            }
        }

        if (gap) {
            events.push_back(-gap);
        }

        if (num_pos <= k) {
            out.push_back(1 - min_pref);
            continue;
        }

        int rem = k;
        ll sum_top_k = 0;
        int vstar = 0;
        int take_vstar = 0;

        for (int val = 1000; val >= 1; val--) {
            int c = all_cnt[val];

            if (c) {
                if (c >= rem) {
                    sum_top_k += (ll)rem * val;
                    vstar = val;
                    take_vstar = rem;
                    break;
                }

                sum_top_k += (ll)c * val;
                rem -= c;
            }
        }

        ll lo = 1LL + (ll)n * d - sum_top_k;
        ll min_bound = 1 - min_pref;

        if (min_bound > lo) {
            lo = min_bound;
        }

        ll p = 0;
        ll min_p = 0;
        int tv = take_vstar;

        for (int ev : events) {
            if (ev > 0) {
                if (ev > vstar) {
                    p += ev;
                }
                else if (ev == vstar && tv) {
                    p += ev;
                    tv--;
                }

                p -= d;
            }
            else {
                p += (ll)ev * d;
            }

            if (p < min_p) {
                min_p = p;
            }
        }

        ll hi = 1 - min_p;

        while (lo < hi) {
            ll mid = (lo + hi) >> 1;

            if (check(mid, events, k, d)) {
                hi = mid;
            }
            else {
                lo = mid + 1;
            }
        }

        out.push_back(lo);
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