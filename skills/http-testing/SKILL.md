---
name: http-testing
description: Apply Azesp http testing practices.
---
# HTTP testing
Trigger: HttpClient code, API assertions, synthetic handlers or integration tests. Read integration-testing and API-design skills. Framework supports valid HTTP methods; execution authorization is separate and scoped to approved environment. Do not hardcode GET-only restrictions in generic runner. Validate method, URI, configured origin and redirect policy before sending; use synthetic handlers for unauthorized or destructive scenarios, no live external calls without approval.
Example cancellation-aware handler in an approved .NET test project:
```csharp
using System;
using System.Net;
using System.Net.Http;
using System.Threading;
using System.Threading.Tasks;
public sealed class DelayHandler : HttpMessageHandler
{
    protected override async Task<HttpResponseMessage> SendAsync(
        HttpRequestMessage request, CancellationToken cancellationToken)
    {
        await Task.Delay(Timeout.InfiniteTimeSpan, cancellationToken);
        return new HttpResponseMessage(HttpStatusCode.OK);
    }
}
```
Inject handler into HttpClient, use synthetic localhost base, dispose owned client/request/response; do not dispose borrowed client. Use recording handlers for method, headers, payload, status and zero-send policy assertions. Test GET/POST/PUT/PATCH/DELETE/HEAD/OPTIONS when authorized, expected and mismatched 200/404/500, malformed JSON, supported path grammar, required/forbidden and exact values as contract requires, timeout and caller cancellation with bounded watchdog. Never log raw bodies, credentials or exception messages; use safe structured failures and sentinel-secret tests. Distinguish synthetic tests from real loopback integration. Record actual tests and coverage, limitations and cleanup.

## Provenance and validation
Adapted from TestOps PR #13 at 193de246b6f5acdbf02f4a98ade538495833aa5c; Governance #225. Candidate guidance pending independent review and executable Sandbox validation; examples not independently executed by author. Existing governance and approved pins take precedence.
