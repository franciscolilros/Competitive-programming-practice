#include <bits/stdc++.h>
using namespace std;

using ll = long long;
#define all(x) begin(x), end(x)

void solve() {
    vector<string> out;

    while (true) {
        int n, m;
        cin >> n >> m;

        if (n == 0 && m == 0) break;

        vector<string> g(m);
        for (int i = 0; i < m; i++) {
            cin >> g[i];
        }

        if (n == 1) {
            out.push_back("SEGURO");
            continue;
        }

        vector<vector<bool>> vis(m, vector<bool>(n, false));

        vis[0][0] = true;

        stack<tuple<int, int, int, int>> st;
        st.push(make_tuple(0, 0, -1, -1));

        bool ciclo = false;

        int dr[] = {1, -1, 0, 0};
        int dc[] = {0, 0, 1, -1};

        while (!st.empty() && !ciclo) {
            tuple<int, int, int, int> t = st.top();
            st.pop();

            int r = get<0>(t);
            int c = get<1>(t);
            int pr = get<2>(t);
            int pc = get<3>(t);

            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k];
                int nc = c + dc[k];

                if (nr >= 0 && nr < m &&
                    nc >= 0 && nc < n - 1 &&
                    g[nr][nc] == 'X') {

                    if (nr == pr && nc == pc) {
                        continue;
                    }

                    if (vis[nr][nc]) {
                        ciclo = true;
                        break;
                    }

                    vis[nr][nc] = true;
                    st.push(make_tuple(nr, nc, r, c));
                }
            }
        }

        out.push_back(ciclo ? "NO SEGURO" : "SEGURO");
    }

    for (const string& x : out) {
        cout << x << '\n';
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    solve();
}