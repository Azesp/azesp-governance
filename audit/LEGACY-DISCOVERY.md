# Legacy discovery — initial evidence
Read-only inspection; no legacy writes. Tree SHAs below identify inspected snapshots, not commit SHAs. Project counts exclude solution files.
| Repository | Tree SHA | Projects |
|---|---|---:|
| azasp.core | 2cfb8677504b9ecd2379228ca83e21db892b4a68 | 43 |
| az-data-access | 8babe9a5b1df2926fe217e56e098b10d59412765 | 4 |
| azasp.deployment | f43b221eae5ab3e09a92325a27ee642b680d4395 | 0 |
| AZ.ApiTester | fddc9139680a064ddf0550cc15504ddf350ca02b | 0 |
| az-hosting | 99f080e71a6868e9ce992ad5e825e64de9326ef8 | 1 |
| GoodLooks | 4b4a94bf296140570738a54411afbe03380f804f | 14 |

## Data access
Inspected azasp/az-data-access master source files (blob SHA):
- source/AZ.DataAccess/IDataSource.cs: 57863350088576dc98ae8288805133581ca13925 — sync/async execution, stored procedure defaults, readers, DataTable/DataSet, factory.
- source/AZ.DataAccess/IQuery.cs: f1e98998b7baf7b2e53d1148543b7b18ae829db9 — typed queries, nonquery, reader operations.
- source/AZ.DataAccess/IDataSourceInitializer.cs: 51547edcb7ee2e6802c49dfaac8ada79417e16ca — synchronous initialization.
- source/AZ.DataAccess/AZ.DataAccess.csproj: a40277154e0f4d0b7c6b654ad9bfdccac0a3b2e5 — netstandard2.1, logging abstractions 9.0.4.
- source/AZ.DataAccess.SqlServer/AZ.DataAccess.SqlServer.csproj: 89bf93806a4ef4a6b3e531cc6de8c1c602330628 — netstandard2.1, SqlClient 5.2.2.
- source/AZ.DataAccess.Oracle/AZ.DataAccess.Oracle.csproj: 000d9818eb17e30240269f455cd4c6a4948f0572 — netstandard2.1, Oracle.ManagedDataAccess 23.8.0.
- source/AZ.DbDeploy/AZ.DbDeploy.csproj: f45b211a723d83e2aa05e464cd0f704ad498db54 — net8.0 CLI azdbdeploy, Serilog, references core and SQL Server projects.
No separate PostgreSQL project in inspected tree. No runtime behavior or security conclusion from contracts alone. Next inspect implementations, deployment semantics, callers, tests and other repositories. Avoid credential-bearing files. Resolve actual commit refs in subsequent audit. Architecture recommendations provisional; no production provisioning authorized.

## DbDeploy and API Tester follow-up
- DbDeploy source project located inside `azasp/az-data-access`, not a standalone repository. Verified commit `8babe9a5b1df2926fe217e56e098b10d59412765`, path `source/AZ.DbDeploy/AZ.DbDeploy.csproj`, blob `f45b211a723d83e2aa05e464cd0f704ad498db54`. .NET 8 executable, .NET tool package AZDbDeploy, command azdbdeploy, SQL Server and core project references. Legacy dependency pins are evidence only, not approved for reuse. Runtime semantics remain unverified.
- API Tester: `azasp/AZ.ApiTester` initial commit `fddc9139680a064ddf0550cc15504ddf350ca02b` contains README, LICENSE and .gitignore only. Search other legacy projects for actual implementation. Track #60 and #61. No legacy writes.

Approved greenfield names: Azesp DbOps and Azesp TestOps. Legacy project names and source references remain unchanged. TestOps discovery is tracked by #60.

## TestOps implementation located — #60
Read-only code search in `azasp/GoodLooks` at commit `4b4a94bf296140570738a54411afbe03380f804f` identifies actual legacy implementation, unlike the empty AZ.ApiTester repository. Paths relative to source/: `Tests/GoodLooks.Testing.Core/ActionPipeline/IPipelineAction.cs` (async execution and notes), `ActionPipeline/PipelineRegistry.cs` (case-insensitive alias/version registry, under same project), `Tests/GoodLooks.Testing.Core/Framework/PipelineActionDescriptor.cs` (parameter metadata and DI factory), `Tests/GoodLooks.Testing.Core/ActionPipeline/Actions/Http/HttpAction.cs` (HTTP verb aliases), `Tests/GoodLooks.Testing.Core/ActionPipeline/Actions/Item/ItemAction.cs` (load/save/assert), `Tests/GoodLooks.Automation/ContextRunner.cs` and `Program.cs` (runner and DI), `Core/GoodLooks.Generators/PipelineActionGeneratorV1.cs` and `Core/GoodLooks.Core/Framework/PipelineActionAttribute.cs` (attribute-driven generation). Search snippets only; full implementation, reporting, plugin security, tests and dependency suitability remain to be audited. No legacy writes or public source copying.
