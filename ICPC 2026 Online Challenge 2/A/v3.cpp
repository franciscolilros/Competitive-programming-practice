#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
static char *buf; static size_t bp = 0;
static double nextD() {
    while (buf[bp] <= ' ') bp++;
    double v = 0;
    while (buf[bp] > ' ' && buf[bp] != '.') v = v * 10 + (buf[bp++] - '0');
    if (buf[bp] == '.') { bp++; double f = 0.1; while (buf[bp] > ' ') { v += (buf[bp++] - '0') * f; f *= 0.1; } }
    return v;
}
static ll nextI() { while (buf[bp] <= ' ') bp++; ll v = 0; while (buf[bp] > ' ') v = v * 10 + (buf[bp++] - '0'); return v; }
int N; ll L0, B;
double Qv[505]; ll O[505], pin[505], pout[505];
static float S[505][505], R[505][505];
static bool adj[505][505];
int Lw[505], Rw[505], p[505], pos_[505]; ll prefO[506];
static unsigned long long rs = 88172645463325252ULL;
inline unsigned long long rnd() { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
inline double rnd01() { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }
int main(int argc, char **argv) {
    double TL = 4.5, TEMP0 = 1e-3, TEMP1 = 5e-6; int maxm = 3; int swapPct = 10; int farPct = 5; int near = 30;
    if (argc > 1) TL = atof(argv[1]);
    if (argc > 2) TEMP0 = atof(argv[2]);
    if (argc > 3) TEMP1 = atof(argv[3]);
    if (argc > 4) maxm = atoi(argv[4]);
    if (argc > 5) swapPct = atoi(argv[5]);
    if (argc > 6) farPct = atoi(argv[6]);
    if (argc > 7) near = atoi(argv[7]);
    size_t cap = 1 << 25, len = 0; buf = (char*)malloc(cap + 1); size_t r;
    while ((r = fread(buf + len, 1, cap - len, stdin)) > 0) { len += r; if (len == cap) { cap *= 2; buf = (char*)realloc(buf, cap + 1); } }
    buf[len] = 0;
    N = nextI(); L0 = nextI(); B = nextI();
    double Q = 0;
    for (int i = 0; i < N; i++) { Qv[i] = nextD(); O[i] = nextI(); pin[i] = nextI(); pout[i] = nextI(); Q += Qv[i]; }
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) S[i][j] = nextD();
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) R[i][j] = nextD();
    int M = nextI();
    vector<vector<int>> succ(N), pred(N);
    for (int e = 0; e < M; e++) { int u = nextI() - 1, v = nextI() - 1; adj[u][v] = true; succ[u].push_back(v); pred[v].push_back(u); }
    for (int i = 0; i < N; i++) { Lw[i] = nextI() - 1; Rw[i] = nextI() - 1; }
    vector<int> indeg(N), topo, el(Lw, Lw + N), er(Rw, Rw + N);
    for (int i = 0; i < N; i++) indeg[i] = pred[i].size();
    { queue<int> q; for (int i = 0; i < N; i++) if (!indeg[i]) q.push(i);
      while (!q.empty()) { int u = q.front(); q.pop(); topo.push_back(u); for (int v : succ[u]) if (--indeg[v] == 0) q.push(v); }
      for (int u : topo) for (int v : succ[u]) el[v] = max(el[v], el[u] + 1);
      for (int k = N - 1; k >= 0; k--) { int u = topo[k]; for (int v : succ[u]) er[u] = min(er[u], er[v] - 1); } }
    { vector<int> deg(N), placed(N, 0); for (int i = 0; i < N; i++) deg[i] = pred[i].size();
      for (int k = 0; k < N; k++) { int best = -1;
        for (int i = 0; i < N; i++) { if (placed[i] || deg[i] > 0 || el[i] > k) continue;
          if (best < 0 || er[i] < er[best] || (er[i] == er[best] && O[i] * pin[best] < O[best] * pin[i])) best = i; }
        if (best < 0) for (int i = 0; i < N; i++) if (!placed[i] && deg[i] == 0) { best = i; break; }
        p[k] = best; placed[best] = 1; for (int v : succ[best]) deg[v]--; } }
    for (int k = 0; k < N; k++) { pos_[p[k]] = k; prefO[k + 1] = prefO[k] + O[p[k]]; }
    auto totals = [&](ll &cost, double &G, double &E) { cost = 0; G = 0; E = 0; ll T = L0;
        for (int k = 0; k < N; k++) { int a = p[k]; cost += pin[a] * T + pout[a] * O[a]; T += O[a];
            if (k + 1 < N) { G += S[a][p[k + 1]]; E += R[a][p[k + 1]]; } } };
    auto fval = [&](ll cost, double G, double E) { double c = (double)cost / B;
        return log(Q + G + 1e-9) - c - 0.002 * E - 200.0 * max(0.0, c - 1.0); };
    auto truth = [&](ll cost, double G, double E) { return log(Q + G + 1e-9) - (double)cost / B - 0.002 * E; };
    ll curCost; double curG, curE; totals(curCost, curG, curE);
    double curF = fval(curCost, curG, curE);
    vector<int> bestP(p, p + N); double bestT = -1e18; bool haveBest = false;
    if (curCost <= B) { bestT = truth(curCost, curG, curE); haveBest = true; }
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    double temp = TEMP0; int tmp[505]; ll iters = 0;
    for (ll it = 0;; it++) {
        if ((it & 255) == 0) { double e = elapsed(); if (e > TL) break; temp = TEMP0 * pow(TEMP1 / TEMP0, e / TL); }
        if (N < 2) break;
        iters++;
        int lo, hi, len2 = 0; bool ok = true;
        if ((int)(rnd() % 100) < swapPct) {
            int i = rnd() % N, j; if ((int)(rnd()%100) >= farPct) { int d = 1 + rnd() % near; j = (rnd() & 1) ? i + d : i - d; if (j < 0 || j >= N) continue; } else { j = rnd() % N; if (j == i) continue; }
            if (i > j) swap(i, j);
            int x = p[i], y = p[j];
            if (j < Lw[x] || j > Rw[x] || i < Lw[y] || i > Rw[y] || adj[x][y]) continue;
            for (int t = i + 1; t < j; t++) { int z = p[t]; if (adj[x][z] || adj[z][y]) { ok = false; break; } }
            if (!ok) continue;
            lo = i; hi = j; for (int t = i; t <= j; t++) tmp[len2++] = p[t]; tmp[0] = y; tmp[len2 - 1] = x;
        } else {
            int m = (maxm > 1 && rnd() % 3 == 0) ? 1 + rnd() % maxm : 1;
            if (m > N - 1) m = 1;
            int i = rnd() % (N - m + 1), j;
            if ((int)(rnd()%100) >= farPct) { int d = 1 + rnd() % near; j = (rnd() & 1) ? i + d : i - d; if (j < 0 || j > N - m) continue; }
            else { j = rnd() % (N - m + 1); if (j == i) continue; }
            if (i < j) {
                lo = i; hi = j + m - 1;
                for (int t = i + m; t <= j + m - 1 && ok; t++) { int y = p[t]; if (t - m < Lw[y]) { ok = false; break; }
                    for (int k = 0; k < m; k++) if (adj[p[i + k]][y]) { ok = false; break; } tmp[len2++] = y; }
                if (!ok) continue;
                for (int k = 0; k < m; k++) { int x = p[i + k]; int np = j + k; if (np < Lw[x] || np > Rw[x]) { ok = false; break; } tmp[len2++] = x; }
                if (!ok) continue;
            } else {
                lo = j; hi = i + m - 1;
                for (int k = 0; k < m; k++) { int x = p[i + k]; int np = j + k; if (np < Lw[x] || np > Rw[x]) { ok = false; break; } tmp[len2++] = x; }
                if (!ok) continue;
                for (int t = j; t < i && ok; t++) { int y = p[t]; if (t + m > Rw[y]) { ok = false; break; }
                    for (int k = 0; k < m; k++) if (adj[y][p[i + k]]) { ok = false; break; } tmp[len2++] = y; }
                if (!ok) continue;
            }
        }
        ll oldC = 0, newC = 0; double oldG = 0, newG = 0, oldE = 0, newE = 0;
        ll T = L0 + prefO[lo];
        for (int k = 0; k < len2; k++) { int a = p[lo + k]; oldC += pin[a] * T + pout[a] * O[a]; T += O[a]; }
        T = L0 + prefO[lo];
        for (int k = 0; k < len2; k++) { int a = tmp[k]; newC += pin[a] * T + pout[a] * O[a]; T += O[a]; }
        for (int k = lo - 1; k <= hi; k++) if (k >= 0 && k + 1 < N) { int a = p[k], b = p[k + 1]; oldG += S[a][b]; oldE += R[a][b]; }
        for (int k = lo - 1; k <= hi; k++) if (k >= 0 && k + 1 < N) {
            int a = (k < lo) ? p[k] : tmp[k - lo]; int b = (k + 1 > hi) ? p[k + 1] : tmp[k + 1 - lo]; newG += S[a][b]; newE += R[a][b]; }
        ll nCost = curCost - oldC + newC; double nG = curG - oldG + newG, nE = curE - oldE + newE;
        double nF = fval(nCost, nG, nE); double df = nF - curF;
        if (df >= 0 || rnd01() < exp(df / temp)) {
            for (int k = 0; k < len2; k++) { p[lo + k] = tmp[k]; pos_[tmp[k]] = lo + k; }
            for (int k = lo; k <= hi; k++) prefO[k + 1] = prefO[k] + O[p[k]];
            curCost = nCost; curG = nG; curE = nE; curF = nF;
            if (curCost <= B) { double tv = truth(curCost, curG, curE); if (!haveBest || tv > bestT) { bestT = tv; haveBest = true; bestP.assign(p, p + N); } }
        }
    }
    fprintf(stderr, "iters=%lld\n", iters);
    for (int k = 0; k < N; k++) printf("%d%c", bestP[k] + 1, k + 1 < N ? ' ' : '\n');
}