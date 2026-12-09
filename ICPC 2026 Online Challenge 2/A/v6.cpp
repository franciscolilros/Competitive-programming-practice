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

// Hungarian (min-cost) 1-indexed, devuelve asignacion fila->columna (0-indexed)
static vector<int> hungarian(const vector<vector<double>>& a, int n) {
    const double INF = 1e18;
    vector<double> u(n + 1), v(n + 1); vector<int> pp(n + 1), way(n + 1);
    for (int i = 1; i <= n; i++) {
        pp[0] = i; int j0 = 0; vector<double> minv(n + 1, INF); vector<char> used(n + 1, false);
        do { used[j0] = true; int i0 = pp[j0], j1 = 0; double delta = INF;
            for (int j = 1; j <= n; j++) if (!used[j]) { double cur = a[i0 - 1][j - 1] - u[i0] - v[j];
                if (cur < minv[j]) { minv[j] = cur; way[j] = j0; } if (minv[j] < delta) { delta = minv[j]; j1 = j; } }
            for (int j = 0; j <= n; j++) if (used[j]) { u[pp[j]] += delta; v[j] -= delta; } else minv[j] -= delta;
            j0 = j1; } while (pp[j0] != 0);
        do { int j1 = way[j0]; pp[j0] = pp[j1]; j0 = j1; } while (j0);
    }
    vector<int> res(n); for (int j = 1; j <= n; j++) res[pp[j] - 1] = j - 1; return res;
}
int main(int argc, char **argv) {
    double TL = 4.5, TEMP0 = 1e-3, TEMP1 = 5e-6; int maxm = 3; int swapPct = 10; int farPct = 5; int near = 30;
    if (argc > 1) TL = atof(argv[1]);
    if (argc > 2) TEMP0 = atof(argv[2]);
    if (argc > 3) TEMP1 = atof(argv[3]);
    if (argc > 4) maxm = atoi(argv[4]);
    if (argc > 5) swapPct = atoi(argv[5]);
    if (argc > 6) farPct = atoi(argv[6]);
    if (argc > 7) near = atoi(argv[7]);
    if (argc > 12) { rs ^= (unsigned long long)atoll(argv[12]) * 0x9E3779B97F4A7C15ULL; for (int w = 0; w < 10; w++) rnd(); }
    int Rc = 1; double reheat = 0.3; int fromBest = 1; if (argc > 13) Rc = atoi(argv[13]); if (argc > 14) reheat = atof(argv[14]); if (argc > 15) fromBest = atoi(argv[15]); if (Rc < 1) Rc = 1;
    size_t cap = 1 << 25, len = 0; buf = (char*)malloc(cap + 1); size_t r;
    while ((r = fread(buf + len, 1, cap - len, stdin)) > 0) { len += r; if (len == cap) { cap *= 2; buf = (char*)realloc(buf, cap + 1); } }
    buf[len] = 0;
    N = nextI(); L0 = nextI(); B = nextI();
    double Q = 0;
    for (int i = 0; i < N; i++) { Qv[i] = nextD(); O[i] = nextI(); pin[i] = nextI(); pout[i] = nextI(); Q += Qv[i]; }
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) S[i][j] = nextD();
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) R[i][j] = nextD();
    int K = 20, candPct = 40; if (argc > 9) candPct = atoi(argv[9]); if (argc > 10) K = atoi(argv[10]); if (K > N - 1) K = N - 1;
    vector<vector<int>> candIn(N), candOut(N);
    if (K > 0 && N > 1) for (int x = 0; x < N; x++) { vector<int> id; for (int y = 0; y < N; y++) if (y != x) id.push_back(y);
        auto byIn = [&](int a, int b) { return S[a][x] > S[b][x]; }; auto byOut = [&](int a, int b) { return S[x][a] > S[x][b]; };
        partial_sort(id.begin(), id.begin() + K, id.end(), byIn); candIn[x].assign(id.begin(), id.begin() + K);
        partial_sort(id.begin(), id.begin() + K, id.end(), byOut); candOut[x].assign(id.begin(), id.begin() + K); }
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

    int useAP = 0; if (argc > 11) useAP = atoi(argv[11]);
    if (useAP && N > 2) {
        double lam = 0.002 * (Q + 40.0 * (N - 1));
        vector<vector<double>> Wm(N, vector<double>(N)), cm(N, vector<double>(N));
        for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) { Wm[i][j] = S[i][j] - lam * R[i][j]; cm[i][j] = (i == j) ? 1e6 : -Wm[i][j]; }
        vector<int> sc = hungarian(cm, N);
        vector<vector<int>> cyc; { vector<char> seen(N, 0); for (int s0 = 0; s0 < N; s0++) if (!seen[s0]) { vector<int> cy; int x = s0; while (!seen[x]) { seen[x] = 1; cy.push_back(x); x = sc[x]; } cyc.push_back(cy); } }
        while (cyc.size() > 1) {
            double bv = -1e18; int bai = 0, bbi = 1, bx = 0, by = 0;
            for (size_t ai = 0; ai < cyc.size(); ai++) for (size_t bi = ai + 1; bi < cyc.size(); bi++) {
                auto &A = cyc[ai]; auto &Bc = cyc[bi];
                for (size_t x = 0; x < A.size(); x++) { int a1 = A[x], b1 = A[(x + 1) % A.size()];
                    for (size_t y = 0; y < Bc.size(); y++) { int c1 = Bc[y], d1 = Bc[(y + 1) % Bc.size()];
                        double v = Wm[a1][d1] + Wm[c1][b1] - Wm[a1][b1] - Wm[c1][d1]; if (v > bv) { bv = v; bai = ai; bbi = bi; bx = x; by = y; } } } }
            auto A = cyc[bai]; auto Bc = cyc[bbi]; vector<int> nw;
            for (int t = 0; t <= bx; t++) nw.push_back(A[t]); for (size_t t = by + 1; t < Bc.size(); t++) nw.push_back(Bc[t]); for (int t = 0; t <= by; t++) nw.push_back(Bc[t]); for (size_t t = bx + 1; t < A.size(); t++) nw.push_back(A[t]);
            vector<vector<int>> nc; for (size_t i = 0; i < cyc.size(); i++) if ((int)i != bai && (int)i != bbi) nc.push_back(cyc[i]); nc.push_back(nw); cyc = nc; }
        vector<int> cy = cyc[0]; int w = 0; for (int i = 1; i < N; i++) if (Wm[cy[i]][cy[(i + 1) % N]] < Wm[cy[w]][cy[(w + 1) % N]]) w = i;
        vector<int> key(N); for (int t = 0; t < N; t++) key[cy[(w + 1 + t) % N]] = t;
        // reparacion: planificacion por lista con prioridad = posicion en el camino AP, manteniendo factibilidad de plazos
        vector<int> deg(N), placed(N, 0), rep; for (int i = 0; i < N; i++) deg[i] = pred[i].size();
        vector<int> cum(N + 2), sl(N + 2), pm(N + 2), sm(N + 3);
        for (int k = 0; k < N; k++) {
            fill(cum.begin(), cum.end(), 0); for (int i = 0; i < N; i++) if (!placed[i]) cum[min(er[i], N)]++;
            for (int d = 1; d <= N; d++) cum[d] += cum[d - 1];
            for (int d = k; d < N; d++) sl[d] = (d - k + 1) - cum[d];
            pm[k] = INT_MAX; for (int d = k; d < N; d++) pm[d + 1] = min(pm[d], sl[d]);   // pm[d+1] = min sl[k..d]
            sm[N] = INT_MAX; for (int d = N - 1; d >= k; d--) sm[d] = min(sm[d + 1], sl[d]);
            int best = -1, edfb = -1;
            for (int i = 0; i < N; i++) { if (placed[i] || deg[i] > 0 || el[i] > k) continue;
                if (edfb < 0 || er[i] < er[edfb]) edfb = i;
                int e = max(er[i], k); bool ok = (e == k || pm[e] >= 1) && sm[e] >= 0;
                if (ok && (best < 0 || key[i] < key[best])) best = i; }
            if (best < 0) best = edfb;
            if (best < 0) for (int i = 0; i < N; i++) if (!placed[i] && deg[i] == 0) { best = i; break; }
            rep.push_back(best); placed[best] = 1; for (int v : succ[best]) deg[v]--;
        }
        bool valid = (int)rep.size() == N; if (valid) for (int k = 0; k < N; k++) if (k < Lw[rep[k]] || k > Rw[rep[k]]) valid = false;
        if (valid) { vector<int> edf(p, p + N); for (int k = 0; k < N; k++) p[k] = rep[k]; ll c2; double g2, e2; totals(c2, g2, e2); double f2 = fval(c2, g2, e2);
            fprintf(stderr, "AP: G=%.0f cost/B=%.3f f=%.4f vs EDF f=%.4f\n", g2, (double)c2 / B, f2, curF);
            if (f2 > curF) { curCost = c2; curG = g2; curE = e2; curF = f2; } else for (int k = 0; k < N; k++) p[k] = edf[k];
            for (int k = 0; k < N; k++) { pos_[p[k]] = k; prefO[k + 1] = prefO[k] + O[p[k]]; } }
        else fprintf(stderr, "AP: reparacion invalida, se usa EDF\n");
    }
    vector<int> bestP(p, p + N); double bestT = -1e18; bool haveBest = false;
    if (curCost <= B) { bestT = truth(curCost, curG, curE); haveBest = true; }
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    double temp = TEMP0; int tmp[505]; ll iters = 0; int lahc = 0; if (argc > 8) lahc = atoi(argv[8]); vector<double> hist(max(lahc,1), curF); ll kk = 0, nev = 0, nacc = 0;

    static ll prefP[506]; static int Lp[505], Rp[505];
    for (int k = 0; k < N; k++) { prefP[k + 1] = prefP[k] + pin[p[k]]; Lp[k] = Lw[p[k]]; Rp[k] = Rw[p[k]]; }
    int curCycle = 0;
    for (ll it = 0;; it++) {
        if ((it & 255) == 0) { double e = elapsed(); if (e > TL) break; double Lc = TL / Rc; int c = min((int)(e / Lc), Rc - 1); double ph = (e - c * Lc) / Lc;
            double T0c = (c == 0) ? TEMP0 : TEMP0 * reheat; temp = T0c * pow(TEMP1 / T0c, ph);
            if (c != curCycle) { curCycle = c; if (fromBest && haveBest) { for (int k = 0; k < N; k++) { p[k] = bestP[k]; pos_[p[k]] = k; prefO[k + 1] = prefO[k] + O[p[k]]; prefP[k + 1] = prefP[k] + pin[p[k]]; Lp[k] = Lw[p[k]]; Rp[k] = Rw[p[k]]; }
                totals(curCost, curG, curE); curF = fval(curCost, curG, curE); } } }
        if (N < 2) break;
        iters++;
        int lo, hi, len2 = 0, lu = 0, lv = 0; bool ok = true, fast = false;
        ll nCost; double nG, nE;
        if ((int)(rnd() % 100) < swapPct) {
            int i = rnd() % N, j; if ((int)(rnd() % 100) >= farPct) { int d = 1 + rnd() % near; j = (rnd() & 1) ? i + d : i - d; if (j < 0 || j >= N) continue; } else { j = rnd() % N; if (j == i) continue; }
            if (i > j) swap(i, j);
            int x = p[i], y = p[j];
            if (j < Lw[x] || j > Rw[x] || i < Lw[y] || i > Rw[y] || adj[x][y]) continue;
            for (int t = i + 1; t < j; t++) { int z = p[t]; if (adj[x][z] || adj[z][y]) { ok = false; break; } }
            if (!ok) continue;
            lo = i; hi = j; for (int t = i; t <= j; t++) tmp[len2++] = p[t]; tmp[0] = y; tmp[len2 - 1] = x;
            ll oldC = 0, newC = 0; double oldG = 0, newG = 0, oldE = 0, newE = 0; ll T = L0 + prefO[lo];
            for (int k = 0; k < len2; k++) { int q = p[lo + k]; oldC += pin[q] * T + pout[q] * O[q]; T += O[q]; }
            T = L0 + prefO[lo];
            for (int k = 0; k < len2; k++) { int q = tmp[k]; newC += pin[q] * T + pout[q] * O[q]; T += O[q]; }
            for (int k = lo - 1; k <= hi; k++) if (k >= 0 && k + 1 < N) { int u = p[k], v = p[k + 1]; oldG += S[u][v]; oldE += R[u][v]; }
            for (int k = lo - 1; k <= hi; k++) if (k >= 0 && k + 1 < N) { int u = (k < lo) ? p[k] : tmp[k - lo]; int v = (k + 1 > hi) ? p[k + 1] : tmp[k + 1 - lo]; newG += S[u][v]; newE += R[u][v]; }
            nCost = curCost - oldC + newC; nG = curG - oldG + newG; nE = curE - oldE + newE;
        } else {
            int m = (maxm > 1 && rnd() % 3 == 0) ? 1 + rnd() % maxm : 1; if (m > N - 1) m = 1;
            int i, j;
            if (m == 1 && K > 0 && (int)(rnd() % 100) < candPct) { i = rnd() % N; int x0 = p[i];
                if (rnd() & 1) { int y0 = candIn[x0][rnd() % K]; j = (pos_[y0] < i) ? pos_[y0] + 1 : pos_[y0]; }
                else { int z0 = candOut[x0][rnd() % K]; j = (pos_[z0] > i) ? pos_[z0] - 1 : pos_[z0]; }
                if (j == i) continue; }
            else if (m == 1) { i = rnd() % N; int x0 = p[i]; int lowB = Lw[x0], highB = Rw[x0];
                for (int px : pred[x0]) lowB = max(lowB, pos_[px] + 1);
                for (int sx : succ[x0]) highB = min(highB, pos_[sx] - 1);
                if (highB - lowB < 1) continue;
                if ((int)(rnd() % 100) >= farPct) { int d = 1 + rnd() % near; j = (rnd() & 1) ? i + d : i - d; if (j < lowB || j > highB) continue; }
                else { j = lowB + rnd() % (highB - lowB + 1); if (j == i) continue; } }
            else { i = rnd() % (N - m + 1);
                if ((int)(rnd() % 100) >= farPct) { int d = 1 + rnd() % near; j = (rnd() & 1) ? i + d : i - d; if (j < 0 || j > N - m) continue; }
                else { j = rnd() % (N - m + 1); if (j == i) continue; } }
            if (i < j) { lo = i; lu = m; lv = j - i; } else { lo = j; lu = i - j; lv = m; }
            hi = lo + lu + lv - 1;
            if (i < j) {   // bloque U=[i,i+m) pasa a la derecha sobre V
                for (int t = lo + lu; t <= hi; t++) if (Lp[t] > t - lu) { ok = false; break; }
                if (!ok) continue;
                for (int k = 0; k < m; k++) { int x = p[i + k]; int np = j + k; if (np < Lw[x] || np > Rw[x]) { ok = false; break; }
                    for (int sx : succ[x]) { int ps = pos_[sx]; if (ps >= lo + lu && ps <= hi) { ok = false; break; } } if (!ok) break; }
            } else {       // bloque V=[i,i+m) pasa a la izquierda sobre U
                for (int t = lo; t < lo + lu; t++) if (Rp[t] < t + lv) { ok = false; break; }
                if (!ok) continue;
                for (int k = 0; k < m; k++) { int x = p[i + k]; int np = j + k; if (np < Lw[x] || np > Rw[x]) { ok = false; break; }
                    for (int px : pred[x]) { int ps = pos_[px]; if (ps >= lo && ps < lo + lu) { ok = false; break; } } if (!ok) break; }
            }
            if (!ok) continue;
            ll sOU = prefO[lo + lu] - prefO[lo], sOV = prefO[hi + 1] - prefO[lo + lu];
            ll sPU = prefP[lo + lu] - prefP[lo], sPV = prefP[hi + 1] - prefP[lo + lu];
            int U0 = p[lo], Ul = p[lo + lu - 1], V0 = p[lo + lu], Vl = p[hi];
            double oldG = S[Ul][V0], newG = S[Vl][U0], oldE = R[Ul][V0], newE = R[Vl][U0];
            if (lo > 0) { int aa = p[lo - 1]; oldG += S[aa][U0]; newG += S[aa][V0]; oldE += R[aa][U0]; newE += R[aa][V0]; }
            if (hi < N - 1) { int bb = p[hi + 1]; oldG += S[Vl][bb]; newG += S[Ul][bb]; oldE += R[Vl][bb]; newE += R[Ul][bb]; }
            nCost = curCost + sPU * sOV - sPV * sOU; nG = curG - oldG + newG; nE = curE - oldE + newE; fast = true;
        }
        double nF = fval(nCost, nG, nE); double df = nF - curF;
        if (df < -18.0 * temp) continue;
        if (df >= 0 || rnd01() < exp(df / temp)) {
            if (fast) { len2 = 0; for (int t = lo + lu; t <= hi; t++) tmp[len2++] = p[t]; for (int t = lo; t < lo + lu; t++) tmp[len2++] = p[t]; }
            for (int k = 0; k < len2; k++) { p[lo + k] = tmp[k]; pos_[tmp[k]] = lo + k; }
            for (int k = lo; k <= hi; k++) { prefO[k + 1] = prefO[k] + O[p[k]]; prefP[k + 1] = prefP[k] + pin[p[k]]; Lp[k] = Lw[p[k]]; Rp[k] = Rw[p[k]]; }
            curCost = nCost; curG = nG; curE = nE; curF = nF;
            if (curCost <= B) { double tv = truth(curCost, curG, curE); if (!haveBest || tv > bestT) { bestT = tv; haveBest = true; bestP.assign(p, p + N); } }
        }
    }
    fprintf(stderr, "iters=%lld\n", iters);
    for (int k = 0; k < N; k++) printf("%d%c", bestP[k] + 1, k + 1 < N ? ' ' : '\n');
}
