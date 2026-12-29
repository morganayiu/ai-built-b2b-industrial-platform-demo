# AI-Built B2B Industrial Platform Demo

**English** | [简体中文](README.zh-CN.md)

> **Showcase only.** All customers, orders, transactions, and business records shown here are fictional test data. The demo ran in an isolated local environment and was not connected to any company system. It is not a production deployment. Identifying details in the screenshots have been removed or replaced with generic labels.

## Overview

This demo was designed for an industrial motion-control manufacturer. It connects a product website, inquiry management, order processing, after-sales service, and analytics into one workflow, using open-source systems and a custom Python connector.

It was built by Morgana Yiu, an e-commerce and brand director with a business background rather than a professional software development background, working with AI coding agents. This repository documents the project; the original application source code and environment configuration are not included.

## The problem

Industrial B2B buyers often need to compare technical specifications before choosing a component. Some want to buy a standard product or a sample directly, while others need a quotation, a custom design, or advice from an engineer.

Meanwhile, inquiries arrive through many channels: the website, exhibitions, technical sessions, field sales visits, and distributors. When those inquiries, orders, and support requests live in separate places, it is harder to decide who should follow up, track what happened next, and understand which channels generated business.

## What was built

A single demonstration platform covering:

1. **Product discovery and purchasing.** Buyers filter and compare products, view technical information, request samples or quotations, and place simulated orders.
2. **Lead management.** Nine types of inquiry forms feed a shared CRM, where leads are classified, deduplicated, and routed.
3. **AI assistance.** A local language model helps sales staff review leads and helps buyers find answers in published product information.
4. **Operations.** Approved content is published to the website, orders flow into the ERP, and after-sales and customer feedback are tracked through to closure.
5. **Analytics.** Dashboards show the sales funnel and marketing attribution.

## Architecture

```mermaid
flowchart LR
    Users["Buyers, sales staff, distributors"] --> WP["WordPress + WooCommerce<br/>Storefront, inquiry forms, CMS, portals"]
    WP <-->|APIs and webhooks| C["Python connector<br/>Routing, synchronization, workflows"]
    PIM["UnoPim<br/>Product information and documents"] <--> C
    C <-->|APIs and webhooks| ERP["ERPNext<br/>CRM, quotations, ERP orders, support"]
    C --> AI["Ollama + Qwen3<br/>Local language model"]
    Market["Simulated online marketplaces"] --> C
    ERP -->|Read-only access| MB["Metabase<br/>Analytics dashboards"]
```

| Component | Role |
|---|---|
| WordPress and WooCommerce | Product pages, inquiries, simulated checkout, content, customer account, distributor portal |
| UnoPim | Product information management and document management |
| Python (Flask) | Integration, routing rules, synchronization, and AI workflows |
| ERPNext | CRM pipeline, sales orders, shipments, approvals, and after-sales cases |
| Ollama with Qwen3 | Local inference for lead triage, summaries, and retrieval-augmented answers |
| Metabase | Funnel, channel, and attribution dashboards |
| Docker | Isolated local environment for the components |

## Features

### Storefront and product selection
- Product filtering, comparison, detail pages, technical document downloads, and a local 3D preview.
- Sample purchases and standard-product checkout through a simulated payment gateway; no real payments.
- Automatic checks against available inventory in the ERP, including when adding to the cart, changing quantities, checking out, and reordering.
- Quantity-based pricing consistent between the storefront and the ERP.
- Customer accounts, a distributor portal, an exhibition tablet mode, and a field sales interface.
- Solutions, case studies, and video content, plus structured metadata, a sitemap, and other basic SEO features.

### Inquiries, CRM, and routing
- Nine inquiry forms: requests for quotation, customization, sample trials, standard-product questions, exhibition registration, technical-session scans, field sales registration, distributor referrals, and handoffs from the AI assistant.
- Automatic CRM tagging and follow-up tasks, merging of repeated inquiries, and conversion from lead to opportunity to quotation.
- Private attachments for drawings uploaded with customization requests.
- Routing rules that send standard purchases to the self-service store and custom, negotiated, out-of-stock, or special-requirement inquiries to sales. Distributor referrals retain their distributor attribution.
- A routing preview shown to the buyer before submitting a form.

### Orders and channels
- Store orders become ERP sales orders; shipments and tracking numbers are returned to the buyer.
- Duplicate callbacks do not create duplicate orders.
- Simulated orders from online marketplaces are imported, deduplicated, converted into ERP orders, shipped, and linked back to tracking information.

### Content, after-sales, and analytics
- Content approval before publication, with review stages, version archiving, and an audit trail.
- An isolated queue simulating social media distribution.
- Customer feedback (Voice of Customer) collected from the website, customer account, and distributor portal, with replies returned to the portal.
- Issue-to-resolution after-sales workflow linked to product serial numbers and customer feedback.
- Delivery estimates based on inventory and purchase orders.
- First-touch and last-touch marketing attribution, including offline leads and larger sales opportunities.
- Metabase dashboards for the sales funnel, countries, industries, sources, and service metrics.

## Screenshots

The interface is primarily in Chinese.

### Storefront
![Demo storefront](docs/screenshots/01-storefront.png)

### Inquiry forms
![Nine inquiry form types](docs/screenshots/02-inquiry-forms.png)

### CRM pipeline
![CRM lead board](docs/screenshots/03-crm-kanban.png)

### AI lead triage
![AI lead suggestion awaiting sales confirmation](docs/screenshots/04-ai-lead-triage.png)

### AI product assistant
![Product assistant answering with a cited source](docs/screenshots/05-ai-assistant.png)

### AI sales briefing
![AI-generated sales briefing with calculated statistics](docs/screenshots/06-ai-briefing.png)

### Order and shipment tracking
![Customer order linked to the ERP](docs/screenshots/07-order-tracking.png)

### Content approval
![Content approval and publishing record](docs/screenshots/08-content-approval.png)

Some screenshots were captured during earlier iterations, so individual interface details may differ from the final version.

## How AI was used

### AI inside the platform
- **Lead triage:** A local model proposes a grade, summary, tags, and assignment. These remain suggestions until a salesperson confirms them.
- **Sales briefings:** Statistics are calculated by code, and the model writes key points and suggested actions. Sentences containing numbers absent from those statistics are removed.
- **Retrieval-augmented assistant:** The assistant searches only published product data, public documents, and published content, and cites its sources. If an answer contains unsupported numbers, it falls back to quoting the source. Restricted material is excluded from the index. Unanswered questions can be transferred to a person through the CRM.

### Building the demo with AI
The business requirements were described in plain language, and AI coding agents were used to set up the local services, implement the integrations and interfaces, and write acceptance tests. Development proceeded in stages: each stage delivered a working flow, which was reviewed and tested before moving on. Business rules were revised during development in response to reviews, and earlier acceptance tests were rerun as regression checks.

The business contribution was defining the workflows, confirming and revising the rules, reviewing the results, and deciding what to build next. The implementation relied on AI agents and existing open-source software.

## Verification

The following results are taken from the demo's recorded acceptance checks on December 28, 2026. They demonstrate functional behavior in the test environment; they are not measurements of commercial performance.

| Acceptance suite | Result |
|---|---|
| CRM and AI | 20/20 passed |
| Storefront, portals, and routing | 57/57 passed |
| Customer feedback, delivery information, channels, and analytics | 29/29 passed |
| Inventory validation | 10/10 passed |
| First-touch attribution | 10/10 passed |
| CMS, distribution queue, 3D preview, and additional analytics | 44/44 passed |
| After-sales issue resolution | 36/36 passed |
| Regional routing, structured customization, and offline/field interfaces | 28/28 passed on rerun (25/28 on the first run, attributed to intermittent offline-browser behavior) |
| Additional catalog currency | 13/13 passed |
| Customer feedback closure | 21/21 passed |

Cross-system consistency checks also reported no inconsistencies. Earlier end-to-end recordings verified three complete flows: order to shipment tracking, inquiry deduplication and routing, and two-stage content approval before publication.

## Code sample

[`examples/lead_routing.py`](examples/lead_routing.py) is a small, independently written illustration of inquiry routing and lead grading, using fictional data. It is not copied from the original application and does not reproduce its internal business rules. Run it with:

```bash
python3 examples/lead_routing.py
```

## Limitations

- The demo was built for validation and has not been deployed to production.
- Support for additional languages was deferred.
- One recorded known issue affected real-time updates in the ERP administration interface; acceptance checks were not affected.

## License

The content of this showcase repository is available under the [MIT License](LICENSE). Third-party software names belong to their respective owners, and third-party software remains subject to its own licenses.
