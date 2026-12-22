# 完整 REST API 操作索引

共 376 个操作，路径前缀 `/api/rest`。原始请求和响应 schema 见 `10.18.0-v1.39.json`。

| 方法 | 路径 | 功能 | 标签 |
|---|---|---|---|
| POST | `/admin/command/apply-dynamic-settings` | Reload and apply dynamic Hub Settings | General, Admin |
| POST | `/admin/command/load-new-adapter-dlls` | Dynamically load adapters from the maker / taker adapter dll folders that are not already loaded in the hub | General, Admin |
| POST | `/admin/command/load-new-license` | Load a new license | General, Admin |
| POST | `/admin/command/restart-service` | Restart the Hub Service | General, Admin |
| GET | `/admin/hub-locations` | Returns the active Hub location and a list of available Hub locations | General, Admin |
| GET | `/admin/hub-version` | Returns the version of the Hub currently running | General, Admin |
| POST | `/cfd-dividend` | CFD Dividend | General, Corporate Actions |
| POST | `/cfd-split` | CFD Split | General, Corporate Actions |
| GET | `/core-symbol` | Get all Core Symbols | General, Hub |
| GET | `/credit-group` | Retrieve all credit groups | General, Risk Management |
| GET | `/credit-group/{id}/positions` | Retrieve all core symbol positions of a credit group | General, Risk Management |
| GET | `/currency-exposure` | Retrieve currency exposure details by currency | General, Risk Management |
| GET | `/entity` | Retrieve all entities | General, Admin |
| GET | `/entity-currency-exposure` | Retrieve currency exposure details by entities | General, Risk Management |
| PUT | `/entity/{id}` | Set entity properties | General, Admin |
| GET | `/event-schedule/active` | Get all Active Events | General, Hub |
| POST | `/event-schedule/manual` | Add Manual Event Activation | General, Hub |
| GET | `/event-schedule/manual` | List Manual Event Activations | General, Hub |
| DELETE | `/event-schedule/manual/{id}` | Remove Manual Event Activation | General, Hub |
| GET | `/maker` | Get the status of all Makers | General, Maker |
| POST | `/maker-admin/killswitch/{commandId}` | Maker Connection Killswitch | General, Maker |
| PATCH | `/maker/{id}` | Update parameters for a Maker | General, Maker |
| POST | `/maker/{id}/commands/{commandId}` | Execute the specified command on a Maker | General, Maker |
| GET | `/maker/{id}/maker-symbols` | Get the status of all Symbols for a specified Maker | General, Maker |
| PATCH | `/maker/{id}/maker-symbols/{symbolId}` | Update the parameters for a Maker Symbol | General, Maker |
| GET | `/margin-account` | Retrieve all Margin Accounts | General, Margin Account |
| GET | `/margin-account-admin/{id}/taker-symbols` | Retrieve Taker Symbols available to a Margin Account | General, Margin Account |
| GET | `/margin-account/{id}` | Retrieve a single Margin Account | General, Margin Account |
| POST | `/margin-account/{id}/ledger` | Add a multi-entry ledger transaction to a Margin Account | General, Margin Account |
| GET | `/margin-account/{id}/ledger` | Retrieve Margin Ledger Entries | General, Margin Account |
| GET | `/margin-account/{id}/ledger/currency-balance` | Retrieve ledger currency balances for a single Margin Account | General, Margin Account |
| GET | `/margin-account/{id}/positions` | Retrieve positions held by a single Margin Account | General, Margin Account |
| POST | `/margin-account/{id}/trade/multileg-order` | Place an Order for a Taker in a Margin Account | General, Margin Account |
| GET | `/margin-account/{id}/trade/multileg-order` | Get a list of Margin Account Orders | General, Margin Account |
| GET | `/margin-account/{id}/trade/multileg-order/{requestNewId}` | Get the status of a Margin Account Order | General, Margin Account |
| GET | `/margin-account/{id}/trade/multileg-quotes` | Retrieve quotes for a Taker in a Margin Account | General, Margin Account |
| POST | `/margin-account/{id}/trade/order` | Place an Order for a Taker in a Margin Account | General, Margin Account |
| GET | `/margin-account/{id}/trade/order` | Get a list of Margin Account Orders | General, Margin Account |
| PATCH | `/margin-account/{id}/trade/order/{requestNewId}` | Replace an order for a Taker in a Margin Account | General, Margin Account |
| GET | `/margin-account/{id}/trade/order/{requestNewId}` | Get the status of a Margin Account Order | General, Margin Account |
| GET | `/margin-account/{id}/trade/quotes` | Retrieve quotes for a Taker in a Margin Account | General, Margin Account |
| GET | `/marginplus-account-admin/account-group-info/` | Retrieve Taker Symbols available to each MarginPlus Account Group | General, MarginPlus Admin |
| GET | `/marginplus-account-admin/account-group-info/{groupId}` | Retrieve Taker Symbols available to a MarginPlus Account Group | General, MarginPlus Admin |
| POST | `/marginplus-account-admin/command/notify-account-email-changed` | Notify the Hub that a MarginPlus user's email address has changed | General, MarginPlus Admin |
| POST | `/marginplus-account-admin/restore/{accountId}` | Restore a previously archived MarginPlus account | General, MarginPlus Admin |
| GET | `/marginplus-account-admin/taker-stream-symbols` | Retrieve Taker Symbols available in the MarginPlus system | General, MarginPlus Admin |
| DELETE | `/marginplus-account-admin/{accountId}` | Archive a MarginPlus account | General, MarginPlus Admin |
| POST | `/marginplus-account/{id}/adjustment-ticket` | Open a MarginPlus ticket by adjustment. | General, MarginPlus Account |
| PUT | `/marginplus-account/{id}/adjustment-ticket/{ticketId}` | Close a MarginPlus ticket by adjustment. | General, MarginPlus Account |
| POST | `/marginplus-account/{id}/ledger` | Add a multi-entry ledger transaction to a MarginPlus Account | General, MarginPlus Account |
| GET | `/marginplus-account/{id}/ledger` | Retrieve MarginPlus ledger entries | General, MarginPlus Account |
| GET | `/marginplus-account/{id}/taker-symbols` | Retrieve Taker Symbols available to a MarginPlus Account | General, MarginPlus Account |
| POST | `/marginplus-account/{id}/trade/orders` | Open a MarginPlus order. | General, MarginPlus Account |
| DELETE | `/marginplus-account/{id}/trade/orders/{orderId}` | Cancel a pending MarginPlus order. | General, MarginPlus Account |
| PATCH | `/marginplus-account/{id}/trade/orders/{orderId}` | Modify a MarginPlus order. | General, MarginPlus Account |
| PUT | `/marginplus-account/{id}/trade/positions/{positionId}` | Close a MarginPlus position. | General, MarginPlus Account |
| PATCH | `/marginplus-account/{id}/trade/positions/{positionId}` | Modify a MarginPlus position. | General, MarginPlus Account |
| GET | `/marginplus-account/{id}/trade/quotes` | Retrieve quotes for a Taker in a MarginPlus Account | General, MarginPlus Account |
| GET | `/module-status` | Get Hub Module Status | General, Status |
| GET | `/multileg-quotes` | Retrieve quotes in multileg (modern) format | General, Quotes |
| GET | `/organization` | Retrieve all organizations | General, Admin |
| PUT | `/organization/{id}` | Set organization alias | General, Admin |
| GET | `/pending-risk-checks` | Get all pending risk checks | General, Risk Check |
| POST | `/pending-risk-checks/{id}/action/finalize` | Finalize a pending risk check | General, Risk Check |
| GET | `/portfolio` | Get all portfolios | General, Portfolios |
| GET | `/portfolio/{id}/asset-positions` | Get all asset positions for a given portfolio | General, Portfolio Asset Positions |
| POST | `/portfolio/{id}/asset-systematic-hedge-module/action` | Tip asset position of a portfolio mapped to the asset hedge module profile | General, Portfolio Positions |
| GET | `/portfolio/{id}/component-risk-positions` | Get all component risk positions for a given portfolio | General, Portfolio Component Risk Positions |
| POST | `/portfolio/{id}/component-risk-systematic-hedge-module/action` | Tip component risk position of a portfolio mapped to the component risk hedge module profile | General, Portfolio Positions |
| GET | `/portfolio/{id}/currency-positions` | Get all currency positions for a given portfolio | General, Portfolio Currency Positions |
| POST | `/portfolio/{id}/currency-systematic-hedge-module/action` | Tip currency position of a portfolio mapped to the currency hedge module profile | General, Portfolio Positions |
| GET | `/portfolio/{id}/layered-currency-hedges` | Get layered currency hedge entry states for a given portfolio, optionally filtered by position currency and hedge symbol | General, Portfolio Layered Currency Hedge Positions |
| GET | `/portfolio/{id}/layered-position-hedges` | Get layered hedge entry states for a given portfolio, optionally filtered by instrument and tenor | General, Portfolio Layered Hedge Positions |
| GET | `/portfolio/{id}/passive-hedge-positions` | Get all passive hedge positions for a given portfolio | General, Portfolio Passive Hedge Positions |
| GET | `/portfolio/{id}/positions` | Get all positions for a given portfolio | General, Portfolio Positions |
| GET | `/portfolio/{id}/skew-positions` | Get all skew positions for a given portfolio | General, Portfolio Skew Positions |
| GET | `/position-change` | Position Change Request | General, Risk Management |
| PATCH | `/pricing-algo-settings` | pricing-algo-settings - Modify an array of Pricing Algo Maker/Taker settings | Settings, Pricing Algo |
| GET | `/pricing-algo-settings` | pricing-algo-settings - Retrieve all Pricing Algo Maker/Taker settings as an array | Settings, Pricing Algo |
| GET | `/quotes` | Retrieve quotes in the old single leg format | General, Quotes |
| POST | `/rfq-cancel-dealer-intervention` | Cancel RFQ Request | General, Risk Management |
| POST | `/rfq-cancel-portfolio` | Cancel a portfolio API RFQ Request | General, Risk Management |
| POST | `/rfq-cancel-taker` | Cancel a Taker API RFQ Request | General, Risk Management |
| POST | `/rfq-pause-quoting` | Pause RFQ Quoting Request | General, Risk Management |
| POST | `/rfq-request-portfolio` | Create a Portfolio API RFQ Request | General, Risk Management |
| POST | `/rfq-request-taker` | Create a Taker API RFQ Request | General, Risk Management |
| POST | `/rfq-resume-quoting` | Resume RFQ Quoting Request | General, Risk Management |
| POST | `/risk-adjustment` | Add a risk management adjustment | General, Risk Management |
| POST | `/risk-adjustment ` | Add multiple risk management adjustments | General, Risk Management |
| POST | `/risk-trade/multileg-order` | Place a Risk Management Order (supports multileg) | General, Risk Management |
| GET | `/risk-trade/multileg-order` | Get a list of Risk Management Orders | General, Risk Management |
| GET | `/risk-trade/multileg-order/{requestNewId}` | Get the status of a Risk Management Order | General, Risk Management |
| POST | `/risk-trade/order` | Place a single leg Risk Management Order | General, Risk Management |
| GET | `/risk-trade/order` | Get a list of Risk Management Orders | General, Risk Management |
| PATCH | `/risk-trade/order/{requestNewId}` | Replace a Risk Management Order | General, Risk Management |
| GET | `/settings/broker/{brokerId}/gap-level-mapping` | broker/{brokerId}/gap-level-mapping - Retrieve all Resource settings as an array | Settings, Order Routing - Gap Level Mappings |
| POST | `/settings/broker/{brokerId}/gap-level-mapping` | broker/{brokerId}/gap-level-mapping - Create a new Resource | Settings, Order Routing - Gap Level Mappings |
| GET | `/settings/broker/{brokerId}/gap-level-mapping/{id}` | broker/{brokerId}/gap-level-mapping - Retrieve a single Resource's settings | Settings, Order Routing - Gap Level Mappings |
| PATCH | `/settings/broker/{brokerId}/gap-level-mapping/{id}` | broker/{brokerId}/gap-level-mapping - Modify an existing Resource | Settings, Order Routing - Gap Level Mappings |
| PUT | `/settings/broker/{brokerId}/gap-level-mapping/{id}` | broker/{brokerId}/gap-level-mapping - Replace an existing Resource | Settings, Order Routing - Gap Level Mappings |
| DELETE | `/settings/broker/{brokerId}/gap-level-mapping/{id}` | broker/{brokerId}/gap-level-mapping - Delete a Resource | Settings, Order Routing - Gap Level Mappings |
| GET | `/settings/broker/{brokerId}/gap-level-profile` | broker/{brokerId}/gap-level-profile - Retrieve all Resource settings as an array | Settings, Order Routing - Gap Level Profiles |
| POST | `/settings/broker/{brokerId}/gap-level-profile` | broker/{brokerId}/gap-level-profile - Create a new Resource | Settings, Order Routing - Gap Level Profiles |
| GET | `/settings/broker/{brokerId}/gap-level-profile/{id}` | broker/{brokerId}/gap-level-profile - Retrieve a single Resource's settings | Settings, Order Routing - Gap Level Profiles |
| PATCH | `/settings/broker/{brokerId}/gap-level-profile/{id}` | broker/{brokerId}/gap-level-profile - Modify an existing Resource | Settings, Order Routing - Gap Level Profiles |
| PUT | `/settings/broker/{brokerId}/gap-level-profile/{id}` | broker/{brokerId}/gap-level-profile - Replace an existing Resource | Settings, Order Routing - Gap Level Profiles |
| DELETE | `/settings/broker/{brokerId}/gap-level-profile/{id}` | broker/{brokerId}/gap-level-profile - Delete a Resource | Settings, Order Routing - Gap Level Profiles |
| GET | `/settings/broker/{brokerId}/order-routing-mapping` | broker/{brokerId}/order-routing-mapping - Retrieve all Resource settings as an array | Settings, Order Routing Mappings |
| POST | `/settings/broker/{brokerId}/order-routing-mapping` | broker/{brokerId}/order-routing-mapping - Create a new Resource | Settings, Order Routing Mappings |
| GET | `/settings/broker/{brokerId}/order-routing-mapping/{id}` | broker/{brokerId}/order-routing-mapping - Retrieve a single Resource's settings | Settings, Order Routing Mappings |
| PATCH | `/settings/broker/{brokerId}/order-routing-mapping/{id}` | broker/{brokerId}/order-routing-mapping - Modify an existing Resource | Settings, Order Routing Mappings |
| PUT | `/settings/broker/{brokerId}/order-routing-mapping/{id}` | broker/{brokerId}/order-routing-mapping - Replace an existing Resource | Settings, Order Routing Mappings |
| DELETE | `/settings/broker/{brokerId}/order-routing-mapping/{id}` | broker/{brokerId}/order-routing-mapping - Delete a Resource | Settings, Order Routing Mappings |
| GET | `/settings/broker/{brokerId}/order-routing-profile` | broker/{brokerId}/order-routing-profile - Retrieve all Resource settings as an array | Settings, Order Routing Profiles |
| POST | `/settings/broker/{brokerId}/order-routing-profile` | broker/{brokerId}/order-routing-profile - Create a new Resource | Settings, Order Routing Profiles |
| GET | `/settings/broker/{brokerId}/order-routing-profile/{id}` | broker/{brokerId}/order-routing-profile - Retrieve a single Resource's settings | Settings, Order Routing Profiles |
| PATCH | `/settings/broker/{brokerId}/order-routing-profile/{id}` | broker/{brokerId}/order-routing-profile - Modify an existing Resource | Settings, Order Routing Profiles |
| PUT | `/settings/broker/{brokerId}/order-routing-profile/{id}` | broker/{brokerId}/order-routing-profile - Replace an existing Resource | Settings, Order Routing Profiles |
| DELETE | `/settings/broker/{brokerId}/order-routing-profile/{id}` | broker/{brokerId}/order-routing-profile - Delete a Resource | Settings, Order Routing Profiles |
| GET | `/settings/broker/{brokerId}/portfolio` | broker/{brokerId}/portfolio - Retrieve all Resource settings as an array | Settings, Portfolio |
| POST | `/settings/broker/{brokerId}/portfolio` | broker/{brokerId}/portfolio - Create a new Resource | Settings, Portfolio |
| GET | `/settings/broker/{brokerId}/portfolio/{id}` | broker/{brokerId}/portfolio - Retrieve a single Resource's settings | Settings, Portfolio |
| PATCH | `/settings/broker/{brokerId}/portfolio/{id}` | broker/{brokerId}/portfolio - Modify an existing Resource | Settings, Portfolio |
| PUT | `/settings/broker/{brokerId}/portfolio/{id}` | broker/{brokerId}/portfolio - Replace an existing Resource | Settings, Portfolio |
| DELETE | `/settings/broker/{brokerId}/portfolio/{id}` | broker/{brokerId}/portfolio - Delete a Resource | Settings, Portfolio |
| GET | `/settings/credit-group` | credit-group - Retrieve all Resource settings as an array | Settings, Credit Groups |
| POST | `/settings/credit-group` | credit-group - Create a new Resource | Settings, Credit Groups |
| GET | `/settings/credit-group/{id}` | credit-group - Retrieve a single Resource's settings | Settings, Credit Groups |
| PATCH | `/settings/credit-group/{id}` | credit-group - Modify an existing Resource | Settings, Credit Groups |
| PUT | `/settings/credit-group/{id}` | credit-group - Replace an existing Resource | Settings, Credit Groups |
| DELETE | `/settings/credit-group/{id}` | credit-group - Delete a Resource | Settings, Credit Groups |
| GET | `/settings/gap-level-mapping` | gap-level-mapping - Retrieve all Resource settings as an array | Settings, Order Routing - Gap Level Mappings |
| POST | `/settings/gap-level-mapping` | gap-level-mapping - Create a new Resource | Settings, Order Routing - Gap Level Mappings |
| GET | `/settings/gap-level-mapping/profiles` | gap-level-mapping/profiles - Retrieve all Resource settings as an array | Settings, Order Routing - Gap Level Mapping Profiles |
| POST | `/settings/gap-level-mapping/profiles` | gap-level-mapping/profiles - Create a new Resource | Settings, Order Routing - Gap Level Mapping Profiles |
| GET | `/settings/gap-level-mapping/profiles/{id}` | gap-level-mapping/profiles - Retrieve a single Resource's settings | Settings, Order Routing - Gap Level Mapping Profiles |
| PATCH | `/settings/gap-level-mapping/profiles/{id}` | gap-level-mapping/profiles - Modify an existing Resource | Settings, Order Routing - Gap Level Mapping Profiles |
| PUT | `/settings/gap-level-mapping/profiles/{id}` | gap-level-mapping/profiles - Replace an existing Resource | Settings, Order Routing - Gap Level Mapping Profiles |
| DELETE | `/settings/gap-level-mapping/profiles/{id}` | gap-level-mapping/profiles - Delete a Resource | Settings, Order Routing - Gap Level Mapping Profiles |
| GET | `/settings/gap-level-mapping/profiles/{profileId}/settings` | gap-level-mapping/profiles/{profileId}/settings - Retrieve all Resource settings as an array | Settings, Order Routing - Gap Level Mapping Profiles |
| POST | `/settings/gap-level-mapping/profiles/{profileId}/settings` | gap-level-mapping/profiles/{profileId}/settings - Create a new Resource | Settings, Order Routing - Gap Level Mapping Profiles |
| GET | `/settings/gap-level-mapping/profiles/{profileId}/settings/{id}` | gap-level-mapping/profiles/{profileId}/settings - Retrieve a single Resource's settings | Settings, Order Routing - Gap Level Mapping Profiles |
| PATCH | `/settings/gap-level-mapping/profiles/{profileId}/settings/{id}` | gap-level-mapping/profiles/{profileId}/settings - Modify an existing Resource | Settings, Order Routing - Gap Level Mapping Profiles |
| PUT | `/settings/gap-level-mapping/profiles/{profileId}/settings/{id}` | gap-level-mapping/profiles/{profileId}/settings - Replace an existing Resource | Settings, Order Routing - Gap Level Mapping Profiles |
| DELETE | `/settings/gap-level-mapping/profiles/{profileId}/settings/{id}` | gap-level-mapping/profiles/{profileId}/settings - Delete a Resource | Settings, Order Routing - Gap Level Mapping Profiles |
| GET | `/settings/gap-level-mapping/{id}` | gap-level-mapping - Retrieve a single Resource's settings | Settings, Order Routing - Gap Level Mappings |
| PATCH | `/settings/gap-level-mapping/{id}` | gap-level-mapping - Modify an existing Resource | Settings, Order Routing - Gap Level Mappings |
| PUT | `/settings/gap-level-mapping/{id}` | gap-level-mapping - Replace an existing Resource | Settings, Order Routing - Gap Level Mappings |
| DELETE | `/settings/gap-level-mapping/{id}` | gap-level-mapping - Delete a Resource | Settings, Order Routing - Gap Level Mappings |
| GET | `/settings/gap-level-profile` | gap-level-profile - Retrieve all Resource settings as an array | Settings, Order Routing - Gap Level Profiles |
| POST | `/settings/gap-level-profile` | gap-level-profile - Create a new Resource | Settings, Order Routing - Gap Level Profiles |
| GET | `/settings/gap-level-profile/{id}` | gap-level-profile - Retrieve a single Resource's settings | Settings, Order Routing - Gap Level Profiles |
| PATCH | `/settings/gap-level-profile/{id}` | gap-level-profile - Modify an existing Resource | Settings, Order Routing - Gap Level Profiles |
| PUT | `/settings/gap-level-profile/{id}` | gap-level-profile - Replace an existing Resource | Settings, Order Routing - Gap Level Profiles |
| DELETE | `/settings/gap-level-profile/{id}` | gap-level-profile - Delete a Resource | Settings, Order Routing - Gap Level Profiles |
| GET | `/settings/index-instrument-definitions` | index-instrument-definitions - Retrieve all Resource settings as an array | Settings, Index Instrument Definition |
| POST | `/settings/index-instrument-definitions` | index-instrument-definitions - Create a new Resource | Settings, Index Instrument Definition |
| GET | `/settings/index-instrument-definitions/{id}` | index-instrument-definitions - Retrieve a single Resource's settings | Settings, Index Instrument Definition |
| PATCH | `/settings/index-instrument-definitions/{id}` | index-instrument-definitions - Modify an existing Resource | Settings, Index Instrument Definition |
| PUT | `/settings/index-instrument-definitions/{id}` | index-instrument-definitions - Replace an existing Resource | Settings, Index Instrument Definition |
| DELETE | `/settings/index-instrument-definitions/{id}` | index-instrument-definitions - Delete a Resource | Settings, Index Instrument Definition |
| GET | `/settings/maker-pools` | maker-pools - Retrieve all Resource settings as an array | Settings, Maker Pools |
| POST | `/settings/maker-pools` | maker-pools - Create a new Resource | Settings, Maker Pools |
| GET | `/settings/maker-pools/{id}` | maker-pools - Retrieve a single Resource's settings | Settings, Maker Pools |
| PATCH | `/settings/maker-pools/{id}` | maker-pools - Modify an existing Resource | Settings, Maker Pools |
| PUT | `/settings/maker-pools/{id}` | maker-pools - Replace an existing Resource | Settings, Maker Pools |
| DELETE | `/settings/maker-pools/{id}` | maker-pools - Delete a Resource | Settings, Maker Pools |
| GET | `/settings/maker-stream-rules` | maker-stream-rules - Retrieve all Resource settings as an array | Settings, Maker Stream Rules |
| POST | `/settings/maker-stream-rules` | maker-stream-rules - Create a new Resource | Settings, Maker Stream Rules |
| GET | `/settings/maker-stream-rules/{id}` | maker-stream-rules - Retrieve a single Resource's settings | Settings, Maker Stream Rules |
| PATCH | `/settings/maker-stream-rules/{id}` | maker-stream-rules - Modify an existing Resource | Settings, Maker Stream Rules |
| PUT | `/settings/maker-stream-rules/{id}` | maker-stream-rules - Replace an existing Resource | Settings, Maker Stream Rules |
| DELETE | `/settings/maker-stream-rules/{id}` | maker-stream-rules - Delete a Resource | Settings, Maker Stream Rules |
| GET | `/settings/margin-account-profile` | margin-account-profile - Retrieve all Resource settings as an array | Settings, Margin Accounts - Account Profiles |
| POST | `/settings/margin-account-profile` | margin-account-profile - Create a new Resource | Settings, Margin Accounts - Account Profiles |
| GET | `/settings/margin-account-profile/{id}` | margin-account-profile - Retrieve a single Resource's settings | Settings, Margin Accounts - Account Profiles |
| PATCH | `/settings/margin-account-profile/{id}` | margin-account-profile - Modify an existing Resource | Settings, Margin Accounts - Account Profiles |
| PUT | `/settings/margin-account-profile/{id}` | margin-account-profile - Replace an existing Resource | Settings, Margin Accounts - Account Profiles |
| DELETE | `/settings/margin-account-profile/{id}` | margin-account-profile - Delete a Resource | Settings, Margin Accounts - Account Profiles |
| GET | `/settings/margin-benchmark-rate` | margin-benchmark-rate - Retrieve all Resource settings as an array | Settings, Margin Accounts - Benchmark Rates |
| POST | `/settings/margin-benchmark-rate` | margin-benchmark-rate - Create a new Resource | Settings, Margin Accounts - Benchmark Rates |
| GET | `/settings/margin-benchmark-rate/{currency}` | margin-benchmark-rate - Retrieve a single Resource's settings | Settings, Margin Accounts - Benchmark Rates |
| PATCH | `/settings/margin-benchmark-rate/{currency}` | margin-benchmark-rate - Modify an existing Resource | Settings, Margin Accounts - Benchmark Rates |
| PUT | `/settings/margin-benchmark-rate/{currency}` | margin-benchmark-rate - Replace an existing Resource | Settings, Margin Accounts - Benchmark Rates |
| DELETE | `/settings/margin-benchmark-rate/{currency}` | margin-benchmark-rate - Delete a Resource | Settings, Margin Accounts - Benchmark Rates |
| GET | `/settings/margin-commission-profile` | margin-commission-profile - Retrieve all Resource settings as an array | Settings, Margin Accounts - Commission Profiles |
| POST | `/settings/margin-commission-profile` | margin-commission-profile - Create a new Resource | Settings, Margin Accounts - Commission Profiles |
| GET | `/settings/margin-commission-profile/{id}` | margin-commission-profile - Retrieve a single Resource's settings | Settings, Margin Accounts - Commission Profiles |
| PATCH | `/settings/margin-commission-profile/{id}` | margin-commission-profile - Modify an existing Resource | Settings, Margin Accounts - Commission Profiles |
| PUT | `/settings/margin-commission-profile/{id}` | margin-commission-profile - Replace an existing Resource | Settings, Margin Accounts - Commission Profiles |
| DELETE | `/settings/margin-commission-profile/{id}` | margin-commission-profile - Delete a Resource | Settings, Margin Accounts - Commission Profiles |
| GET | `/settings/margin-conversion-rate-profile` | margin-conversion-rate-profile - Retrieve all Resource settings as an array | Settings, Margin Accounts - Conversion Rate Profiles |
| POST | `/settings/margin-conversion-rate-profile` | margin-conversion-rate-profile - Create a new Resource | Settings, Margin Accounts - Conversion Rate Profiles |
| GET | `/settings/margin-conversion-rate-profile/{id}` | margin-conversion-rate-profile - Retrieve a single Resource's settings | Settings, Margin Accounts - Conversion Rate Profiles |
| PATCH | `/settings/margin-conversion-rate-profile/{id}` | margin-conversion-rate-profile - Modify an existing Resource | Settings, Margin Accounts - Conversion Rate Profiles |
| PUT | `/settings/margin-conversion-rate-profile/{id}` | margin-conversion-rate-profile - Replace an existing Resource | Settings, Margin Accounts - Conversion Rate Profiles |
| DELETE | `/settings/margin-conversion-rate-profile/{id}` | margin-conversion-rate-profile - Delete a Resource | Settings, Margin Accounts - Conversion Rate Profiles |
| GET | `/settings/margin-entity-account` | margin-entity-account - Retrieve all Resource settings as an array | Settings, Margin Accounts - Entity Accounts |
| POST | `/settings/margin-entity-account` | margin-entity-account - Create a new Resource | Settings, Margin Accounts - Entity Accounts |
| GET | `/settings/margin-entity-account/{id}` | margin-entity-account - Retrieve a single Resource's settings | Settings, Margin Accounts - Entity Accounts |
| PATCH | `/settings/margin-entity-account/{id}` | margin-entity-account - Modify an existing Resource | Settings, Margin Accounts - Entity Accounts |
| PUT | `/settings/margin-entity-account/{id}` | margin-entity-account - Replace an existing Resource | Settings, Margin Accounts - Entity Accounts |
| DELETE | `/settings/margin-entity-account/{id}` | margin-entity-account - Delete a Resource | Settings, Margin Accounts - Entity Accounts |
| GET | `/settings/margin-profile` | margin-profile - Retrieve all Resource settings as an array | Settings, Margin Accounts - Margin Profiles |
| POST | `/settings/margin-profile` | margin-profile - Create a new Resource | Settings, Margin Accounts - Margin Profiles |
| GET | `/settings/margin-profile/{id}` | margin-profile - Retrieve a single Resource's settings | Settings, Margin Accounts - Margin Profiles |
| PATCH | `/settings/margin-profile/{id}` | margin-profile - Modify an existing Resource | Settings, Margin Accounts - Margin Profiles |
| PUT | `/settings/margin-profile/{id}` | margin-profile - Replace an existing Resource | Settings, Margin Accounts - Margin Profiles |
| DELETE | `/settings/margin-profile/{id}` | margin-profile - Delete a Resource | Settings, Margin Accounts - Margin Profiles |
| GET | `/settings/margin-risk-profile` | margin-risk-profile - Retrieve all Resource settings as an array | Settings, Margin Accounts - Risk Profiles |
| POST | `/settings/margin-risk-profile` | margin-risk-profile - Create a new Resource | Settings, Margin Accounts - Risk Profiles |
| GET | `/settings/margin-risk-profile/{id}` | margin-risk-profile - Retrieve a single Resource's settings | Settings, Margin Accounts - Risk Profiles |
| PATCH | `/settings/margin-risk-profile/{id}` | margin-risk-profile - Modify an existing Resource | Settings, Margin Accounts - Risk Profiles |
| PUT | `/settings/margin-risk-profile/{id}` | margin-risk-profile - Replace an existing Resource | Settings, Margin Accounts - Risk Profiles |
| DELETE | `/settings/margin-risk-profile/{id}` | margin-risk-profile - Delete a Resource | Settings, Margin Accounts - Risk Profiles |
| GET | `/settings/margin-swaps-profile` | margin-swaps-profile - Retrieve all Resource settings as an array | Settings, Margin Accounts - Swaps Profiles |
| POST | `/settings/margin-swaps-profile` | margin-swaps-profile - Create a new Resource | Settings, Margin Accounts - Swaps Profiles |
| GET | `/settings/margin-swaps-profile/{id}` | margin-swaps-profile - Retrieve a single Resource's settings | Settings, Margin Accounts - Swaps Profiles |
| PATCH | `/settings/margin-swaps-profile/{id}` | margin-swaps-profile - Modify an existing Resource | Settings, Margin Accounts - Swaps Profiles |
| PUT | `/settings/margin-swaps-profile/{id}` | margin-swaps-profile - Replace an existing Resource | Settings, Margin Accounts - Swaps Profiles |
| DELETE | `/settings/margin-swaps-profile/{id}` | margin-swaps-profile - Delete a Resource | Settings, Margin Accounts - Swaps Profiles |
| GET | `/settings/margin-taker-login-account` | margin-taker-login-account - Retrieve all Resource settings as an array | Settings, Margin Accounts - Taker Login Accounts |
| POST | `/settings/margin-taker-login-account` | margin-taker-login-account - Create a new Resource | Settings, Margin Accounts - Taker Login Accounts |
| GET | `/settings/margin-taker-login-account/{id}` | margin-taker-login-account - Retrieve a single Resource's settings | Settings, Margin Accounts - Taker Login Accounts |
| PATCH | `/settings/margin-taker-login-account/{id}` | margin-taker-login-account - Modify an existing Resource | Settings, Margin Accounts - Taker Login Accounts |
| PUT | `/settings/margin-taker-login-account/{id}` | margin-taker-login-account - Replace an existing Resource | Settings, Margin Accounts - Taker Login Accounts |
| DELETE | `/settings/margin-taker-login-account/{id}` | margin-taker-login-account - Delete a Resource | Settings, Margin Accounts - Taker Login Accounts |
| GET | `/settings/marginplus-account` | marginplus-account - Retrieve all Resource settings as an array | Settings, MarginPlus Accounts |
| POST | `/settings/marginplus-account` | marginplus-account - Create a new Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-account-group` | marginplus-account-group - Retrieve all Resource settings as an array | Settings, MarginPlus Accounts |
| POST | `/settings/marginplus-account-group` | marginplus-account-group - Create a new Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-account-group/{id}` | marginplus-account-group - Retrieve a single Resource's settings | Settings, MarginPlus Accounts |
| PATCH | `/settings/marginplus-account-group/{id}` | marginplus-account-group - Modify an existing Resource | Settings, MarginPlus Accounts |
| PUT | `/settings/marginplus-account-group/{id}` | marginplus-account-group - Replace an existing Resource | Settings, MarginPlus Accounts |
| DELETE | `/settings/marginplus-account-group/{id}` | marginplus-account-group - Delete a Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-account/{id}` | marginplus-account - Retrieve a single Resource's settings | Settings, MarginPlus Accounts |
| PATCH | `/settings/marginplus-account/{id}` | marginplus-account - Modify an existing Resource | Settings, MarginPlus Accounts |
| PUT | `/settings/marginplus-account/{id}` | marginplus-account - Replace an existing Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-margin-profile` | marginplus-margin-profile - Retrieve all Resource settings as an array | Settings, MarginPlus Accounts |
| POST | `/settings/marginplus-margin-profile` | marginplus-margin-profile - Create a new Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-margin-profile/{id}` | marginplus-margin-profile - Retrieve a single Resource's settings | Settings, MarginPlus Accounts |
| PATCH | `/settings/marginplus-margin-profile/{id}` | marginplus-margin-profile - Modify an existing Resource | Settings, MarginPlus Accounts |
| PUT | `/settings/marginplus-margin-profile/{id}` | marginplus-margin-profile - Replace an existing Resource | Settings, MarginPlus Accounts |
| DELETE | `/settings/marginplus-margin-profile/{id}` | marginplus-margin-profile - Delete a Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-spread-group-profile` | marginplus-spread-group-profile - Retrieve all Resource settings as an array | Settings, MarginPlus Accounts |
| POST | `/settings/marginplus-spread-group-profile` | marginplus-spread-group-profile - Create a new Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-spread-group-profile/{id}` | marginplus-spread-group-profile - Retrieve a single Resource's settings | Settings, MarginPlus Accounts |
| PATCH | `/settings/marginplus-spread-group-profile/{id}` | marginplus-spread-group-profile - Modify an existing Resource | Settings, MarginPlus Accounts |
| PUT | `/settings/marginplus-spread-group-profile/{id}` | marginplus-spread-group-profile - Replace an existing Resource | Settings, MarginPlus Accounts |
| DELETE | `/settings/marginplus-spread-group-profile/{id}` | marginplus-spread-group-profile - Delete a Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-swaps-profile` | marginplus-swaps-profile - Retrieve all Resource settings as an array | Settings, MarginPlus Accounts |
| POST | `/settings/marginplus-swaps-profile` | marginplus-swaps-profile - Create a new Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-swaps-profile/{id}` | marginplus-swaps-profile - Retrieve a single Resource's settings | Settings, MarginPlus Accounts |
| PATCH | `/settings/marginplus-swaps-profile/{id}` | marginplus-swaps-profile - Modify an existing Resource | Settings, MarginPlus Accounts |
| PUT | `/settings/marginplus-swaps-profile/{id}` | marginplus-swaps-profile - Replace an existing Resource | Settings, MarginPlus Accounts |
| DELETE | `/settings/marginplus-swaps-profile/{id}` | marginplus-swaps-profile - Delete a Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-symbol-permission-profile` | marginplus-symbol-permission-profile - Retrieve all Resource settings as an array | Settings, MarginPlus Accounts |
| POST | `/settings/marginplus-symbol-permission-profile` | marginplus-symbol-permission-profile - Create a new Resource | Settings, MarginPlus Accounts |
| GET | `/settings/marginplus-symbol-permission-profile/{id}` | marginplus-symbol-permission-profile - Retrieve a single Resource's settings | Settings, MarginPlus Accounts |
| PATCH | `/settings/marginplus-symbol-permission-profile/{id}` | marginplus-symbol-permission-profile - Modify an existing Resource | Settings, MarginPlus Accounts |
| PUT | `/settings/marginplus-symbol-permission-profile/{id}` | marginplus-symbol-permission-profile - Replace an existing Resource | Settings, MarginPlus Accounts |
| DELETE | `/settings/marginplus-symbol-permission-profile/{id}` | marginplus-symbol-permission-profile - Delete a Resource | Settings, MarginPlus Accounts |
| GET | `/settings/order-routing-mapping` | order-routing-mapping - Retrieve all Resource settings as an array | Settings, Order Routing Mappings |
| POST | `/settings/order-routing-mapping` | order-routing-mapping - Create a new Resource | Settings, Order Routing Mappings |
| GET | `/settings/order-routing-mapping/profiles` | order-routing-mapping/profiles - Retrieve all Resource settings as an array | Settings, Order Routing Mappings - Profiles |
| POST | `/settings/order-routing-mapping/profiles` | order-routing-mapping/profiles - Create a new Resource | Settings, Order Routing Mappings - Profiles |
| GET | `/settings/order-routing-mapping/profiles/{id}` | order-routing-mapping/profiles - Retrieve a single Resource's settings | Settings, Order Routing Mappings - Profiles |
| PATCH | `/settings/order-routing-mapping/profiles/{id}` | order-routing-mapping/profiles - Modify an existing Resource | Settings, Order Routing Mappings - Profiles |
| PUT | `/settings/order-routing-mapping/profiles/{id}` | order-routing-mapping/profiles - Replace an existing Resource | Settings, Order Routing Mappings - Profiles |
| DELETE | `/settings/order-routing-mapping/profiles/{id}` | order-routing-mapping/profiles - Delete a Resource | Settings, Order Routing Mappings - Profiles |
| GET | `/settings/order-routing-mapping/profiles/{profileId}/settings` | order-routing-mapping/profiles/{profileId}/settings - Retrieve all Resource settings as an array | Settings, Order Routing Mappings - Profiles |
| POST | `/settings/order-routing-mapping/profiles/{profileId}/settings` | order-routing-mapping/profiles/{profileId}/settings - Create a new Resource | Settings, Order Routing Mappings - Profiles |
| GET | `/settings/order-routing-mapping/profiles/{profileId}/settings/{id}` | order-routing-mapping/profiles/{profileId}/settings - Retrieve a single Resource's settings | Settings, Order Routing Mappings - Profiles |
| PATCH | `/settings/order-routing-mapping/profiles/{profileId}/settings/{id}` | order-routing-mapping/profiles/{profileId}/settings - Modify an existing Resource | Settings, Order Routing Mappings - Profiles |
| PUT | `/settings/order-routing-mapping/profiles/{profileId}/settings/{id}` | order-routing-mapping/profiles/{profileId}/settings - Replace an existing Resource | Settings, Order Routing Mappings - Profiles |
| DELETE | `/settings/order-routing-mapping/profiles/{profileId}/settings/{id}` | order-routing-mapping/profiles/{profileId}/settings - Delete a Resource | Settings, Order Routing Mappings - Profiles |
| GET | `/settings/order-routing-mapping/{id}` | order-routing-mapping - Retrieve a single Resource's settings | Settings, Order Routing Mappings |
| PATCH | `/settings/order-routing-mapping/{id}` | order-routing-mapping - Modify an existing Resource | Settings, Order Routing Mappings |
| PUT | `/settings/order-routing-mapping/{id}` | order-routing-mapping - Replace an existing Resource | Settings, Order Routing Mappings |
| DELETE | `/settings/order-routing-mapping/{id}` | order-routing-mapping - Delete a Resource | Settings, Order Routing Mappings |
| GET | `/settings/order-routing-profile` | order-routing-profile - Retrieve all Resource settings as an array | Settings, Order Routing Profiles |
| POST | `/settings/order-routing-profile` | order-routing-profile - Create a new Resource | Settings, Order Routing Profiles |
| GET | `/settings/order-routing-profile/{id}` | order-routing-profile - Retrieve a single Resource's settings | Settings, Order Routing Profiles |
| PATCH | `/settings/order-routing-profile/{id}` | order-routing-profile - Modify an existing Resource | Settings, Order Routing Profiles |
| PUT | `/settings/order-routing-profile/{id}` | order-routing-profile - Replace an existing Resource | Settings, Order Routing Profiles |
| DELETE | `/settings/order-routing-profile/{id}` | order-routing-profile - Delete a Resource | Settings, Order Routing Profiles |
| GET | `/settings/permission-groups` | permission-groups - Retrieve all Resource settings as an array | Settings, User Permission Groups |
| POST | `/settings/permission-groups` | permission-groups - Create a new Resource | Settings, User Permission Groups |
| GET | `/settings/permission-groups/{id}` | permission-groups - Retrieve a single Resource's settings | Settings, User Permission Groups |
| PATCH | `/settings/permission-groups/{id}` | permission-groups - Modify an existing Resource | Settings, User Permission Groups |
| PUT | `/settings/permission-groups/{id}` | permission-groups - Replace an existing Resource | Settings, User Permission Groups |
| DELETE | `/settings/permission-groups/{id}` | permission-groups - Delete a Resource | Settings, User Permission Groups |
| GET | `/settings/portfolio` | portfolio - Retrieve all Resource settings as an array | Settings, Portfolio |
| POST | `/settings/portfolio` | portfolio - Create a new Resource | Settings, Portfolio |
| GET | `/settings/portfolio/{id}` | portfolio - Retrieve a single Resource's settings | Settings, Portfolio |
| PATCH | `/settings/portfolio/{id}` | portfolio - Modify an existing Resource | Settings, Portfolio |
| PUT | `/settings/portfolio/{id}` | portfolio - Replace an existing Resource | Settings, Portfolio |
| DELETE | `/settings/portfolio/{id}` | portfolio - Delete a Resource | Settings, Portfolio |
| GET | `/settings/price-channel-rule` | price-channel-rule - Retrieve all Resource settings as an array | Settings, Price Channel Rules - Default Profile |
| POST | `/settings/price-channel-rule` | price-channel-rule - Create a new Resource | Settings, Price Channel Rules - Default Profile |
| GET | `/settings/price-channel-rule/profiles` | price-channel-rule/profiles - Retrieve all Resource settings as an array | Settings, Price Channel Rules - Profiles |
| POST | `/settings/price-channel-rule/profiles` | price-channel-rule/profiles - Create a new Resource | Settings, Price Channel Rules - Profiles |
| GET | `/settings/price-channel-rule/profiles/{id}` | price-channel-rule/profiles - Retrieve a single Resource's settings | Settings, Price Channel Rules - Profiles |
| PATCH | `/settings/price-channel-rule/profiles/{id}` | price-channel-rule/profiles - Modify an existing Resource | Settings, Price Channel Rules - Profiles |
| PUT | `/settings/price-channel-rule/profiles/{id}` | price-channel-rule/profiles - Replace an existing Resource | Settings, Price Channel Rules - Profiles |
| DELETE | `/settings/price-channel-rule/profiles/{id}` | price-channel-rule/profiles - Delete a Resource | Settings, Price Channel Rules - Profiles |
| GET | `/settings/price-channel-rule/profiles/{profileId}/settings` | price-channel-rule/profiles/{profileId}/settings - Retrieve all Resource settings as an array | Settings, Price Channel Rules - Profiles |
| POST | `/settings/price-channel-rule/profiles/{profileId}/settings` | price-channel-rule/profiles/{profileId}/settings - Create a new Resource | Settings, Price Channel Rules - Profiles |
| GET | `/settings/price-channel-rule/profiles/{profileId}/settings/{id}` | price-channel-rule/profiles/{profileId}/settings - Retrieve a single Resource's settings | Settings, Price Channel Rules - Profiles |
| PATCH | `/settings/price-channel-rule/profiles/{profileId}/settings/{id}` | price-channel-rule/profiles/{profileId}/settings - Modify an existing Resource | Settings, Price Channel Rules - Profiles |
| PUT | `/settings/price-channel-rule/profiles/{profileId}/settings/{id}` | price-channel-rule/profiles/{profileId}/settings - Replace an existing Resource | Settings, Price Channel Rules - Profiles |
| DELETE | `/settings/price-channel-rule/profiles/{profileId}/settings/{id}` | price-channel-rule/profiles/{profileId}/settings - Delete a Resource | Settings, Price Channel Rules - Profiles |
| GET | `/settings/price-channel-rule/{id}` | price-channel-rule - Retrieve a single Resource's settings | Settings, Price Channel Rules - Default Profile |
| PATCH | `/settings/price-channel-rule/{id}` | price-channel-rule - Modify an existing Resource | Settings, Price Channel Rules - Default Profile |
| PUT | `/settings/price-channel-rule/{id}` | price-channel-rule - Replace an existing Resource | Settings, Price Channel Rules - Default Profile |
| DELETE | `/settings/price-channel-rule/{id}` | price-channel-rule - Delete a Resource | Settings, Price Channel Rules - Default Profile |
| GET | `/settings/skew-profile` | skew-profile - Retrieve all Resource settings as an array | Settings, Skew Profile |
| POST | `/settings/skew-profile` | skew-profile - Create a new Resource | Settings, Skew Profile |
| GET | `/settings/skew-profile/{id}` | skew-profile - Retrieve a single Resource's settings | Settings, Skew Profile |
| PATCH | `/settings/skew-profile/{id}` | skew-profile - Modify an existing Resource | Settings, Skew Profile |
| PUT | `/settings/skew-profile/{id}` | skew-profile - Replace an existing Resource | Settings, Skew Profile |
| DELETE | `/settings/skew-profile/{id}` | skew-profile - Delete a Resource | Settings, Skew Profile |
| GET | `/settings/skew-profile/{profileId}/rules` | skew-profile/{profileId}/rules - Retrieve all Resource settings as an array | Settings, Skew Profile |
| POST | `/settings/skew-profile/{profileId}/rules` | skew-profile/{profileId}/rules - Create a new Resource | Settings, Skew Profile |
| GET | `/settings/skew-profile/{profileId}/rules/{id}` | skew-profile/{profileId}/rules - Retrieve a single Resource's settings | Settings, Skew Profile |
| PATCH | `/settings/skew-profile/{profileId}/rules/{id}` | skew-profile/{profileId}/rules - Modify an existing Resource | Settings, Skew Profile |
| PUT | `/settings/skew-profile/{profileId}/rules/{id}` | skew-profile/{profileId}/rules - Replace an existing Resource | Settings, Skew Profile |
| DELETE | `/settings/skew-profile/{profileId}/rules/{id}` | skew-profile/{profileId}/rules - Delete a Resource | Settings, Skew Profile |
| GET | `/settings/symbol-display-settings` | symbol-display-settings - Retrieve all Resource settings as an array | Settings, Symbol Display Setting |
| POST | `/settings/symbol-display-settings` | symbol-display-settings - Create a new Resource | Settings, Symbol Display Setting |
| GET | `/settings/symbol-display-settings/{id}` | symbol-display-settings - Retrieve a single Resource's settings | Settings, Symbol Display Setting |
| PATCH | `/settings/symbol-display-settings/{id}` | symbol-display-settings - Modify an existing Resource | Settings, Symbol Display Setting |
| PUT | `/settings/symbol-display-settings/{id}` | symbol-display-settings - Replace an existing Resource | Settings, Symbol Display Setting |
| DELETE | `/settings/symbol-display-settings/{id}` | symbol-display-settings - Delete a Resource | Settings, Symbol Display Setting |
| GET | `/settings/systematic-hedge-trade-profile` | systematic-hedge-trade-profile - Retrieve all Resource settings as an array | Settings, Systematic Hedge |
| POST | `/settings/systematic-hedge-trade-profile` | systematic-hedge-trade-profile - Create a new Resource | Settings, Systematic Hedge |
| GET | `/settings/systematic-hedge-trade-profile/{id}` | systematic-hedge-trade-profile - Retrieve a single Resource's settings | Settings, Systematic Hedge |
| PATCH | `/settings/systematic-hedge-trade-profile/{id}` | systematic-hedge-trade-profile - Modify an existing Resource | Settings, Systematic Hedge |
| PUT | `/settings/systematic-hedge-trade-profile/{id}` | systematic-hedge-trade-profile - Replace an existing Resource | Settings, Systematic Hedge |
| DELETE | `/settings/systematic-hedge-trade-profile/{id}` | systematic-hedge-trade-profile - Delete a Resource | Settings, Systematic Hedge |
| GET | `/settings/systematic-hedging-profile` | systematic-hedging-profile - Retrieve all Resource settings as an array | Settings, Systematic Hedge |
| POST | `/settings/systematic-hedging-profile` | systematic-hedging-profile - Create a new Resource | Settings, Systematic Hedge |
| GET | `/settings/systematic-hedging-profile/{id}` | systematic-hedging-profile - Retrieve a single Resource's settings | Settings, Systematic Hedge |
| PATCH | `/settings/systematic-hedging-profile/{id}` | systematic-hedging-profile - Modify an existing Resource | Settings, Systematic Hedge |
| PUT | `/settings/systematic-hedging-profile/{id}` | systematic-hedging-profile - Replace an existing Resource | Settings, Systematic Hedge |
| DELETE | `/settings/systematic-hedging-profile/{id}` | systematic-hedging-profile - Delete a Resource | Settings, Systematic Hedge |
| GET | `/settings/systematic-hedging-profile/{profileId}/buckets` | systematic-hedging-profile/{profileId}/buckets - Retrieve all Resource settings as an array | Settings, Systematic Hedge |
| POST | `/settings/systematic-hedging-profile/{profileId}/buckets` | systematic-hedging-profile/{profileId}/buckets - Create a new Resource | Settings, Systematic Hedge |
| GET | `/settings/systematic-hedging-profile/{profileId}/buckets/{id}` | systematic-hedging-profile/{profileId}/buckets - Retrieve a single Resource's settings | Settings, Systematic Hedge |
| PATCH | `/settings/systematic-hedging-profile/{profileId}/buckets/{id}` | systematic-hedging-profile/{profileId}/buckets - Modify an existing Resource | Settings, Systematic Hedge |
| PUT | `/settings/systematic-hedging-profile/{profileId}/buckets/{id}` | systematic-hedging-profile/{profileId}/buckets - Replace an existing Resource | Settings, Systematic Hedge |
| DELETE | `/settings/systematic-hedging-profile/{profileId}/buckets/{id}` | systematic-hedging-profile/{profileId}/buckets - Delete a Resource | Settings, Systematic Hedge |
| GET | `/symbol-exposure` | Retrieve exposure details for all symbols with exposure | General, Risk Management |
| GET | `/systematic-hedge-portfolio` | Get all Systematic Hedge Portfolios | General, Systematic Hedge Control |
| GET | `/systematic-hedge-portfolio/{id}/buckets` | Get all Systematic Hedge Buckets for a given portfolio | General, Systematic Hedge Control |
| PATCH | `/systematic-hedge-portfolio/{portfolioId}/all-buckets` | Modify all buckets in a specific portfolio with the same update operation | General, Systematic Hedge Control |
| PATCH | `/systematic-hedge-portfolio/{portfolioId}/buckets/{bucketId}` | Modify an systematic hedge bucket | General, Systematic Hedge Control |
| GET | `/taker` | Get all Takers | General, Hub |
| GET | `/taker/{id}/taker-symbols` | Get Taker Symbols | General, Taker |
| GET | `/user-settings` | Retrieve all user settings | General, Admin |
| PUT | `/user-settings` | Set user settings | General, Admin |
| GET | `/marginplus-account/{id}` | Retrieve a single MarginPlus Account | General, MarginPlus Account |
| GET | `/marginplus-account` | Retrieve MarginPlus Accounts | General, MarginPlus Account |
| GET | `/marginplus-account/{id}/state` | Retrieve the dynamic state of a Margin Plus account that is affected by pricing changes. | General, MarginPlus Account |
| GET | `/marginplus-account/{id}/orders` | Retrieve MarginPlus Orders | General, MarginPlus Account |
| GET | `/marginplus-account/{id}/positions` | Retrieve MarginPlus Positions | General, MarginPlus Account |
| GET | `/marginplus-account/statement` | Generate MarginPlus Account Statement | General, MarginPlus Account |
| GET | `/marginplus-account/events` | Retrieve MarginPlus Account Events | General, MarginPlus Account |
| PUT | `/marginplus-account-admin/user/{id}/password` | Set MarginPlus Account Password | General, MarginPlus Admin |
| PUT | `/marginplus-account-admin/user/{id}/set_email_address` | Set MarginPlus Account Email Address | General, MarginPlus Admin |
| DELETE | `/marginplus-account-admin/user/{id}/mfa_methods` | Delete MarginPlus Account MFA Methods | General, MarginPlus Admin |
| POST | `/marginplus-account-admin/user` | Create a new MarginPlus user account | General, MarginPlus Admin |
| GET | `/marginplus-account-admin/user` | Search for a MarginPlus user account by email address | General, MarginPlus Admin |
| DELETE | `/marginplus-account-admin/user/{id}` | Delete a MarginPlus user account | General, MarginPlus Admin |
| GET | `/marginplus-account-admin/user/{id}` | Get MarginPlus user account by user id | General, MarginPlus Admin |
| POST | `/auth/password/change` | Change the current user's password. Requires a valid bearer token and the user's current password. | General, Authentication |