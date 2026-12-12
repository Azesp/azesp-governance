# Agent identity pilot (#172)

Status: planned; no registered identity or native approval capability verified.

## Owner setup
In organization Settings > Developer settings > GitHub Apps, create two private organization-owned apps with the proposed names in agent-identities.json (names subject to availability). Disable webhooks if unused. Set only the listed repository permissions; no organization permissions. Install each on selected repository factory-sandbox only. Do not add either app to bypass lists. Record actual nonsecret app and installation IDs after verifying installation scope. Keep private keys in separate authorized execution environments or protected secret storage; never commit or paste keys into chat. Use short-lived installation tokens; revoke after testing. No production installation.

## Execution and acceptance
Before writes verify authenticated app identity and installation repository scope through GitHub API; verify distinct app IDs and bot principals. Author creates a harmless disposable PR; independent reviewer inspects exact head/base, actual contributors, CI and findings. An explicitly authorized pilot reviewer may test native approval only after genuine technical acceptance; existing Codex approval/merge restrictions remain unchanged. No self approval, no synthetic rubber stamp, no app merge, no bypass. Owner verifies whether GitHub counts the approval under unchanged protection. Test rejection of same principal, stale review and access outside sandbox; never attempt unauthorized writes outside sandbox. Verify updated head invalidates acceptance and record whether native dismissal is configured. Record review IDs, checks and observed protection result. Close disposable PR or merge only by existing authorized owner under normal protection; revoke test credentials and uninstall apps if pilot fails.

## Gates
Distinct credentials do not prove independent reasoning. Require independent execution context and contributor attribution. Connector support for switching app credentials is unverified. Do not grant a production role, change branch protection, or claim approval compatibility until owner accepts evidence. New repositories remain excluded from installations until explicit rollout approval. Existing factory app is not repurposed.
