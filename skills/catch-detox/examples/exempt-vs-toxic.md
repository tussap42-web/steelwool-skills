# Catch Detox — Toxic vs Legitimate Best-Effort Pairs

## Toxic (Must Flag 4-5/5)

### 1. Unchecked Non-2xx HTTP + Swallowed Catch (TypeScript)
```ts
// TOXIC: HTTP 500 does not throw in fetch(); res.json() returns { error: "down" },
// and `data.items ?? []` silently returns 0 invoices without even hitting catch!
export async function getInvoiceSummary(userId: string) {
  try {
    const res = await fetch(`${process.env.BILLING_URL || "http://localhost:4000"}/invoices/${userId}`);
    const data = await res.json();
    return data.items ?? [];
  } catch {
    console.log("invoice error");
    return [];
  }
}
```
**Detox Fix:** Require `BILLING_URL` at startup, check `if (!res.ok) throw new BillingApiError(res.status, userId)`, and let the caller render an explicit error banner instead of "0 invoices".

### 2. Ignored Errors in Go / Rust / Java
- **Go:** `_ = db.Exec(...)` or `if err != nil { return nil }` on a write path → return wrapped `fmt.Errorf("save order %s: %w", id, err)`.
- **Rust:** `load_user_permissions(id).unwrap_or_default()` → propagate `Result` instead of silently granting empty/default permissions.
- **Java:** `catch (Exception e) {}` around payment/auth code → never exempt even if someone slaps `// intentionally ignored` above it.

---

## Legitimate Narrow Best-Effort (Do NOT Flag as Critical)

```ts
// ALLOWED (Score 0 / Low): narrow fire-and-forget browser telemetry with explicit reason
export function trackButtonClick(name: string) {
  // Best-effort analytics: UI flow must never break if telemetry is down
  try {
    navigator.sendBeacon("/telemetry", JSON.stringify({ name }));
  } catch {
    // intentionally ignored — non-critical client telemetry only
  }
}
```
Why allowed: non-critical side effect (UI telemetry), narrow 1-line `try`, zero impact on auth, billing, or persisted user state.
