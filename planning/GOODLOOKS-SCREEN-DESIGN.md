# Screen and navigation catalogue
Proposed routes; approval required. All screens use shared shell, semantic IDs, localized resources, theme tokens, adaptive layouts, keyboard/focus and loading/empty/error/retry states. Preserve filters in URLs and unsaved input on locale changes. Authorization enforced by API.
| Route | Persona | Components and actions | Milestone |
|---|---|---|---|
| / | Guest | Hero, collection cards, product carousel, search, consent | R22 |
| /collections/:slug | Guest | Facets, sort, product grid, pagination | R22 |
| /search | Guest | Search suggestions, filters, no-results alternatives | R22 |
| /products/:slug | Guest | Gallery, variant selector, price, stock, delivery estimate, add to cart | R22 |
| /login, /register, /recover | Guest | Password/OTP, validation, resend timer, safe redirect | R18 |
| /wishlist | Customer | Product cards, remove, move to cart | R24 |
| /cart | Guest/customer | Lines, quantity, price changes, coupon, totals | R24 |
| /checkout | Eligible shopper | Contact, address, shipping, payment, review | R26 |
| /checkout/result | Shopper | Pending/success/failure, safe retry, order reference | R26 |
| /account/profile, /account/addresses | Customer | Governed forms, preferences, consent | R18 |
| /account/orders/:id | Customer | Timeline, lines, invoice, cancellation/return eligibility | R26 |
| /support | Guest/customer | FAQ, ticket form, order-linked support | R27 |
| /admin | Staff | Role dashboard, navigation | R18 |
| /admin/products, /admin/products/:id | Catalogue staff | Grid, editor, variants, media, translations, publish | R29 |
| /admin/inventory | Inventory staff | Stock ledger, adjustment, low stock | R29 |
| /admin/orders/:id | Fulfilment staff | Status, dispatch, tracking, audit | R29 |
| /admin/returns, /admin/promotions | Authorized staff | Review, refund approval, promotion editor | R29 |
| /admin/settings | Admin | Roles, markets, themes, translations, content | R29 |
Admin web vs desktop scope must be reconciled; R29 currently desktop operations, not authorization to implement web admin there. Each screen issue must specify route guard, API, control keys, validation, accessibility, responsive states, negative cases and Playwright or native test IDs. Deep links, back navigation, expired session and safe redirect tested. No sensitive data in URL.
