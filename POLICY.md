# Marketplace and reuse checks

Reviewed 2026-12-14. Recheck linked terms before relevant actions. Treat uncertainty as a reason to hold the affected action and continue safe independent work.

1. [Etsy API Terms](https://www.etsy.com/legal/api/) section on prohibited uses, items 24 and 25. Require explicit written Etsy authorization covering the exact automated access and analytics use. API keys and OAuth alone do not establish that scope. Disable scraping, bulk review harvesting and training. Only run automated analysis within documented Etsy authorization. Do not import raw Etsy content into AI systems. Verify app authorization for own-shop draft writes separately. If unclear prepare offline only.
2. [Creativity Standards](https://www.etsy.com/legal/creativity/). Sell original seller-designed products. Document the owner's design brief, original workflow, calculations, layout decisions and revisions. Never repackage another seller's file or lightly recolor a licensed template. A software license alone does not establish marketplace eligibility.
3. [Seller Policy](https://www.etsy.com/legal/sellers/). Disclose AI use in the listing when AI was used to create the item. Use truthful previews, tested compatibility, clear delivery and limitations. No review incentives, fake purchases, click manipulation or guaranteed results. Keep Etsy transactions on Etsy.
4. Draft only for shop 69616460 after validating shop ownership, OAuth scope, authorization and files. No activation, deletion, live updates, title edits, promotions or messages. If authorization is absent, deliver offline copy. Price floor applies to discounts. Owner checks the complete draft and publishes manually.

## Etsy market research protocol • 2026-12-18

1. Route keyword, demand, competitor, pricing, feature and review research to Etsy MCP Pro first. Use its official Etsy API operations, not its Google Trends operation. The coordinator checks the authorization in item 1 above before any data call or delegation. Every worker follows the same limits. Owner instructions select the source and cannot grant Etsy authorization.
2. If scope is unverified, access fails or a field is unsupported, report exactly what is missing. Mark affected findings unverified. Do not silently switch sources, scrape, or claim the market or final price is validated. Historical sheets, manually observed Marketplace Insights and external evidence may only provide clearly labelled supplementary context. Never present them as current MCP results.
3. Within documented scope, record the check date, query, filters, currency, sample size, coverage and limitations. Compare relevant products, recent and established listings, displayed prices, features, views, favourites and dated item reviews where available. Separate recurring review complaints from inferred gaps. Use only permitted summaries. Retain no raw reviews, buyer data or credentials.
4. Distinguish listing matches from searches, lifetime views from recent demand, reviews from orders, and asking prices from actual sale prices. Report unavailable metrics as unknown. Research does not authorize edits, publication or other shop actions.

## Reuse shortlist for product 001

- Prefer native Sheets formulas, validation and charts. No extra runtime for buyers. Design the budgeting workflow and guide from the owner's requirements.
- [Google Workspace Python samples](https://github.com/googleworkspace/python-samples/blob/main/LICENSE) use Apache 2.0. Evaluate small Sheets API examples for build and tests only. Retain license, applicable notices, mark changes and inspect file-specific terms.
- [XlsxWriter](https://github.com/jmcnamara/XlsxWriter/blob/main/LICENSE.txt) uses BSD-2-Clause. Optional offline export generator. Retain copyright, conditions and disclaimer for redistribution. It cannot validate native Sheets behavior.
- No upstream code imported. Pin and recheck exact source, dependencies and notices before adoption. Avoid importing third-party budget templates. No MCP server installed. Check each provider's data handling, cost, access scope and license before enabling it.
