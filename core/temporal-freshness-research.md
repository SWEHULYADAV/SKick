# Temporal Freshness & 30-Day Recency Research

Investigation protocol synthesized from **mvanhorn/last30days-skill**. Designed to defeat LLM training data cutoffs, obsolete API assumptions, and stale community recommendations by enforcing strict 30-day temporal verification.

---

## 1. The Recency Trap & Problem Statement

Large language models suffer from knowledge stagnation:
- Models default to obsolete patterns from 1–3 years ago (e.g., deprecated React lifecycle methods, legacy Next.js `getServerSideProps`, outdated Tailwind syntax, or discontinued SDK endpoints).
- Software ecosystems, cloud providers, and AI tooling release breaking updates and major version increments weekly.
- **The Core Rule:** *Never assume library conventions or CLI flags are valid today without active recency verification.*

---

## 2. Multi-Channel 30-Day Freshness Verification

When adopting libraries, researching bugs, or designing modern system components, gather intelligence bounded strictly to the **past 30 days**:

```text
QUERY / TECH DECISION
         │
         ├──► 1. Git Release & Changelog Delta (Past 30 Days)
         │         └── Inspect latest tags, release notes, breaking change callouts
         │
         ├──► 2. Package Registry Activity (npm, PyPI, Crates.io)
         │         └── Check published date, current semver, deprecation notices
         │
         ├──► 3. Real-World Community Pulses (GitHub Issues, Reddit, HN, X)
         │         └── Identify regressions, silent breaking changes, working workarounds
         │
OUTPUT: Grounded, Time-Stamped Evidence Ledger with Zero Stale Assumptions
```

---

## 3. Freshness Discovery Workflow

### Step 1: Package & Version Inspection
Before writing code that imports an external dependency:
- Check the latest published semver and release date.
- Confirm if the targeted API was altered or deprecated in recent patch/minor updates.

### Step 2: Changelog & Breaking Change Scan
Scan the repository's `CHANGELOG.md` or GitHub Releases for:
- Keywords: `BREAKING`, `DEPRECATED`, `MIGRATION`, `SECURITY`, `REMOVED`.
- Filter exclusively for commits and releases from the last 30 days.

### Step 3: Issue Tracker Regression Audit
Check open/recent closed GitHub issues:
- Search: `is:issue created:>NOW-30d label:bug`
- Uncover edge cases that official docs have not yet documented.

---

## 4. Recency Assertion Checklist

Before finalizing any technical plan or code implementation, verify:

| Checkpoint | Verification Question | Required Evidence |
| :--- | :--- | :--- |
| **Active Maintenance** | Has the package had a commit or release within the last 30–90 days? | Git commit history or registry timestamp. |
| **Deprecation Scan** | Was any function or method used marked `@deprecated` recently? | Official migration notes or release tag. |
| **Config/Flag Validity** | Are CLI flags and configuration schemas compatible with the current version? | First-party docs for the exact major version. |
| **Ecosystem Consensus** | Does the community report unresolved blockers in the latest release? | Active GitHub issues or discussion threads. |
