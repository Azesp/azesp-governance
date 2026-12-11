# Permission matrix proposal
Deny by default. Permission names are candidates, not approved grants. Every grant scoped to tenant and where applicable store/resource; own-resource checks for customers. Platform operations separate from tenant administration.
| Persona | Candidate allowed actions | Explicit exclusions |
|---|---|---|
| Guest | Published catalogue, search, guest cart | Private orders, admin |
| Customer | Own profile, cart, orders, eligible returns | Other customer data, staff operations |
| Catalogue editor | Product draft/edit/media/translation | Refund, role management |
| Catalogue publisher | Publish approved catalogue | Payment capture/refund |
| Inventory operator | Stock view/adjust/reservation review | Role management, refund |
| Fulfilment operator | Order fulfilment/dispatch/tracking | Price change, refund |
| Support | Assigned tenant tickets and minimal order view | Full payment data, role management |
| Finance | Reconciliation, eligible refund request | Catalogue publish, role management |
| Refund approver | Approve within policy/limit | Self-approval where separation required |
| Tenant admin | Scoped membership/configuration | Other tenants, platform secrets |
| Platform operator | Explicit audited operational access | Unrestricted customer data by default |
Permission keys proposed resource.action, e.g. catalogue.product.edit, inventory.stock.adjust, order.fulfil, payment.refund.request, payment.refund.approve. No role-name checks in domain; authorize permission + resource scope. Define grant/revoke audit, session invalidation and escalation rules. UI hides/disables only for usability; API authoritative. TestOps each allow/deny, unauthenticated, wrong tenant/store, revoked permission and direct-object access. Playwright verify restricted UI and direct route behavior. Exact role grants and refund thresholds owner-approved.
