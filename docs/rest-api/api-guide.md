# oneZero REST API 10.18.0-v1.39

# REST API

### Confidential and Propriety

All information contained in this document is proprietary information of oneZero Financial Systems LLC and should only be distributed, 
shared or otherwise made available to customers and partners of oneZero Financial Systems under an existing NDA.


## Introduction
#### Purpose
The purpose of this document is to outline the rules of engagement for interfacing with oneZero Financial Systems via a Restful API (Rest API) 
protocol in order to query settings, real-time data and to enact administrative functions.

#### Functionality

The oneZero Rest API is designed on a stateless Request/Response paradigm initiated over TCP with oneZero's software acting as the server side 
of the REST API query. Authentication is handled via the OAuth 2.0 protocol.

It is important to note that oneZero's Rest API does not natively support SSL. If the Restful API is to be queried over an unprotected network 
(not within a LAN), it is critical that an SSL wrapper such as STUNNEL be used to encrypt the traffic.

#### System Overview
![alt text](https://s3.us-east-2.amazonaws.com/oz-logo/SystemOverview.png "System Overview")

#### References
More information on oneZero Financial Systems, LLC and oneZero Financial Systems technology can be found at our website: www.onezero.com

Documentation and standards for OAuth 2.0 Resource Owner Password Credentials can be found here: https://tools.ietf.org/html/rfc6749#section-4.3.

More details on the high level standards that dictate Rest APIs can be found here: https://en.wikipedia.org/wiki/Representational_state_transfer

***

## Authentication

The REST API uses a standard OAuth 2.0 Resource Owner Password Credentials authentication system to provide Access Tokens than can be used for 
REST API calls, see https://tools.ietf.org/html/rfc6749#section-4.3.

This system involves making a REST request to the Hub to acquire an Access Token, and then using that token for subsequent calls to the Hub REST API.

#### Configuring a REST user account

It is highly recommended that a REST specific user account be configured on the Hub as per below. This will allow the REST account to have a 
very strong password (long random string) and also account permissions limited to only the subset of functionality required by the external REST end point. 
A REST specific user and group can be configured for REST access using the standard Hub Web UI Admin page.
1.	Create a user for the REST account. The account should have a long random string password because it will never need to be typed in manually and instead 
	will be stored by the external REST end point.
2.	Create a group for the REST account. The group must have the "REST Access" permission enabled. All other permissions should be limited to only what is 
    needed by the external REST end point.
3.	Add the REST user to the REST group. If REST access to the Hub Settings is required, then the REST user will also need to be added to the WebAdmin group.
Once the REST user and group have been configured they can be used to acquire an Access Token for access to the REST API.

#### Acquiring an Access Token

An Access Token can be accessed by using the /api/token endpoint described in more detail in the below section (ADD REFERENCE).

|Request Type|Access Token|
|------------|------------|
|Method|POST|
|URL|https://< Hub Web Server >/api/token
|Content-Type| application/x-www-form-urlencoded|
|Form Parameters| grant_type = password <br>username = < REST account username ><br> password = < REST account password ><br> rest_version = < REST version implemented (Hub 6.3.0 onwards) >|

*Curl Example*
```
curl https://localhost:44300/api/token
	-d grant_type=password
	-d username=myRESTUserName
	-d password=myRESTPassword
	-d rest_version=RESTVersion (Hub 6.3.0 onwards)

Request body Example -  For REST Clients that require x-www-form-urlencoded parameters to be manually specified in the request body

Sample Request: grant_type=password&username=myRESTUserName&password=myRESTPassword&rest_version=1.00
```

|Response Type|Access Token Response|
|-------------|----------------------|
|access_token|The authentication token to use for subsequent calls to the REST API.|
|token_type|Will always be "bearer"|
|expires_in|The lifetime of the token in seconds. After this time the token will automatically expire and a new one must be requested.|

*Example Response*
```
{
	"access_token":"fZDl-pWrJbVXLqhQ62UsKOzJBDfCC4hdp_e2aJt5tzgkQENkyE9J4pYQ9",
	"token_type":"bearer",
	"expires_in":86399
}
```

### REST API Versioning (From Hub Version 6.3.0 onwards)

REST API versioning has been introduced to the Hub as of Hub version 6.3.0 to ensure breaking changes and updates to endpoints are adequately highlighted to interface developers. 
The initial REST version is 1.00 and a REST version parameter must be included as part of the Access Token request. Each endpoint will have a minimum REST version that it works with.

The REST version will be incremented as part of a Hub release under the following conditions:
1. A breaking change has been made to a REST endpoint, such as a structural change to request parameters or renaming an endpoint.
2. New endpoints are added.

Under these circumstances the REST version will be incremented to a new version i.e. 1.00 to 1.01.  If an endpoint has changes made to it as part of a Hub release it will be 
assigned the new REST version and if an interface attempts to call the endpoint with an older token, then the endpoint will return an error specifying that the minimum REST 
version has not been met, along with the changes that have been made to that endpoint. 

Every effort is made to keep endpoints backwards compatible between each REST version, hence in most cases a client application should only need to update its requested REST API version if it needs access to new endpoints. However in the event that a breaking change is introduced to a specific endpoint, client applications will receive a detailed error message if they attempt to access that endpoint using an older requested REST version number.

#### REST API Version Increment - New Endpoint Example

If an interface has been written against REST API version 1.00 with the following endpoints:
* GET /api/rest/margin-accounts (1.00)
* GET /api/rest/risk-trade/order (1.00)

And a new endpoint is added, the REST API version will be incremented to 1.01.  The existing interface will continue working as before with a 1.00 Access Token due to 
no breaking changes on the existing endpoints.
* GET /api/rest/margin-accounts (1.00) - Still works with a 1.00 Access Token.
* GET /api/rest/risk-trade/order (1.00) - Still works with a 1.00 Access Token.
* GET /api/rest/new-endpoint (1.01) - Requires a 1.01 Access Token to interface with.

#### REST API Version Increment - Updated Endpoint Example

If an interface has been written against REST API version 1.00 with the following endpoints:
* GET /api/rest/margin-accounts (1.00) 
* GET /api/rest/risk-trade/order (1.00)

And one of those endpoints has a breaking change, the REST API version will be incremented to 1.01.  If a 1.00 Access Token attempts to use one of the updated endpoints,
then a error message will be returned.
* GET /api/rest/margin-accounts (1.00) - Still works with a 1.00 Access Token.
* GET /api/rest/risk-trade/order (1.01) - Requires a 1.01 Access Token to interface with.


#### Expiration of Access Tokens
For security reasons all access tokens will expire after 24 hours. Any REST API calls that use an expired token will receive a 401 Unauthorized error.
Hence REST API clients must re-acquire an access token every 24 hours as outlined above in Acquiring an Access Token. 
The expires_in field returned with each access token can be used to create a timestamp for when to re-acquire a token, i.e. instead of just 
waiting for a 401 Unauthorized response.

#### Calling the API using an Access Token
To make calls to the REST API a valid Access Token must be included on every request. The token must be passed in each request's Authorization 
header using the standard OAuth 2.0 Bearer token format, see https://tools.ietf.org/html/rfc6750#section-2.1.

***

|Request Type|Hub REST Request with Access Token|
|------------|-------------------------------------|
|URL|https://< Hub Web Server >/api/rest/< REST RESOURCE >
|Authorization|Bearer < access_token >|

*Curl Example*
```
curl https://localhost:44300/api/rest/hub-settings/SymbolSettings
	-H "Authorization: Bearer fZDl-pWrJbVXLqhQ62UsKOzJBDfCC4hdp_e2aJt5tzgkQENkyE9J4pYQ9"

```

## CONCURRENCY
Some requests return a concurrency ETag header in the response, as documented in the response API Reference. These requests enable Optimistic 
Concurrency Control to be used on the underlying resource, which allows for the following scenarios:
1.	Conditional GET - a request that only returns data if the resource has been modified since the last request.
2.	Conditional PUT - a request that only succeeds if the resource has not been modified by another REST client.
In all scenarios, the ETag is a unique string identifier that represents a specific version of the target resource. Hence if the resource changes 
then its ETag is also guaranteed to change.

*Curl Example - GET Resource with ETAG*
```
Curl -v https://localhost:44300/api/rest/hub-settings/SymbolSettings

Response:

< HTTP/1.1 200 OK
< ETag: "t9GmyL5KBQA="
< { ...Resource JSON... }
```

#### Conditional GET
A conditional GET may be used to increase performance and reduce latency/bandwidth when polling a resource at high frequency to monitor for modifications. 
The basic steps are:
1. GET the resource and extract the ETag from the response header;
2. On the next request: GET the resource with the HTTP If-None-Match header set to the last known ETag value
   1. If the resource is unchanged, the response code will be 304 - Not Modified and the response body will be empty.
   2. If the resource has changed, the updated resource will be returned in the response body and a new ETag returned in the response headers.

*Curl Example - Conditional GET resource*
```
curl -v https://localhost:44300/api/rest/hub-settings/SymbolSettings
	-H "If-None-Match: \"t9GmyL5KBQA=\""

Response - Resource unchanged (ETag is the same)

< HTTP/1.1 304 Not Modified
< ETag: "t9GmyL5KBQA="

Response - Resource changed (ETag has also changed)

< HTTP/1.1 200 OK
< ETag: "qwJTs+JKBQA="
<
{ ...Resource JSON... }
```

#### Conditional PUT

A conditional PUT is used where multiple REST clients are potentially writing to the same resource concurrently, and allows systems to detect if one client's PUT is overwriting data from another client's PUT. For example, in the following scenario Client A's changes to the resource are lost:
1.	Client A - GET resource X
2.	Client B - GET resource X
3.	Client A - Local modify resource X
4.	Client A - PUT resource X
5.	Client B - Local modify resource X
6.	Client B - PUT resource X *<-This will overwrite the changes PUT by Client A in step 4*

In the above scenario, each REST Client can avoid overwrites by including the resources ETag in a HTTP If-Match header in their PUT requests. 
The scenario then plays out as follows:
1. Client A - GET resource X, returned ETag is "t9GmyL5KBQA="
2. Client B - GET resource X, returned ETag is "t9GmyL5KBQA="
3. Client A - Local modify resource X
4. Client A - PUT resource X, If-Match: "t9GmyL5KBQA="
   1. Resource modified, ETag is now "qwJTs+JKBQA="
5. Client B - Local modify resource X
6. Client B - PUT resource X, If-Match: "t9GmyL5KBQA="
   1. This PUT is rejected with a HTTP status of 412 - Precondition Failed
 
Depending on the specific use case, it is up to the REST client to decide exactly how it will handle a 412 - Precondition Failed error.  A general approach is to:
1.	Do another GET of the resource to get the latest content and ETag
2.	Re-apply local changes to the updated resource
3.	Attempt the PUT If-Match again.

*Curl Example - Conditional PUT resource*
```
curl -v -X PUT https://localhost:44300/api/rest/hub-settings/SymbolSettings
	-H "If-Match: \"t9GmyL5KBQA=\""
	-d "{...Resource JSON...}"

Response - Resource matches ETag.  PUT succeeds and the new ETag is returned in the response

< HTTP/1.1 200 OK
< ETag: "qwJTs+JKBQA="
<
{ ...Resource JSON... }

Response - Resource does not match ETag

< HTTP/1.1 412 Precondition Failed
```

***

## POST Idempotency

Standard HTTP POST requests are not considered idempotent, i.e. it is not safe to retry the same request multiple times. For example, a REST Client 
attempting to deposit money into a Margin Account might use the following request:

`POST /api/rest/margin-account/4987/ledger`

In the event of a network error or some other REST Client issue, it is not safe for the REST Client to retry the POST again, as this may cause the account 
deposit to occur multiple times (if the POST did succeed the first time).

*Curl Example - Idempotency-Key Header*
```
Curl -X POST https://localhost:44300/api/rest/margin-account/4987/ledger
	-H "Idempotency-Key: 1a4db0f3-c677-4dd4-a58f-4fefe954647e"
	-d "{...Resource JSON...}"
```

#### Idempotency-Key Header

To resolve the above issues the oneZero REST API requires that all POST requests include an Idempotency-Key header that uniquely identifies that specific 
POST request. If a request with a given Idempotency-Key is retried multiple times, it is guaranteed to only execute once on the sever. Each retry will receive 
the same identical response back, so in the event of network issues it is safe for the REST client to continually retry a request until it gets a response back.
The Idempotency-Key can be any arbitrary unique identifier string generated by the REST client for each POST. A given Idempotency-Key expires after 48 hours, 
at which point it is no longer safe to use.

***

## 50x Server Error Responses

The following server error response codes may be received in response to any API request.

|Server Error Code | Description |
|------------------|-------------|
|500 Internal Server Error | Indicates that the request parameters and body were all valid, but while processing the request the oneZero Hub encountered an unexpected error. The status of the request is unknown and it may have only partially completed. If the request was a critical operation (for example adding funds to an account) it is recommended that manual intervention be used to determine the status of the operation, i.e. *do not automatically retry the original request.*|
|504 Gateway Timeout | Indicates that the oneZero Hub was disconnected at the time the request was sent. The request is guaranteed to have not been processed by the Hub, and hence it is safe to retry the original request.|
 
## API Reference

Request query paths **are case sensitive**, they should be specified exactly as documented in this API Reference.

# Type Definitions

The types defined in the oneZero REST Api Specification follow the Open Api Specification (OAS) 2.0 conventions on data types and formats (<https://github.com/OAI/OpenAPI-Specification/blob/master/versions/2.0.md#data-types>).

OAS 2.0 defines a limited set of field types (e.g. string, boolean) with the optional format field being used in combinartion to further define the type.  Using the data and format types together helps to ensure that the information in the field is what the Hub is expecting.  

**Example:** Price is defined as a string type with a format type of decimal128.  This means that if the Hub does not receive the Price field as a string using decimal128 format, it will be rejected by the Hub as invalid data.  

The type and format information is available on both the Request and Response parameters for each endpoint by clicking on the field of interest within the REST API documentation, which will expand to display information about that field's expected format.

The table below defines the types used by the REST Api.

| Format (Hub Type)       | OAS 2.0 Json Type | Example                       | Notes |
|-------------------------|-------------------|-------------------------------|-------|
| decimal128    | string    | 156.789                       | Sent as strings due to the Hub internally representing them in IEEE 754-2008 128-bit Decimal Floating Point (base-10) format (<https://en.wikipedia.org/wiki/Decimal_floating_point>), which support much higher accuracy and use base-10 rounding, as would be expected in financial calculations. JSON's native 'number' types use the double-precision binary decimal floating point representation, which cannot precisely represent all values (<http://floating-point-gui.de/formats/exact/>) and exhibit unexpected rounding due to their internal binary (base-2) decimal representation. |
| filter-string | string    | regex[&lt;regular expression&gt;] OR &lt;exact string&gt; OR * | Perl-compatible regular expression to match, or exact string to match, or * to match everything |
| guid          | string    | cmBSAFVgjkCDv3_d8Kw9tw     | Randomly generated unique identifier |
| timestamp     | string    | 2016-11-20 10:55:01.289581    | SQL/MySQL format datetime string (YYYY-MM-DD HH:MM:SS.FFFfff)|
| date          | string    | 2016-11-20                    | SQL/MySQL format date string (YYYY-MM-DD)|
| int64         | integer   | -153                           |  Signed 64 bit integer |
| uint64        | integer   | 153                           | Unsigned 64 bit integer|
| int32         | integer   | -153                           |  Signed 32 bit integer |
| uint32        | integer   | 153                           |  Unsigned 32 bit integer |
| array         | array     | param[]=value                 | |
| double        | number    | 168.295                       | |
| float         | number    | 168.295                       | |
| string       | string    | string value                  | |
| boolean  | boolean   | true                          | |


# Settings Overview

## Hub Settings

Hub settings are exposed through resource collections rooted off the /api/rest/settings path. Each section of the Hub settings is represented by its own 
resource type (for example Order Routing Profiles), and has a custom path and schema. However, every resource supports the same set of operations as outlined below 
in Resource Operations.

Within a resource collection, each resource is identified by a unique identifier that allows operations to target only that resource, for example a specific Order Routing Profile. In addition, multiple operations can be batched together into a single query, see Batch Queries.

Examples of the standard set of resource operations:

|Operation |REST Settings Endpoint | Description |
-------|-------------|-------------|
|GET| /api/rest/settings/credit-group | Get all credit groups |
|GET|/api/rest/settings/credit-group/qbwfr6PyRK	| Get a specific credit group |
|POST| /api/rest/settings/credit-group | Create a new credit group.|
|PUT| /api/rest/settings/credit-group/qbwfr6PyRK | Replace an existing credit group with a new credit group |
|PATCH| /api/rest/settings/credit-group/qbwfr6PyRK | Modify fields in an existing credit group |
|DELETE| /api/rest/settings/credit-group/qbwfr6PyRK | Delete a credit group |

Additional detail:

|Operation |REST Settings Endpoint | Description |
-------|-------------|-------------|
|GET| /api/rest/settings/{ResourceType} | Retrieve all Resources in a collection |
|GET|/api/rest/settings/{ResourceType}/{ResourceId}	| Retrieve a specific Resourcep |
|POST| /api/rest/settings/{ResourceType} | Create a new Resource. <br><br> The body of a resource POST can optionally include only a partial set of fields from the resource schema, as in most cases fields will automatically be set to default values if not provided. The fields in the POST body should *not* include an Id field. <br><br>This will be automatically allocated by the Hub and returned in the Response body. As this is a POST request it requires an Idempotency-Key, see POST Idempotency.|
|PUT| /api/rest/settings/{ResourceType}/{ResourceId} | Replace an existing Resource. <br><br> A PUT can optionally include only a partial set of fields, with all other fields being set to default. Hence a PUT will entirely replace an existing resource, even if only a subset of fields is specified. Hence it is essentially short hand for a DELETE + POST, but maintaining the same resource Id. If the desire is to modify only a subset of fields (instead of replacing an entire resource), then a PATCH should be used instead. |
|PATCH| /api/rest/settings/{ResourceType}/{ResourceId} | Modify an existing Resource. <br><br> A PATCH only requires a subset of fields to be specified, all other fields in the target resource will be left unmodified. If the desire is to entirely replace the target resource and reset its fields to defaults, then a PUT should be used instead. |
|DELETE| /api/rest/settings/{ResourceType}/{ResourceId} | Delete a credit group |

#### Reordering Resources

Some resource collections, such as Trade Execution Mappings, are an ordered collection where the order of individual resources within the collection is important. 
Any resources that are part of an ordered collection will have a special "_order" field that indicates the resources order in the collection. This is a 0 based index 
field, so _order = 0 is the first resource, _order = 1 is the second resource and so on.

The order of a Resource may be controlled in a PUT, PATCH or POST query by specifying the _order field in the resource body. Other fields can also be included in the 
query as required. For example, the following request will move a Trade Execution Mapping to third in the collection, and change its Taker Id Filter:

NOTE: To reorder multiple resources in a single query, a batch query can be used and should be sent by ascending order, see Batch Queries.

*Reordering Resources Example*
```
PATCH /api/rest/settings/execution-mapping/pdpIQ9nMRSqms

Body:
{ 
	"_order": 2, 
	takerIdFilter: "*" 
}
```

#### Batch Queries
Multiple operations may be batched together into a single transactional query, such that if any operation in the batch fails, the entire query will be rolled back 
and no changes made. Batching multiple operations like this also gives better performance, as it only carries the overhead of a single REST query instead of needing 
a query per operation.

Batch queries are done by using a single POST query, with each sub query contained as an array element in the query body. 

As this is a POST request it requires an Idempotency-Key, see POST Idempotency. An Idempotency-Key only needs to be set on the top level POST request, any 
sub queries within the batch that use POST will just inherit the top level Idempotency-Key.

When sending batch queries that include reordering of resources, it is recommended to send the order changes in ascending order. Operations are processed 
within the batch message in a sequential order, as a result sending reorder operations in a non-ascending order may result in a final order that does not 
match the individual batch components _order tags.

*Batch Queries Schema*
```
POST /api/rest/settings

Request Body:
[
	<Sub Query #1>
	{
		"method": <REST method for the sub query, e.g GET, POST, PUT etc>,
		"relativeUrl": <The URL of the subquery relative to "/api/rest/settings", e.g "credit-group">,
		"headers": <Optional - HTTP request headers for the sub query> {
			<Header Tag> : <Header Value>,
			...
		},
		"value": <Required for POST/PUT/PATCH, The request body value for the query>
	},
	<Sub Query #2>
	{
		...
	},
	...
]

Response Body:
[
	<Response for Sub Query #1>
	{
		"code": <The HTTP response code for the sub query>,
		"headers": <HTTP response headers for the sub query> {
			<Header Tag> : <Header Value>,
			...
		},
		"body": <Response body object for the sub query>
	},
	<Response for Sub Query #2>
	{
		...
	},
	...
]
```

An example batch query is shown below. This Query will:
- Create a new Credit Group with all values at defaults
- Change the dslLimit of an existing Credit Group
- Change the percentForHedge and minHedgeOrderQuantity of an existing Order Routing Profile


*Batch Queries Request Example*
```
[
    {
        "method": "POST",
        "relativeUrl": "credit-group",
        "value": {
            "name": "Alpha"
        }
    },
    {
        "method": "PATCH",
        "relativeUrl": "credit-group/qbwfr6PyRK-GzfspOtX2Lg",
        "value": {
            "dslLimit":"1000"
        }
    },
    {
        "method": "PATCH",
        "relativeUrl": "order-routing-profile/pdpIQ9nMRSqmsJFrZCMjyg",
        "value": {
            "percentForHedge": "75",
            "minHedgeOrderQuantity": "10000"
        }
    }
]
```

#### Response Headers
Responses from the Settings API can include headers to provide additional information on the result of an API call. 

The Settings endpoints support the following HTTP response headers:

- `Etag`: The ETag HTTP response header is an identifier for a specific version of a resource. It allows caches to be more efficient, and saves bandwidth, as a web server does not need to send a full response if the content has not changed. On the other side, if the content has changed, etags are useful to help prevent simultaneous updates of a resource from overwriting each other (\"mid-air collisions\"). If the resource at a given URL changes, a new Etag value must be generated.
- `Warning`: The Warning general HTTP header contains information about possible problems with the status of the message. This information is typically used to warn about possible incorrectness introduced by the resource change.
Syntax: `Warning: <warn-code> <warn-agent> <warn-text>`

*Response Header Examples*
```
ETag: "33a64df551425fcc55e4d42a148795d9f25f89d4"
Warning: 299 - "Settings mismatch"
```

### Raw Hub Settings Endpoint
The hub-settings resource exposes all settings managed by the Hub and allows them to be retrieved, saved and also have dynamic settings applied. This is analogous to what can be done via the Settings page in the Hub Web UI.

In addition, the special hub-settings-schema resource can be queried to get a detailed list of schemas for all settings that are available via the hub-settings resource.

The hub-settings endpoint does not support partial updates to a settings file, requiring a full schema be sent for each update operation. Additionally, there is no guarantee that that schemas will be stable between hub releases.  For these reasons the preferred way to modify hub settings is via the `/api/rest/settings/` endpoints.

#### Retrieve Schemas for all Hub Settings
|Operation |REST Settings Endpoint | 
-------|-------------|
|GET| /api/rest/hub-settings-schema | 

*Response*
```
[
	{
		"id": <Unique settings identifier, e.g. SymbolSettings>,
		???rootType???: <The top level type of the settings, matches a schema.structs.name entry>,
		"schema": {
			???enums???: [
				{
					???name???: <Unique name for enumeration>,
					???fields???: [
						<List of possible values for enumeration>
					]
				},			
				???
			],
			???structs???: [
				{
					???name???: <Unique name for structure>,
					???fields???: [
						<List of fields in structure plus their metadata>
					]
				},
				???
			]
		}
	},
	???
]

```

#### Retrieve all Hub Settings
|Operation |REST Settings Endpoint | Response Headers |
-------|-------------|----------------|
|GET| /api/rest/hub-settings | `Etag` - See "Hub Settings" -> "Response Headers" |

*Response Body*
```
[
	{
		"id": <Unique settings identifier, e.g. SymbolSettings>,
		"settings": <Settings JSON>,
	},
	???
]
```

#### Retrieve a specific type of Hub Settings
|Operation |REST Settings Endpoint | Response Headers |
-------|-------------|----------------|
|GET| /api/rest/hub-settings/{SettingsID} | `Etag` - See "Hub Settings" -> "Response Headers" | 

*Response Body*
```
{
	"id": <Settings ID>,
	"settings": <Settings JSON>,
}
```

#### Save multiple Hub Settings
|Operation |REST Settings Endpoint | Query Parameters |
-------|-------------|-------------|
|PUT| /api/rest/hub-settings | `applyDynamic` - (optional) Boolean true/false. If true, then dynamic settings will be updated in the Hub (the same as clicking ???Save and Apply Dynamic Settings??? in the Settings Web UI). | 

*Request Body*
```
[
	{
		"id": <Unique settings identifier, e.g. SymbolSettings>,
		"settings": <New Settings JSON>,
	},
	???
]
```

#### Save a specific type of Hub Settings
|Operation |REST Settings Endpoint | Query Parameters |
-------|-------------|-------------|
|PUT| /api/rest/hub-settings/{SettingsID} | `applyDynamic` - (optional) Boolean true/false. If true, then dynamic settings will be updated in the Hub (the same as clicking ???Save and Apply Dynamic Settings??? in the Settings Web UI). | 

*Request Body*
```
{
	"id": <Settings ID>,
	"settings": <New Settings JSON>,
}

```

# REST Version Change Log

## Breaking Changes 

A breaking change is one that may require api consumers to modify their use of a particular end point for integrations to continue to function correctly.

| REST Version | Endpoint | Notes | 
| ------------ | -------- | ----- | 
| 1.39 | GET /settings/marginplus-account | userId is now required when creating an account. Accounts are no longer linked to a user by matching userEmail. | 
| 1.39 | POST /settings/marginplus-account | userId is now required when creating an account. Accounts are no longer linked to a user by matching userEmail. | 
| 1.39 | GET /settings/marginplus-account/{id} | userId is now required when creating an account. Accounts are no longer linked to a user by matching userEmail. | 
| 1.39 | PATCH /settings/marginplus-account/{id} | userId is now required when creating an account. Accounts are no longer linked to a user by matching userEmail. | 
| 1.39 | PUT /settings/marginplus-account/{id} | userId is now required when creating an account. Accounts are no longer linked to a user by matching userEmail. | 
| 1.39 | GET /settings/marginplus-margin-profile | marginplus-margin-profile added with marginCalculationMode field. | 
| 1.39 | POST /settings/marginplus-margin-profile | marginplus-margin-profile added with marginCalculationMode field. | 
| 1.39 | GET /settings/marginplus-margin-profile/{id} | marginplus-margin-profile added with marginCalculationMode field. | 
| 1.39 | PATCH /settings/marginplus-margin-profile/{id} | marginplus-margin-profile added with marginCalculationMode field. | 
| 1.39 | PUT /settings/marginplus-margin-profile/{id} | marginplus-margin-profile added with marginCalculationMode field. | 
| 1.39 | DELETE /settings/marginplus-margin-profile/{id} | marginplus-margin-profile added with marginCalculationMode field. | 
| 1.39 | GET /settings/marginplus-symbol-permission-profile | marginplus-symbol-permission-profile added | 
| 1.39 | POST /settings/marginplus-symbol-permission-profile | marginplus-symbol-permission-profile added | 
| 1.39 | GET /settings/marginplus-symbol-permission-profile/{id} | marginplus-symbol-permission-profile added | 
| 1.39 | PATCH /settings/marginplus-symbol-permission-profile/{id} | marginplus-symbol-permission-profile added | 
| 1.39 | PUT /settings/marginplus-symbol-permission-profile/{id} | marginplus-symbol-permission-profile added | 
| 1.39 | DELETE /settings/marginplus-symbol-permission-profile/{id} | marginplus-symbol-permission-profile added | 
| 1.38 | GET /core-symbol | Added assetIsInverted flag for Instrument. | 
| 1.38 | GET /margin-account-admin/{id}/taker-symbols | Added assetIsInverted flag for Instrument. | 
| 1.38 | GET /marginplus-account-admin/account-group-info/ | Added assetIsInverted flag for Instrument. | 
| 1.38 | GET /marginplus-account-admin/account-group-info/{groupId} | Added assetIsInverted flag for Instrument. | 
| 1.38 | GET /marginplus-account-admin/taker-stream-symbols | Added assetIsInverted flag for Instrument. | 
| 1.38 | GET /marginplus-account/{id}/taker-symbols | Added assetIsInverted flag for Instrument. | 
| 1.38 | GET /taker | Added assetIsInverted flag for Instrument. | 
| 1.38 | GET /taker/{id}/taker-symbols | Added assetIsInverted flag for Instrument. | 
| 1.37 | GET /event-schedule/active | Moved from /active-events to /event-schedule/active. The events array now contains objects instead of strings; read eventName for the event name. Event details are included by default and can be omitted with includeDetails=false. | 
| 1.37 | POST /marginplus-account/{id}/ledger | Added 'balance' and 'accountCredit' fields to the response. Ledger entries are now returned within an 'entries' field. | 
| 1.37 | POST /marginplus-account/{id}/ledger | Added 'balance' and 'accountCredit' fields to the response. Ledger entries are now returned within an 'entries' field. | 
| 1.37 | GET /settings/marginplus-account | DELETE method removed | 
| 1.37 | POST /settings/marginplus-account | DELETE method removed | 
| 1.37 | GET /settings/marginplus-account/{id} | DELETE method removed | 
| 1.37 | PATCH /settings/marginplus-account/{id} | DELETE method removed | 
| 1.37 | PUT /settings/marginplus-account/{id} | DELETE method removed | 
| 1.37 | GET /settings/marginplus-swaps-profile | marginplus-swaps-profile added | 
| 1.37 | POST /settings/marginplus-swaps-profile | marginplus-swaps-profile added | 
| 1.37 | GET /settings/marginplus-swaps-profile/{id} | marginplus-swaps-profile added | 
| 1.37 | PATCH /settings/marginplus-swaps-profile/{id} | marginplus-swaps-profile added | 
| 1.37 | PUT /settings/marginplus-swaps-profile/{id} | marginplus-swaps-profile added | 
| 1.37 | DELETE /settings/marginplus-swaps-profile/{id} | marginplus-swaps-profile added | 
| 1.36 | DELETE /marginplus-account-admin/user/{id} | api/rest/credentials/gatewayuser/{id} renamed to api/rest/marginplus-account-admin/user/{id} | 
| 1.36 | DELETE /marginplus-account-admin/user/{id}/mfa_methods | api/rest/credentials/gatewayuser/{id}/mfa_methods renamed to api/rest/marginplus-account-admin/user/{id}/mfa_methods | 
| 1.36 | GET /marginplus-account-admin/user | api/rest/credentials/gatewayuser?email={email} renamed to api/rest/marginplus-account-admin/user?email={email} | 
| 1.36 | GET /marginplus-account-admin/user/{id} | api/rest/credentials/gatewayuser/{id} renamed to api/rest/marginplus-account-admin/user/{id} | 
| 1.36 | POST /marginplus-account-admin/user | api/rest/credentials/gatewayuser renamed to api/rest/marginplus-account-admin/user | 
| 1.36 | PUT /marginplus-account-admin/user/{id}/password | api/rest/credentials/gatewayuser/{id}/password renamed to api/rest/marginplus-account-admin/user/{id}/password | 
| 1.36 | PUT /marginplus-account-admin/user/{id}/set_email_address | api/rest/credentials/gatewayuser/{id}/set_email_address renamed to api/rest/marginplus-account-admin/user/{id}/set_email_address | 
| 1.35 | GET /marginplus-account | Filtering of fields now requires wildcard * if it is not an exact match. Wildcard matching on Id is removed along with the related IdMatchAny parameter. | 
| 1.34 | POST /rfq-cancel-portfolio | Query param 'cancelRequestId' removed. | 
| 1.34 | POST /rfq-cancel-taker | Query param 'cancelRequestId' removed. | 
| 1.33 | GET /entity | Added new fields 'clientDefinedEntityAlias' and 'clientDefinedProviderAliases' to response | 
| 1.33 | PUT /entity/{id} | Added new fields 'clientDefinedEntityAlias' and 'clientDefinedProviderAliases' to request and response | 
| 1.33 | POST /rfq-request-taker | RFQ taker query param 'makerIdWhitelist' added. | 
| 1.33 | GET /marginplus-account | Added Daily Cumulative Amount Used, Daily Cumulative Amount Remaining and Daily Limit Percentage Utilized | 
| 1.33 | GET /marginplus-account/{id} | Added Daily Cumulative Amount Used, Daily Cumulative Amount Remaining and Daily Limit Percentage Utilized | 
| 1.32 | GET /settings/marginplus-account-group | marginCallPct and stopOutLevelPct converted from numeric to decimal type. | 
| 1.32 | POST /settings/marginplus-account-group | marginCallPct and stopOutLevelPct converted from numeric to decimal type. | 
| 1.32 | GET /settings/marginplus-account-group/{id} | marginCallPct and stopOutLevelPct converted from numeric to decimal type. | 
| 1.32 | PATCH /settings/marginplus-account-group/{id} | marginCallPct and stopOutLevelPct converted from numeric to decimal type. | 
| 1.32 | PUT /settings/marginplus-account-group/{id} | marginCallPct and stopOutLevelPct converted from numeric to decimal type. | 
| 1.32 | DELETE /settings/marginplus-account-group/{id} | marginCallPct and stopOutLevelPct converted from numeric to decimal type. | 
| 1.32 | GET /marginplus-account | Change MarginUtilizationPercentage to MarginLevelPercentage | 
| 1.32 | GET /marginplus-account/{id} | Change MarginUtilizationPercentage to MarginLevelPercentage | 
| 1.27 | GET /settings/marginplus-account | userId removed | 
| 1.27 | POST /settings/marginplus-account | userId removed | 
| 1.27 | GET /settings/marginplus-account/{id} | userId removed | 
| 1.27 | PATCH /settings/marginplus-account/{id} | userId removed | 
| 1.27 | PUT /settings/marginplus-account/{id} | userId removed | 
| 1.27 | GET /marginplus-account | Add filtering and sorting and return Total matching results count in the response | 
| 1.27 | GET /marginplus-account/{id}/ledger | Return Total matching results count in the response | 
| 1.26 | GET /settings/marginplus-account-group | Removed stopOutBehaviour | 
| 1.26 | POST /settings/marginplus-account-group | Removed stopOutBehaviour | 
| 1.26 | GET /settings/marginplus-account-group/{id} | Removed stopOutBehaviour | 
| 1.26 | PATCH /settings/marginplus-account-group/{id} | Removed stopOutBehaviour | 
| 1.26 | PUT /settings/marginplus-account-group/{id} | Removed stopOutBehaviour | 
| 1.26 | DELETE /settings/marginplus-account-group/{id} | Removed stopOutBehaviour | 
| 1.25 | GET /marginplus-account/{id}/taker-symbols | marginplus-account-admin/{id}/taker-symbols renamed to marginplus-account/{id}/taker-symbols | 
| 1.25 | GET /settings/marginplus-account | userName changed to userEmail | 
| 1.25 | POST /settings/marginplus-account | userName changed to userEmail | 
| 1.25 | GET /settings/marginplus-account/{id} | userName changed to userEmail | 
| 1.25 | PATCH /settings/marginplus-account/{id} | userName changed to userEmail | 
| 1.25 | PUT /settings/marginplus-account/{id} | userName changed to userEmail | 
| 1.25 | GET /marginplus-account | Change account name to userId | 
| 1.25 | GET /marginplus-account/{id} | Change account name to userId | 
| 1.23 | POST /risk-trade/multileg-order | Added optional spotRate field.  | 
| 1.23 | POST /risk-trade/order | Added optional spotRate field.  | 
| 1.22 | GET /pending-risk-checks | Replaced (notional) position with baseCurrencyPosition | 
| 1.22 | GET /settings/price-channel-rule | Renamed field 'warehouseMaxSpreadReject' to 'useMaxSpreadGapLevelForWarehouse' | 
| 1.22 | POST /settings/price-channel-rule | Renamed field 'warehouseMaxSpreadReject' to 'useMaxSpreadGapLevelForWarehouse' | 
| 1.22 | GET /settings/price-channel-rule/{id} | Renamed field 'warehouseMaxSpreadReject' to 'useMaxSpreadGapLevelForWarehouse' | 
| 1.22 | PATCH /settings/price-channel-rule/{id} | Renamed field 'warehouseMaxSpreadReject' to 'useMaxSpreadGapLevelForWarehouse' | 
| 1.22 | PUT /settings/price-channel-rule/{id} | Renamed field 'warehouseMaxSpreadReject' to 'useMaxSpreadGapLevelForWarehouse' | 
| 1.22 | DELETE /settings/price-channel-rule/{id} | Renamed field 'warehouseMaxSpreadReject' to 'useMaxSpreadGapLevelForWarehouse' | 
| 1.22 | GET /marginplus-account | Added groupId | 
| 1.22 | GET /marginplus-account/{id} | Added groupId | 
| 1.21 | GET /entity-currency-exposure | Renamed 'entityGroupName' to 'displayName'. Renamed fields of the 'exposures' array -> ['entityDisplayName' to 'displayName', 'fullEntityName' to 'displayTooltip' and 'entityId' to 'sourceEntityId'] | 
| 1.21 | GET /quotes | Query param 'streamId' and 'quoteId' added. | 
| 1.21 | POST /risk-trade/order | Added quoteId field. Accept Previously Quoted (PQ) orders with Fill Or Kill (FOK) time in force. | 
| 1.21 | GET /settings/marginplus-account | marginplus-account added | 
| 1.21 | POST /settings/marginplus-account | marginplus-account added | 
| 1.21 | GET /settings/marginplus-account-group | marginplus-account-group added | 
| 1.21 | POST /settings/marginplus-account-group | marginplus-account-group added | 
| 1.21 | GET /settings/marginplus-account-group/{id} | marginplus-account-group added | 
| 1.21 | PATCH /settings/marginplus-account-group/{id} | marginplus-account-group added | 
| 1.21 | PUT /settings/marginplus-account-group/{id} | marginplus-account-group added | 
| 1.21 | DELETE /settings/marginplus-account-group/{id} | marginplus-account-group added | 
| 1.21 | GET /settings/marginplus-account/{id} | marginplus-account added | 
| 1.21 | PATCH /settings/marginplus-account/{id} | marginplus-account added | 
| 1.21 | PUT /settings/marginplus-account/{id} | marginplus-account added | 
| 1.21 | GET /settings/marginplus-spread-group-profile | marginplus-spread-group-profile added | 
| 1.21 | POST /settings/marginplus-spread-group-profile | marginplus-spread-group-profile added | 
| 1.21 | GET /settings/marginplus-spread-group-profile/{id} | marginplus-spread-group-profile added | 
| 1.21 | PATCH /settings/marginplus-spread-group-profile/{id} | marginplus-spread-group-profile added | 
| 1.21 | PUT /settings/marginplus-spread-group-profile/{id} | marginplus-spread-group-profile added | 
| 1.21 | DELETE /settings/marginplus-spread-group-profile/{id} | marginplus-spread-group-profile added | 
| 1.21 | GET /settings/order-routing-profile | Added 'hedgeTradeQuoteType' field in order routing profiles. | 
| 1.21 | POST /settings/order-routing-profile | Added 'hedgeTradeQuoteType' field in order routing profiles. | 
| 1.21 | GET /settings/order-routing-profile/{id} | Added 'hedgeTradeQuoteType' field in order routing profiles. | 
| 1.21 | PATCH /settings/order-routing-profile/{id} | Added 'hedgeTradeQuoteType' field in order routing profiles. | 
| 1.21 | PUT /settings/order-routing-profile/{id} | Added 'hedgeTradeQuoteType' field in order routing profiles. | 
| 1.21 | DELETE /settings/order-routing-profile/{id} | Added 'hedgeTradeQuoteType' field in order routing profiles. | 
| 1.20 | GET /settings/margin-benchmark-rate | margin-benchmark-rate added | 
| 1.20 | POST /settings/margin-benchmark-rate | margin-benchmark-rate added | 
| 1.20 | GET /settings/margin-benchmark-rate/{currency} | margin-benchmark-rate added | 
| 1.20 | PATCH /settings/margin-benchmark-rate/{currency} | margin-benchmark-rate added | 
| 1.20 | PUT /settings/margin-benchmark-rate/{currency} | margin-benchmark-rate added | 
| 1.20 | DELETE /settings/margin-benchmark-rate/{currency} | margin-benchmark-rate added | 
| 1.20 | GET /settings/price-channel-rule | Added fields 'warehouseMaxSpreadReject' and 'maxSpreadAllowableGapLevelInPointsForWarehouseOrders' | 
| 1.20 | POST /settings/price-channel-rule | Added fields 'warehouseMaxSpreadReject' and 'maxSpreadAllowableGapLevelInPointsForWarehouseOrders' | 
| 1.20 | GET /settings/price-channel-rule/{id} | Added fields 'warehouseMaxSpreadReject' and 'maxSpreadAllowableGapLevelInPointsForWarehouseOrders' | 
| 1.20 | PATCH /settings/price-channel-rule/{id} | Added fields 'warehouseMaxSpreadReject' and 'maxSpreadAllowableGapLevelInPointsForWarehouseOrders' | 
| 1.20 | PUT /settings/price-channel-rule/{id} | Added fields 'warehouseMaxSpreadReject' and 'maxSpreadAllowableGapLevelInPointsForWarehouseOrders' | 
| 1.20 | DELETE /settings/price-channel-rule/{id} | Added fields 'warehouseMaxSpreadReject' and 'maxSpreadAllowableGapLevelInPointsForWarehouseOrders' | 
| 1.20 | GET /settings/systematic-hedging-profile | Moved position settings into position subelement, id is now a guid instead of an integer | 
| 1.20 | POST /settings/systematic-hedging-profile | Moved position settings into position subelement, id is now a guid instead of an integer | 
| 1.20 | GET /settings/systematic-hedging-profile/{id} | Moved position settings into position subelement, id is now a guid instead of an integer | 
| 1.20 | PATCH /settings/systematic-hedging-profile/{id} | Moved position settings into position subelement, id is now a guid instead of an integer | 
| 1.20 | PUT /settings/systematic-hedging-profile/{id} | Moved position settings into position subelement, id is now a guid instead of an integer | 
| 1.20 | DELETE /settings/systematic-hedging-profile/{id} | Moved position settings into position subelement, id is now a guid instead of an integer | 
| 1.20 | GET /settings/systematic-hedging-profile/{profileId}/buckets | Bucket id is now a guid instead of an integer | 
| 1.20 | POST /settings/systematic-hedging-profile/{profileId}/buckets | Bucket id is now a guid instead of an integer | 
| 1.20 | GET /settings/systematic-hedging-profile/{profileId}/buckets/{id} | Bucket id is now a guid instead of an integer | 
| 1.20 | PATCH /settings/systematic-hedging-profile/{profileId}/buckets/{id} | Bucket id is now a guid instead of an integer | 
| 1.20 | PUT /settings/systematic-hedging-profile/{profileId}/buckets/{id} | Bucket id is now a guid instead of an integer | 
| 1.20 | DELETE /settings/systematic-hedging-profile/{profileId}/buckets/{id} | Bucket id is now a guid instead of an integer | 
| 1.20 | GET /systematic-hedge-portfolio/{id}/buckets | Bucket ids are now a base64 guid instead of an integer. The sign of Bucket position is now from the brokers perspective instead of the takers perspective, i.e. a Taker BUY is negative, a Taker SELL is positive. | 
| 1.20 | PATCH /systematic-hedge-portfolio/{portfolioId}/buckets/{bucketId} | Bucket ids are now a base64 guid instead of an integer | 
| 1.19 | GET /portfolio | Added referenceCCY field | 
| 1.19 | POST /risk-trade/order | Added optional externallyRested field. | 
| 1.19 | GET /settings/margin-swaps-profile | mode and items moved into swapCharges section. Added cfdFinancingMarkupRates. | 
| 1.19 | POST /settings/margin-swaps-profile | mode and items moved into swapCharges section. Added cfdFinancingMarkupRates. | 
| 1.19 | GET /settings/margin-swaps-profile/{id} | mode and items moved into swapCharges section. Added cfdFinancingMarkupRates. | 
| 1.19 | PATCH /settings/margin-swaps-profile/{id} | mode and items moved into swapCharges section. Added cfdFinancingMarkupRates. | 
| 1.19 | PUT /settings/margin-swaps-profile/{id} | mode and items moved into swapCharges section. Added cfdFinancingMarkupRates. | 
| 1.19 | DELETE /settings/margin-swaps-profile/{id} | mode and items moved into swapCharges section. Added cfdFinancingMarkupRates. | 
| 1.19 | GET /settings/portfolio | Added referenceCurrency. | 
| 1.19 | POST /settings/portfolio | Added referenceCurrency. | 
| 1.19 | GET /settings/portfolio/{id} | Added referenceCurrency. | 
| 1.19 | PATCH /settings/portfolio/{id} | Added referenceCurrency. | 
| 1.19 | PUT /settings/portfolio/{id} | Added referenceCurrency. | 
| 1.19 | DELETE /settings/portfolio/{id} | Added referenceCurrency. | 
| 1.19 | GET /settings/skew-profile | skew-profile added | 
| 1.19 | POST /settings/skew-profile | skew-profile added | 
| 1.19 | GET /settings/skew-profile/{id} | skew-profile added | 
| 1.19 | PATCH /settings/skew-profile/{id} | skew-profile added | 
| 1.19 | PUT /settings/skew-profile/{id} | skew-profile added | 
| 1.19 | DELETE /settings/skew-profile/{id} | skew-profile added | 
| 1.19 | GET /settings/skew-profile/{profileId}/rules | skew-profile/{profileId}/rules added | 
| 1.19 | POST /settings/skew-profile/{profileId}/rules | skew-profile/{profileId}/rules added | 
| 1.19 | GET /settings/skew-profile/{profileId}/rules/{id} | skew-profile/{profileId}/rules added | 
| 1.19 | PATCH /settings/skew-profile/{profileId}/rules/{id} | skew-profile/{profileId}/rules added | 
| 1.19 | PUT /settings/skew-profile/{profileId}/rules/{id} | skew-profile/{profileId}/rules added | 
| 1.19 | DELETE /settings/skew-profile/{profileId}/rules/{id} | skew-profile/{profileId}/rules added | 
| 1.19 | GET /settings/systematic-hedging-profile | systematic-hedging-profile removed the 'pnlDenomination' field. | 
| 1.19 | POST /settings/systematic-hedging-profile | systematic-hedging-profile removed the 'pnlDenomination' field. | 
| 1.19 | GET /settings/systematic-hedging-profile/{id} | systematic-hedging-profile removed the 'pnlDenomination' field. | 
| 1.19 | PATCH /settings/systematic-hedging-profile/{id} | systematic-hedging-profile removed the 'pnlDenomination' field. | 
| 1.19 | PUT /settings/systematic-hedging-profile/{id} | systematic-hedging-profile removed the 'pnlDenomination' field. | 
| 1.19 | DELETE /settings/systematic-hedging-profile/{id} | systematic-hedging-profile removed the 'pnlDenomination' field. | 
| 1.18 | GET /core-symbol | Renamed assetType into assetClass and Added subAssetClass for Instrument. | 
| 1.17 | GET /currency-exposure | Added broker entity id query parameter | 
| 1.17 | GET /margin-account/{id}/trade/quotes | Renamed takerStreamCharacteristic into takerStreamName. | 
| 1.17 | GET /settings/order-routing-mapping | Empty entity identifier and wildcard identifier now have distinct values of, respectively, 00000000-0000-0000-0000-000000000000 and 00000000-0000-0000-0000-000000000001. | 
| 1.17 | POST /settings/order-routing-mapping | Empty entity identifier and wildcard identifier now have distinct values of, respectively, 00000000-0000-0000-0000-000000000000 and 00000000-0000-0000-0000-000000000001. | 
| 1.17 | GET /settings/order-routing-mapping/{id} | Empty entity identifier and wildcard identifier now have distinct values of, respectively, 00000000-0000-0000-0000-000000000000 and 00000000-0000-0000-0000-000000000001. | 
| 1.17 | PATCH /settings/order-routing-mapping/{id} | Empty entity identifier and wildcard identifier now have distinct values of, respectively, 00000000-0000-0000-0000-000000000000 and 00000000-0000-0000-0000-000000000001. | 
| 1.17 | PUT /settings/order-routing-mapping/{id} | Empty entity identifier and wildcard identifier now have distinct values of, respectively, 00000000-0000-0000-0000-000000000000 and 00000000-0000-0000-0000-000000000001. | 
| 1.17 | DELETE /settings/order-routing-mapping/{id} | Empty entity identifier and wildcard identifier now have distinct values of, respectively, 00000000-0000-0000-0000-000000000000 and 00000000-0000-0000-0000-000000000001. | 
| 1.17 | GET /symbol-exposure | Added query fields, brokerEntityId and coreSymbol | 
| 1.16 | GET /portfolio | Removed hasSystematicHedgeProfile field | 
| 1.16 | GET /settings/order-routing-mapping | Removed 'takerEntityId' field and added 'takerEntityIds' field. | 
| 1.16 | POST /settings/order-routing-mapping | Removed 'takerEntityId' field and added 'takerEntityIds' field. | 
| 1.16 | GET /settings/order-routing-mapping/{id} | Removed 'takerEntityId' field and added 'takerEntityIds' field. | 
| 1.16 | PATCH /settings/order-routing-mapping/{id} | Removed 'takerEntityId' field and added 'takerEntityIds' field. | 
| 1.16 | PUT /settings/order-routing-mapping/{id} | Removed 'takerEntityId' field and added 'takerEntityIds' field. | 
| 1.16 | DELETE /settings/order-routing-mapping/{id} | Removed 'takerEntityId' field and added 'takerEntityIds' field. | 
| 1.15 | GET /margin-account/{id}/positions | Renamed unrealizedPnL to unrealizedPnLInAccountCurrency. Renamed unrealizedPnLInTermCurrency to unrealizedPnL. Renamed floatingPnL to floatingPnLInAccountCurrency. Renamed floatingPnLInTermCurrency to floatingPnL. | 
| 1.14 | POST /risk-adjustment | Added portfolioId and portfolio transfer related portfolioTransferMode, portfolioIdFrom, and portfolioIdTo fields. | 
| 1.14 | POST /risk-adjustment  | Added portfolioId and portfolio transfer related portfolioTransferMode, portfolioIdFrom, and portfolioIdTo fields. | 
| 1.14 | POST /risk-trade/order | Added portfolioId field. | 
| 1.14 | GET /risk-trade/order | Query parameter 'systematicHedgeGroupId' removed. New query parameter 'portfolioId' added. | 
| 1.14 | GET /settings/order-routing-profile | Removed the 'systematicHedgeGroup' field from order routing profiles. | 
| 1.14 | POST /settings/order-routing-profile | Removed the 'systematicHedgeGroup' field from order routing profiles. | 
| 1.14 | GET /settings/order-routing-profile/{id} | Removed the 'systematicHedgeGroup' field from order routing profiles. | 
| 1.14 | PATCH /settings/order-routing-profile/{id} | Removed the 'systematicHedgeGroup' field from order routing profiles. | 
| 1.14 | PUT /settings/order-routing-profile/{id} | Removed the 'systematicHedgeGroup' field from order routing profiles. | 
| 1.14 | DELETE /settings/order-routing-profile/{id} | Removed the 'systematicHedgeGroup' field from order routing profiles. | 
| 1.14 | GET /settings/systematic-hedge-trade-profile | systematic-hedge-profile renamed to systematic-hedge-trade-profile.  | 
| 1.14 | POST /settings/systematic-hedge-trade-profile | systematic-hedge-profile renamed to systematic-hedge-trade-profile.  | 
| 1.14 | GET /settings/systematic-hedge-trade-profile/{id} | systematic-hedge-profile renamed to systematic-hedge-trade-profile.  | 
| 1.14 | PATCH /settings/systematic-hedge-trade-profile/{id} | systematic-hedge-profile renamed to systematic-hedge-trade-profile.  | 
| 1.14 | PUT /settings/systematic-hedge-trade-profile/{id} | systematic-hedge-profile renamed to systematic-hedge-trade-profile.  | 
| 1.14 | DELETE /settings/systematic-hedge-trade-profile/{id} | systematic-hedge-profile renamed to systematic-hedge-trade-profile.  | 
| 1.14 | GET /settings/systematic-hedging-profile | systematic-hedge-group renamed to systematic-hedging-profile. Field 'crossRateSymbols' has been deprecated. | 
| 1.14 | POST /settings/systematic-hedging-profile | systematic-hedge-group renamed to systematic-hedging-profile. Field 'crossRateSymbols' has been deprecated. | 
| 1.14 | GET /settings/systematic-hedging-profile/{id} | systematic-hedge-group renamed to systematic-hedging-profile. Field 'crossRateSymbols' has been deprecated. | 
| 1.14 | PATCH /settings/systematic-hedging-profile/{id} | systematic-hedge-group renamed to systematic-hedging-profile. Field 'crossRateSymbols' has been deprecated. | 
| 1.14 | PUT /settings/systematic-hedging-profile/{id} | systematic-hedge-group renamed to systematic-hedging-profile. Field 'crossRateSymbols' has been deprecated. | 
| 1.14 | DELETE /settings/systematic-hedging-profile/{id} | systematic-hedge-group renamed to systematic-hedging-profile. Field 'crossRateSymbols' has been deprecated. | 
| 1.14 | GET /settings/systematic-hedging-profile/{profileId}/buckets | systematic-hedge-group renamed to systematic-hedging-profile. hedgeProfileName field renamed as hedgeTradeProfileName. lockRouting value WAREHOUSE renamed to DEFAULT_PORTFOLIO. | 
| 1.14 | POST /settings/systematic-hedging-profile/{profileId}/buckets | systematic-hedge-group renamed to systematic-hedging-profile. hedgeProfileName field renamed as hedgeTradeProfileName. lockRouting value WAREHOUSE renamed to DEFAULT_PORTFOLIO. | 
| 1.14 | GET /settings/systematic-hedging-profile/{profileId}/buckets/{id} | systematic-hedge-group renamed to systematic-hedging-profile. hedgeProfileName field renamed as hedgeTradeProfileName. lockRouting value WAREHOUSE renamed to DEFAULT_PORTFOLIO. | 
| 1.14 | PATCH /settings/systematic-hedging-profile/{profileId}/buckets/{id} | systematic-hedge-group renamed to systematic-hedging-profile. hedgeProfileName field renamed as hedgeTradeProfileName. lockRouting value WAREHOUSE renamed to DEFAULT_PORTFOLIO. | 
| 1.14 | PUT /settings/systematic-hedging-profile/{profileId}/buckets/{id} | systematic-hedge-group renamed to systematic-hedging-profile. hedgeProfileName field renamed as hedgeTradeProfileName. lockRouting value WAREHOUSE renamed to DEFAULT_PORTFOLIO. | 
| 1.14 | DELETE /settings/systematic-hedging-profile/{profileId}/buckets/{id} | systematic-hedge-group renamed to systematic-hedging-profile. hedgeProfileName field renamed as hedgeTradeProfileName. lockRouting value WAREHOUSE renamed to DEFAULT_PORTFOLIO. | 
| 1.14 | GET /systematic-hedge-portfolio | Systematic hedge group is now represented as a portfolio. id and name fields now represent portfolio id and name. groupPnLDenomination field is renamed as portfolioPnLDenomination. | 
| 1.14 | GET /systematic-hedge-portfolio/{id}/buckets | id path parameter now represents portfolio id. | 
| 1.14 | PATCH /systematic-hedge-portfolio/{portfolioId}/all-buckets | Instead of groupId path parameter, using portfolioId path parameter that represents portfolio id. | 
| 1.14 | PATCH /systematic-hedge-portfolio/{portfolioId}/buckets/{bucketId} | Instead of groupId path parameter, using portfolioId path parameter that represents portfolio id. | 
| 1.13 | GET /margin-account | Removed takerIds field and added takerEntityIds field. | 
| 1.13 | GET /margin-account/{id} | Removed takerIds field and added takerEntityIds field. | 
| 1.13 | GET /margin-account/{id}/positions | adapterPositions renamed to entityPositions. In each position block, adapterId is replaced with entityId, and adapterSymbol renamed to entitySymbol. | 
| 1.13 | POST /margin-account/{id}/trade/order | Added takerEntityId and takerStreamCharacteristic fields. | 
| 1.13 | GET /margin-account/{id}/trade/quotes | New takerEntityId and takerStreamCharacteristic fields added. | 
| 1.13 | POST /risk-adjustment | Removed makerId and takerId fields. | 
| 1.13 | POST /risk-adjustment  | Removed makerId and takerId fields. | 
| 1.13 | GET /settings/maker-pools | MakerPools include Symbol and SymbolGroupPath settings plus Type and Aggregation Priority. | 
| 1.13 | POST /settings/maker-pools | MakerPools include Symbol and SymbolGroupPath settings plus Type and Aggregation Priority. | 
| 1.13 | GET /settings/maker-pools/{id} | MakerPools include Symbol and SymbolGroupPath settings plus Type and Aggregation Priority. | 
| 1.13 | PATCH /settings/maker-pools/{id} | MakerPools include Symbol and SymbolGroupPath settings plus Type and Aggregation Priority. | 
| 1.13 | PUT /settings/maker-pools/{id} | MakerPools include Symbol and SymbolGroupPath settings plus Type and Aggregation Priority. | 
| 1.13 | DELETE /settings/maker-pools/{id} | MakerPools include Symbol and SymbolGroupPath settings plus Type and Aggregation Priority. | 
| 1.13 | GET /settings/margin-taker-login-account | taker field now refers to the taker entity id rather than the taker connection id. | 
| 1.13 | POST /settings/margin-taker-login-account | taker field now refers to the taker entity id rather than the taker connection id. | 
| 1.13 | GET /settings/margin-taker-login-account/{id} | taker field now refers to the taker entity id rather than the taker connection id. | 
| 1.13 | PATCH /settings/margin-taker-login-account/{id} | taker field now refers to the taker entity id rather than the taker connection id. | 
| 1.13 | PUT /settings/margin-taker-login-account/{id} | taker field now refers to the taker entity id rather than the taker connection id. | 
| 1.13 | DELETE /settings/margin-taker-login-account/{id} | taker field now refers to the taker entity id rather than the taker connection id. | 
| 1.13 | GET /settings/price-channel-rule | 'Type' and 'AggregationPriority' have been moved to the price channel rule's Maker Pool. | 
| 1.13 | POST /settings/price-channel-rule | 'Type' and 'AggregationPriority' have been moved to the price channel rule's Maker Pool. | 
| 1.13 | GET /settings/price-channel-rule/{id} | 'Type' and 'AggregationPriority' have been moved to the price channel rule's Maker Pool. | 
| 1.13 | PATCH /settings/price-channel-rule/{id} | 'Type' and 'AggregationPriority' have been moved to the price channel rule's Maker Pool. | 
| 1.13 | PUT /settings/price-channel-rule/{id} | 'Type' and 'AggregationPriority' have been moved to the price channel rule's Maker Pool. | 
| 1.13 | DELETE /settings/price-channel-rule/{id} | 'Type' and 'AggregationPriority' have been moved to the price channel rule's Maker Pool. | 
| 1.12 | POST /risk-adjustment | Added takerEntityId and makerEntityId fields. | 
| 1.12 | POST /risk-adjustment  | Added takerEntityId and makerEntityId fields. | 
| 1.12 | GET /settings/credit-group | Removed takerIds, makerIds and includeWarehouse fields, and added takerEntityIds, makerEntityIds, organizationId and brokerEntityId fields. | 
| 1.12 | POST /settings/credit-group | Removed takerIds, makerIds and includeWarehouse fields, and added takerEntityIds, makerEntityIds, organizationId and brokerEntityId fields. | 
| 1.12 | GET /settings/credit-group/{id} | Removed takerIds, makerIds and includeWarehouse fields, and added takerEntityIds, makerEntityIds, organizationId and brokerEntityId fields. | 
| 1.12 | PATCH /settings/credit-group/{id} | Removed takerIds, makerIds and includeWarehouse fields, and added takerEntityIds, makerEntityIds, organizationId and brokerEntityId fields. | 
| 1.12 | PUT /settings/credit-group/{id} | Removed takerIds, makerIds and includeWarehouse fields, and added takerEntityIds, makerEntityIds, organizationId and brokerEntityId fields. | 
| 1.12 | DELETE /settings/credit-group/{id} | Removed takerIds, makerIds and includeWarehouse fields, and added takerEntityIds, makerEntityIds, organizationId and brokerEntityId fields. | 
| 1.12 | GET /settings/maker-pools | makerIds field now gives a list of makerId-entityId mappings instead of a list of maker ids. | 
| 1.12 | POST /settings/maker-pools | makerIds field now gives a list of makerId-entityId mappings instead of a list of maker ids. | 
| 1.12 | GET /settings/maker-pools/{id} | makerIds field now gives a list of makerId-entityId mappings instead of a list of maker ids. | 
| 1.12 | PATCH /settings/maker-pools/{id} | makerIds field now gives a list of makerId-entityId mappings instead of a list of maker ids. | 
| 1.12 | PUT /settings/maker-pools/{id} | makerIds field now gives a list of makerId-entityId mappings instead of a list of maker ids. | 
| 1.12 | DELETE /settings/maker-pools/{id} | makerIds field now gives a list of makerId-entityId mappings instead of a list of maker ids. | 
| 1.12 | GET /symbol-exposure | Removed taker adapter and maker adapter terminology and added support for maker and taker entities. | 
| 1.11 | GET /quotes | Query param 'forceUseSTPTradableSize' renamed 'forceUseHedgeTradableSize'. | 
| 1.11 | GET /settings/price-channel-rule | 'targetSpreadThresholdPoints' has been renamed to 'initialTargetSpreadThresholdPoints', 'maxSpreadAllowableGapLevelInPointsForSTPOrders' has been renamed to 'maxSpreadAllowableGapLevelInPointsForHedgeOrders', 'enableWarehouseVolumeDepletion' has been renamed to 'enableWarehouseLiquidityDepletion' and 'warehouseVolumeDepletionResyncInterval' has been renamed to 'warehouseLiquidityReplenishmentInterval'. | 
| 1.11 | POST /settings/price-channel-rule | 'targetSpreadThresholdPoints' has been renamed to 'initialTargetSpreadThresholdPoints', 'maxSpreadAllowableGapLevelInPointsForSTPOrders' has been renamed to 'maxSpreadAllowableGapLevelInPointsForHedgeOrders', 'enableWarehouseVolumeDepletion' has been renamed to 'enableWarehouseLiquidityDepletion' and 'warehouseVolumeDepletionResyncInterval' has been renamed to 'warehouseLiquidityReplenishmentInterval'. | 
| 1.11 | GET /settings/price-channel-rule/{id} | 'targetSpreadThresholdPoints' has been renamed to 'initialTargetSpreadThresholdPoints', 'maxSpreadAllowableGapLevelInPointsForSTPOrders' has been renamed to 'maxSpreadAllowableGapLevelInPointsForHedgeOrders', 'enableWarehouseVolumeDepletion' has been renamed to 'enableWarehouseLiquidityDepletion' and 'warehouseVolumeDepletionResyncInterval' has been renamed to 'warehouseLiquidityReplenishmentInterval'. | 
| 1.11 | PATCH /settings/price-channel-rule/{id} | 'targetSpreadThresholdPoints' has been renamed to 'initialTargetSpreadThresholdPoints', 'maxSpreadAllowableGapLevelInPointsForSTPOrders' has been renamed to 'maxSpreadAllowableGapLevelInPointsForHedgeOrders', 'enableWarehouseVolumeDepletion' has been renamed to 'enableWarehouseLiquidityDepletion' and 'warehouseVolumeDepletionResyncInterval' has been renamed to 'warehouseLiquidityReplenishmentInterval'. | 
| 1.11 | PUT /settings/price-channel-rule/{id} | 'targetSpreadThresholdPoints' has been renamed to 'initialTargetSpreadThresholdPoints', 'maxSpreadAllowableGapLevelInPointsForSTPOrders' has been renamed to 'maxSpreadAllowableGapLevelInPointsForHedgeOrders', 'enableWarehouseVolumeDepletion' has been renamed to 'enableWarehouseLiquidityDepletion' and 'warehouseVolumeDepletionResyncInterval' has been renamed to 'warehouseLiquidityReplenishmentInterval'. | 
| 1.11 | DELETE /settings/price-channel-rule/{id} | 'targetSpreadThresholdPoints' has been renamed to 'initialTargetSpreadThresholdPoints', 'maxSpreadAllowableGapLevelInPointsForSTPOrders' has been renamed to 'maxSpreadAllowableGapLevelInPointsForHedgeOrders', 'enableWarehouseVolumeDepletion' has been renamed to 'enableWarehouseLiquidityDepletion' and 'warehouseVolumeDepletionResyncInterval' has been renamed to 'warehouseLiquidityReplenishmentInterval'. | 
| 1.10 | GET /risk-trade/order | Query parameter 'autoHedgeGroupId' renamed to 'systematicHedgeGroupId'. | 
| 1.10 | GET /settings/order-routing-mapping | As part of the rename of 'execution-mapping' to 'order-routing-mapping', within the 'order-routing-mapping' field 'executionProfileName' renamed to 'orderRoutingProfileName' and field 'takerIdFilter' renamed to 'takerConnectionIdFilter'. | 
| 1.10 | POST /settings/order-routing-mapping | As part of the rename of 'execution-mapping' to 'order-routing-mapping', within the 'order-routing-mapping' field 'executionProfileName' renamed to 'orderRoutingProfileName' and field 'takerIdFilter' renamed to 'takerConnectionIdFilter'. | 
| 1.10 | GET /settings/order-routing-mapping/{id} | As part of the rename of 'execution-mapping' to 'order-routing-mapping', within the 'order-routing-mapping' field 'executionProfileName' renamed to 'orderRoutingProfileName' and field 'takerIdFilter' renamed to 'takerConnectionIdFilter'. | 
| 1.10 | PATCH /settings/order-routing-mapping/{id} | As part of the rename of 'execution-mapping' to 'order-routing-mapping', within the 'order-routing-mapping' field 'executionProfileName' renamed to 'orderRoutingProfileName' and field 'takerIdFilter' renamed to 'takerConnectionIdFilter'. | 
| 1.10 | PUT /settings/order-routing-mapping/{id} | As part of the rename of 'execution-mapping' to 'order-routing-mapping', within the 'order-routing-mapping' field 'executionProfileName' renamed to 'orderRoutingProfileName' and field 'takerIdFilter' renamed to 'takerConnectionIdFilter'. | 
| 1.10 | DELETE /settings/order-routing-mapping/{id} | As part of the rename of 'execution-mapping' to 'order-routing-mapping', within the 'order-routing-mapping' field 'executionProfileName' renamed to 'orderRoutingProfileName' and field 'takerIdFilter' renamed to 'takerConnectionIdFilter'. | 
| 1.10 | GET /settings/order-routing-profile | As part of the rename of 'execution-profile' to 'order-routing-profile', within the 'order-routing-profile' field 'executionMode' renamed to 'orderRoutingMode', field 'autoHedgeGroup' renamed to 'systematicHedgeGroup', field 'maxTradeVolume' renamed to 'maxOrderQuantity', field 'percentStp' renamed to 'percentForHedge', field 'minStpVolume' renamed to 'minHedgeOrderQuantity', field 'stpStepSize' renamed to 'hedgeOrderStepSize', field 'maxStpPortionDecimalPlaces' renamed to 'maxHedgeOrderQuantityPortionDecimalPlaces', and field 'mirrorHedgePriceChannelRouting' renamed to 'takerStreamRoutingForAsyncHedge'. For field 'orderRoutingMode' values 'A_BOOK', 'B_BOOK', and 'MIRROR_HEDGE' renamed to 'SYNC_HEDGE', 'WAREHOUSE', and 'ASYNC_HEDGE' respectively. | 
| 1.10 | POST /settings/order-routing-profile | As part of the rename of 'execution-profile' to 'order-routing-profile', within the 'order-routing-profile' field 'executionMode' renamed to 'orderRoutingMode', field 'autoHedgeGroup' renamed to 'systematicHedgeGroup', field 'maxTradeVolume' renamed to 'maxOrderQuantity', field 'percentStp' renamed to 'percentForHedge', field 'minStpVolume' renamed to 'minHedgeOrderQuantity', field 'stpStepSize' renamed to 'hedgeOrderStepSize', field 'maxStpPortionDecimalPlaces' renamed to 'maxHedgeOrderQuantityPortionDecimalPlaces', and field 'mirrorHedgePriceChannelRouting' renamed to 'takerStreamRoutingForAsyncHedge'. For field 'orderRoutingMode' values 'A_BOOK', 'B_BOOK', and 'MIRROR_HEDGE' renamed to 'SYNC_HEDGE', 'WAREHOUSE', and 'ASYNC_HEDGE' respectively. | 
| 1.10 | GET /settings/order-routing-profile/{id} | As part of the rename of 'execution-profile' to 'order-routing-profile', within the 'order-routing-profile' field 'executionMode' renamed to 'orderRoutingMode', field 'autoHedgeGroup' renamed to 'systematicHedgeGroup', field 'maxTradeVolume' renamed to 'maxOrderQuantity', field 'percentStp' renamed to 'percentForHedge', field 'minStpVolume' renamed to 'minHedgeOrderQuantity', field 'stpStepSize' renamed to 'hedgeOrderStepSize', field 'maxStpPortionDecimalPlaces' renamed to 'maxHedgeOrderQuantityPortionDecimalPlaces', and field 'mirrorHedgePriceChannelRouting' renamed to 'takerStreamRoutingForAsyncHedge'. For field 'orderRoutingMode' values 'A_BOOK', 'B_BOOK', and 'MIRROR_HEDGE' renamed to 'SYNC_HEDGE', 'WAREHOUSE', and 'ASYNC_HEDGE' respectively. | 
| 1.10 | PATCH /settings/order-routing-profile/{id} | As part of the rename of 'execution-profile' to 'order-routing-profile', within the 'order-routing-profile' field 'executionMode' renamed to 'orderRoutingMode', field 'autoHedgeGroup' renamed to 'systematicHedgeGroup', field 'maxTradeVolume' renamed to 'maxOrderQuantity', field 'percentStp' renamed to 'percentForHedge', field 'minStpVolume' renamed to 'minHedgeOrderQuantity', field 'stpStepSize' renamed to 'hedgeOrderStepSize', field 'maxStpPortionDecimalPlaces' renamed to 'maxHedgeOrderQuantityPortionDecimalPlaces', and field 'mirrorHedgePriceChannelRouting' renamed to 'takerStreamRoutingForAsyncHedge'. For field 'orderRoutingMode' values 'A_BOOK', 'B_BOOK', and 'MIRROR_HEDGE' renamed to 'SYNC_HEDGE', 'WAREHOUSE', and 'ASYNC_HEDGE' respectively. | 
| 1.10 | PUT /settings/order-routing-profile/{id} | As part of the rename of 'execution-profile' to 'order-routing-profile', within the 'order-routing-profile' field 'executionMode' renamed to 'orderRoutingMode', field 'autoHedgeGroup' renamed to 'systematicHedgeGroup', field 'maxTradeVolume' renamed to 'maxOrderQuantity', field 'percentStp' renamed to 'percentForHedge', field 'minStpVolume' renamed to 'minHedgeOrderQuantity', field 'stpStepSize' renamed to 'hedgeOrderStepSize', field 'maxStpPortionDecimalPlaces' renamed to 'maxHedgeOrderQuantityPortionDecimalPlaces', and field 'mirrorHedgePriceChannelRouting' renamed to 'takerStreamRoutingForAsyncHedge'. For field 'orderRoutingMode' values 'A_BOOK', 'B_BOOK', and 'MIRROR_HEDGE' renamed to 'SYNC_HEDGE', 'WAREHOUSE', and 'ASYNC_HEDGE' respectively. | 
| 1.10 | DELETE /settings/order-routing-profile/{id} | As part of the rename of 'execution-profile' to 'order-routing-profile', within the 'order-routing-profile' field 'executionMode' renamed to 'orderRoutingMode', field 'autoHedgeGroup' renamed to 'systematicHedgeGroup', field 'maxTradeVolume' renamed to 'maxOrderQuantity', field 'percentStp' renamed to 'percentForHedge', field 'minStpVolume' renamed to 'minHedgeOrderQuantity', field 'stpStepSize' renamed to 'hedgeOrderStepSize', field 'maxStpPortionDecimalPlaces' renamed to 'maxHedgeOrderQuantityPortionDecimalPlaces', and field 'mirrorHedgePriceChannelRouting' renamed to 'takerStreamRoutingForAsyncHedge'. For field 'orderRoutingMode' values 'A_BOOK', 'B_BOOK', and 'MIRROR_HEDGE' renamed to 'SYNC_HEDGE', 'WAREHOUSE', and 'ASYNC_HEDGE' respectively. | 
| 1.10 | GET /settings/systematic-hedge-trade-profile | auto-hedge-profile renamed to systematic-hedge-profile | 
| 1.10 | POST /settings/systematic-hedge-trade-profile | auto-hedge-profile renamed to systematic-hedge-profile | 
| 1.10 | GET /settings/systematic-hedge-trade-profile/{id} | auto-hedge-profile renamed to systematic-hedge-profile | 
| 1.10 | PATCH /settings/systematic-hedge-trade-profile/{id} | auto-hedge-profile renamed to systematic-hedge-profile | 
| 1.10 | PUT /settings/systematic-hedge-trade-profile/{id} | auto-hedge-profile renamed to systematic-hedge-profile | 
| 1.10 | DELETE /settings/systematic-hedge-trade-profile/{id} | auto-hedge-profile renamed to systematic-hedge-profile | 
| 1.10 | GET /settings/systematic-hedging-profile | auto-hedge-group renamed to systematic-hedge-group | 
| 1.10 | POST /settings/systematic-hedging-profile | auto-hedge-group renamed to systematic-hedge-group | 
| 1.10 | GET /settings/systematic-hedging-profile/{id} | auto-hedge-group renamed to systematic-hedge-group | 
| 1.10 | PATCH /settings/systematic-hedging-profile/{id} | auto-hedge-group renamed to systematic-hedge-group | 
| 1.10 | PUT /settings/systematic-hedging-profile/{id} | auto-hedge-group renamed to systematic-hedge-group | 
| 1.10 | DELETE /settings/systematic-hedging-profile/{id} | auto-hedge-group renamed to systematic-hedge-group | 
| 1.10 | GET /settings/systematic-hedging-profile/{profileId}/buckets | As part of the rename of 'auto-hedge-group/{groupId}/buckets' to 'systematic-hedge-group/{groupId}/buckets',  within the bucket representation field 'autoHedgeMode' renamed to 'systematicHedgeMode', and field 'autoHedgeSessionProfileName' renamed to 'systematicHedgeSessionProfileName'. For field 'systematicHedgeMode', value 'STP' renamed to 'HEDGE'. | 
| 1.10 | POST /settings/systematic-hedging-profile/{profileId}/buckets | As part of the rename of 'auto-hedge-group/{groupId}/buckets' to 'systematic-hedge-group/{groupId}/buckets',  within the bucket representation field 'autoHedgeMode' renamed to 'systematicHedgeMode', and field 'autoHedgeSessionProfileName' renamed to 'systematicHedgeSessionProfileName'. For field 'systematicHedgeMode', value 'STP' renamed to 'HEDGE'. | 
| 1.10 | GET /settings/systematic-hedging-profile/{profileId}/buckets/{id} | As part of the rename of 'auto-hedge-group/{groupId}/buckets' to 'systematic-hedge-group/{groupId}/buckets',  within the bucket representation field 'autoHedgeMode' renamed to 'systematicHedgeMode', and field 'autoHedgeSessionProfileName' renamed to 'systematicHedgeSessionProfileName'. For field 'systematicHedgeMode', value 'STP' renamed to 'HEDGE'. | 
| 1.10 | PATCH /settings/systematic-hedging-profile/{profileId}/buckets/{id} | As part of the rename of 'auto-hedge-group/{groupId}/buckets' to 'systematic-hedge-group/{groupId}/buckets',  within the bucket representation field 'autoHedgeMode' renamed to 'systematicHedgeMode', and field 'autoHedgeSessionProfileName' renamed to 'systematicHedgeSessionProfileName'. For field 'systematicHedgeMode', value 'STP' renamed to 'HEDGE'. | 
| 1.10 | PUT /settings/systematic-hedging-profile/{profileId}/buckets/{id} | As part of the rename of 'auto-hedge-group/{groupId}/buckets' to 'systematic-hedge-group/{groupId}/buckets',  within the bucket representation field 'autoHedgeMode' renamed to 'systematicHedgeMode', and field 'autoHedgeSessionProfileName' renamed to 'systematicHedgeSessionProfileName'. For field 'systematicHedgeMode', value 'STP' renamed to 'HEDGE'. | 
| 1.10 | DELETE /settings/systematic-hedging-profile/{profileId}/buckets/{id} | As part of the rename of 'auto-hedge-group/{groupId}/buckets' to 'systematic-hedge-group/{groupId}/buckets',  within the bucket representation field 'autoHedgeMode' renamed to 'systematicHedgeMode', and field 'autoHedgeSessionProfileName' renamed to 'systematicHedgeSessionProfileName'. For field 'systematicHedgeMode', value 'STP' renamed to 'HEDGE'. | 
| 1.10 | PATCH /systematic-hedge-portfolio/{portfolioId}/buckets/{bucketId} | Field 'autoHedgeDisabledBySessionProfile' renamed 'systematicHedgeDisabledBySessionProfile'. | 
| 1.10 | GET /taker | subscribedSymbolsOnly query param no longer supported. To get subscribed symbols instead query api/rest/quotes with subscribedSymbolsOnly = true | 
| 1.10 | GET /taker/{id}/taker-symbols | subscribedSymbolsOnly query param no longer supported. To get subscribed symbols instead query api/rest/quotes with subscribedSymbolsOnly = true | 
| 1.09 | GET /margin-account/{id}/trade/order | Field 'requestedPrice' was mandatory, and a value of 0 indicated no requested price, but it is now optional, and the absence of the field now indicates no requested price. | 
| 1.09 | GET /margin-account/{id}/trade/order/{requestNewId} | Field 'requestedPrice' was mandatory, and a value of 0 indicated no requested price, but it is now optional, and the absence of the field now indicates no requested price. | 
| 1.09 | GET /risk-trade/multileg-order/{requestNewId} | Field 'requestedPrice' was mandatory, and a value of 0 indicated no requested price, but it is now optional, and the absence of the field now indicates no requested price. | 
| 1.09 | GET /risk-trade/order | Field 'requestedPrice' was mandatory, and a value of 0 indicated no requested price, but it is now optional, and the absence of the field now indicates no requested price. | 
| 1.09 | GET /settings/price-channel-rule | MakerIds has been renamed and restructured into maker pools, which are available from 'settings/maker-pools' | 
| 1.09 | POST /settings/price-channel-rule | MakerIds has been renamed and restructured into maker pools, which are available from 'settings/maker-pools' | 
| 1.09 | GET /settings/price-channel-rule/{id} | MakerIds has been renamed and restructured into maker pools, which are available from 'settings/maker-pools' | 
| 1.09 | PATCH /settings/price-channel-rule/{id} | MakerIds has been renamed and restructured into maker pools, which are available from 'settings/maker-pools' | 
| 1.09 | PUT /settings/price-channel-rule/{id} | MakerIds has been renamed and restructured into maker pools, which are available from 'settings/maker-pools' | 
| 1.09 | DELETE /settings/price-channel-rule/{id} | MakerIds has been renamed and restructured into maker pools, which are available from 'settings/maker-pools' | 
| 1.09 | GET /settings/systematic-hedge-trade-profile | Add the capability to define a hedge percentage for each tip type | 
| 1.09 | POST /settings/systematic-hedge-trade-profile | Add the capability to define a hedge percentage for each tip type | 
| 1.09 | GET /settings/systematic-hedge-trade-profile/{id} | Add the capability to define a hedge percentage for each tip type | 
| 1.09 | PATCH /settings/systematic-hedge-trade-profile/{id} | Add the capability to define a hedge percentage for each tip type | 
| 1.09 | PUT /settings/systematic-hedge-trade-profile/{id} | Add the capability to define a hedge percentage for each tip type | 
| 1.09 | DELETE /settings/systematic-hedge-trade-profile/{id} | Add the capability to define a hedge percentage for each tip type | 
| 1.07 | GET /settings/systematic-hedging-profile/{profileId}/buckets | Convert autoHedgeEnabled to autoHedgeMode | 
| 1.07 | POST /settings/systematic-hedging-profile/{profileId}/buckets | Convert autoHedgeEnabled to autoHedgeMode | 
| 1.07 | GET /settings/systematic-hedging-profile/{profileId}/buckets/{id} | Convert autoHedgeEnabled to autoHedgeMode | 
| 1.07 | PATCH /settings/systematic-hedging-profile/{profileId}/buckets/{id} | Convert autoHedgeEnabled to autoHedgeMode | 
| 1.07 | PUT /settings/systematic-hedging-profile/{profileId}/buckets/{id} | Convert autoHedgeEnabled to autoHedgeMode | 
| 1.07 | DELETE /settings/systematic-hedging-profile/{profileId}/buckets/{id} | Convert autoHedgeEnabled to autoHedgeMode | 
| 1.06 | GET /settings/margin-taker-login-account | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | POST /settings/margin-taker-login-account | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | GET /settings/margin-taker-login-account/{id} | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | PATCH /settings/margin-taker-login-account/{id} | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | PUT /settings/margin-taker-login-account/{id} | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | DELETE /settings/margin-taker-login-account/{id} | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | GET settings/margin-adapter-account | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | GET settings/margin-adapter-account/{id} | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | PATCH settings/margin-adapter-account/{id} | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | PUT settings/margin-adapter-account/{id} | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | POST settings/margin-adapter-account | Margin accounts changed over to use risk and account profile system. | 
| 1.06 | DELETE settings/margin-adapter-account/{id} | Margin accounts changed over to use risk and account profile system. | 
| 1.04 | GET /quotes | 'includeQuotesFromDisabledSides' renamed to 'includeDisabledQuotes' due to individual quotes being disabled through quote deactivation. | 
| 1.03 | GET /settings/price-channel-rule | PriceReporting values 'EXECUTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS' renamed to 'EXECUTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS' respectively. Volume band spreads can be ignored using the existing values 'EXECUTED_PLUS_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_CORE_AND_MAKER_SPREADS'.  | 
| 1.03 | POST /settings/price-channel-rule | PriceReporting values 'EXECUTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS' renamed to 'EXECUTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS' respectively. Volume band spreads can be ignored using the existing values 'EXECUTED_PLUS_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_CORE_AND_MAKER_SPREADS'.  | 
| 1.03 | GET /settings/price-channel-rule/{id} | PriceReporting values 'EXECUTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS' renamed to 'EXECUTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS' respectively. Volume band spreads can be ignored using the existing values 'EXECUTED_PLUS_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_CORE_AND_MAKER_SPREADS'.  | 
| 1.03 | PATCH /settings/price-channel-rule/{id} | PriceReporting values 'EXECUTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS' renamed to 'EXECUTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS' respectively. Volume band spreads can be ignored using the existing values 'EXECUTED_PLUS_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_CORE_AND_MAKER_SPREADS'.  | 
| 1.03 | PUT /settings/price-channel-rule/{id} | PriceReporting values 'EXECUTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS' renamed to 'EXECUTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS' respectively. Volume band spreads can be ignored using the existing values 'EXECUTED_PLUS_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_CORE_AND_MAKER_SPREADS'.  | 
| 1.03 | DELETE /settings/price-channel-rule/{id} | PriceReporting values 'EXECUTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_CORE_AND_MAKER_SPREADS' renamed to 'EXECUTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_APPLIED_MIN_VOLUME_BAND_CORE_AND_MAKER_SPREADS' respectively. Volume band spreads can be ignored using the existing values 'EXECUTED_PLUS_CORE_AND_MAKER_SPREADS', 'REQUESTED_PLUS_CORE_AND_MAKER_SPREADS', and 'MATCHED_PLUS_CORE_AND_MAKER_SPREADS'.  | 
| 1.01 | POST /margin-account/{id}/ledger | Change 'type' member to use correct CAPS_CASE_NAMES | 
| 1.01 | POST /margin-account/{id}/ledger | Change 'type' member to use correct CAPS_CASE_NAMES | 
| 1.01 | GET /margin-account/{id}/positions | unrealizedPnLInQuoteCurrency renamed to unrealizedPnLInTermCurrency and floatingPnLInQuoteCurrency renamed to floatingPnLInTermCurrency | 
| 1.01 | PATCH /margin-account/{id}/trade/order/{requestNewId} | 'requestNewId' removed as parameter from request body params, due to being a path parameter. Success response now contains the JsonOrder matching the 'requestNewId'. | 
| 1.01 | PATCH /risk-trade/order/{requestNewId} | 'requestNewId' removed as parameter from request body params, due to being a path parameter. Success response now contains the JsonOrder matching the 'requestNewId'. | 


## New Endpoints 

| REST Version | Endpoint | 
| ------------ | -------- | 
| 1.39 | GET /settings/marginplus-margin-profile | 
| 1.39 | POST /settings/marginplus-margin-profile | 
| 1.39 | GET /settings/marginplus-margin-profile/{id} | 
| 1.39 | PATCH /settings/marginplus-margin-profile/{id} | 
| 1.39 | PUT /settings/marginplus-margin-profile/{id} | 
| 1.39 | DELETE /settings/marginplus-margin-profile/{id} | 
| 1.39 | GET /settings/marginplus-symbol-permission-profile | 
| 1.39 | POST /settings/marginplus-symbol-permission-profile | 
| 1.39 | GET /settings/marginplus-symbol-permission-profile/{id} | 
| 1.39 | PATCH /settings/marginplus-symbol-permission-profile/{id} | 
| 1.39 | PUT /settings/marginplus-symbol-permission-profile/{id} | 
| 1.39 | DELETE /settings/marginplus-symbol-permission-profile/{id} | 
| 1.38 | GET /portfolio/{id}/layered-currency-hedges | 
| 1.37 | GET /event-schedule/active | 
| 1.37 | POST /event-schedule/manual | 
| 1.37 | GET /event-schedule/manual | 
| 1.37 | DELETE /event-schedule/manual/{id} | 
| 1.37 | GET /portfolio/{id}/layered-position-hedges | 
| 1.37 | GET /settings/marginplus-swaps-profile | 
| 1.37 | POST /settings/marginplus-swaps-profile | 
| 1.37 | GET /settings/marginplus-swaps-profile/{id} | 
| 1.37 | PATCH /settings/marginplus-swaps-profile/{id} | 
| 1.37 | PUT /settings/marginplus-swaps-profile/{id} | 
| 1.37 | DELETE /settings/marginplus-swaps-profile/{id} | 
| 1.37 | POST /auth/password/change | 
| 1.36 | POST /marginplus-account-admin/restore/{accountId} | 
| 1.36 | DELETE /marginplus-account-admin/{accountId} | 
| 1.35 | POST /marginplus-account/{id}/trade/orders | 
| 1.35 | DELETE /marginplus-account/{id}/trade/orders/{orderId} | 
| 1.35 | PATCH /marginplus-account/{id}/trade/orders/{orderId} | 
| 1.35 | PUT /marginplus-account/{id}/trade/positions/{positionId} | 
| 1.35 | PATCH /marginplus-account/{id}/trade/positions/{positionId} | 
| 1.35 | GET /position-change | 
| 1.35 | POST /rfq-pause-quoting | 
| 1.35 | POST /rfq-resume-quoting | 
| 1.35 | GET /marginplus-account/{id}/orders | 
| 1.35 | GET /marginplus-account/{id}/positions | 
| 1.34 | POST /rfq-cancel-dealer-intervention | 
| 1.34 | GET /marginplus-account/{id}/state | 
| 1.33 | GET /user-settings | 
| 1.33 | PUT /user-settings | 
| 1.32 | GET /settings/permission-groups | 
| 1.32 | POST /settings/permission-groups | 
| 1.32 | GET /settings/permission-groups/{id} | 
| 1.32 | PATCH /settings/permission-groups/{id} | 
| 1.32 | PUT /settings/permission-groups/{id} | 
| 1.32 | DELETE /settings/permission-groups/{id} | 
| 1.32 | GET /marginplus-account/events | 
| 1.31 | GET /settings/broker/{brokerId}/gap-level-mapping | 
| 1.31 | POST /settings/broker/{brokerId}/gap-level-mapping | 
| 1.31 | GET /settings/broker/{brokerId}/gap-level-mapping/{id} | 
| 1.31 | PATCH /settings/broker/{brokerId}/gap-level-mapping/{id} | 
| 1.31 | PUT /settings/broker/{brokerId}/gap-level-mapping/{id} | 
| 1.31 | DELETE /settings/broker/{brokerId}/gap-level-mapping/{id} | 
| 1.31 | GET /settings/broker/{brokerId}/gap-level-profile | 
| 1.31 | POST /settings/broker/{brokerId}/gap-level-profile | 
| 1.31 | GET /settings/broker/{brokerId}/gap-level-profile/{id} | 
| 1.31 | PATCH /settings/broker/{brokerId}/gap-level-profile/{id} | 
| 1.31 | PUT /settings/broker/{brokerId}/gap-level-profile/{id} | 
| 1.31 | DELETE /settings/broker/{brokerId}/gap-level-profile/{id} | 
| 1.31 | GET /settings/gap-level-mapping | 
| 1.31 | POST /settings/gap-level-mapping | 
| 1.31 | GET /settings/gap-level-mapping/profiles | 
| 1.31 | POST /settings/gap-level-mapping/profiles | 
| 1.31 | GET /settings/gap-level-mapping/profiles/{id} | 
| 1.31 | PATCH /settings/gap-level-mapping/profiles/{id} | 
| 1.31 | PUT /settings/gap-level-mapping/profiles/{id} | 
| 1.31 | DELETE /settings/gap-level-mapping/profiles/{id} | 
| 1.31 | GET /settings/gap-level-mapping/profiles/{profileId}/settings | 
| 1.31 | POST /settings/gap-level-mapping/profiles/{profileId}/settings | 
| 1.31 | GET /settings/gap-level-mapping/profiles/{profileId}/settings/{id} | 
| 1.31 | PATCH /settings/gap-level-mapping/profiles/{profileId}/settings/{id} | 
| 1.31 | PUT /settings/gap-level-mapping/profiles/{profileId}/settings/{id} | 
| 1.31 | DELETE /settings/gap-level-mapping/profiles/{profileId}/settings/{id} | 
| 1.31 | GET /settings/gap-level-mapping/{id} | 
| 1.31 | PATCH /settings/gap-level-mapping/{id} | 
| 1.31 | PUT /settings/gap-level-mapping/{id} | 
| 1.31 | DELETE /settings/gap-level-mapping/{id} | 
| 1.31 | GET /settings/gap-level-profile | 
| 1.31 | POST /settings/gap-level-profile | 
| 1.31 | GET /settings/gap-level-profile/{id} | 
| 1.31 | PATCH /settings/gap-level-profile/{id} | 
| 1.31 | PUT /settings/gap-level-profile/{id} | 
| 1.31 | DELETE /settings/gap-level-profile/{id} | 
| 1.31 | GET /settings/symbol-display-settings | 
| 1.31 | POST /settings/symbol-display-settings | 
| 1.31 | GET /settings/symbol-display-settings/{id} | 
| 1.31 | PATCH /settings/symbol-display-settings/{id} | 
| 1.31 | PUT /settings/symbol-display-settings/{id} | 
| 1.31 | DELETE /settings/symbol-display-settings/{id} | 
| 1.31 | DELETE /marginplus-account-admin/user/{id} | 
| 1.31 | GET /marginplus-account-admin/user | 
| 1.31 | GET /marginplus-account-admin/user/{id} | 
| 1.31 | POST /marginplus-account-admin/user | 
| 1.30 | DELETE /marginplus-account-admin/user/{id}/mfa_methods | 
| 1.26 | POST /marginplus-account-admin/command/notify-account-email-changed | 
| 1.26 | POST /marginplus-account/{id}/adjustment-ticket | 
| 1.26 | PUT /marginplus-account/{id}/adjustment-ticket/{ticketId} | 
| 1.25 | GET /marginplus-account-admin/account-group-info/ | 
| 1.25 | GET /marginplus-account-admin/account-group-info/{groupId} | 
| 1.25 | GET /portfolio/{id}/component-risk-positions | 
| 1.25 | POST /portfolio/{id}/component-risk-systematic-hedge-module/action | 
| 1.25 | GET /settings/index-instrument-definitions | 
| 1.25 | POST /settings/index-instrument-definitions | 
| 1.25 | GET /settings/index-instrument-definitions/{id} | 
| 1.25 | PATCH /settings/index-instrument-definitions/{id} | 
| 1.25 | PUT /settings/index-instrument-definitions/{id} | 
| 1.25 | DELETE /settings/index-instrument-definitions/{id} | 
| 1.25 | GET /settings/order-routing-mapping/profiles | 
| 1.25 | POST /settings/order-routing-mapping/profiles | 
| 1.25 | GET /settings/order-routing-mapping/profiles/{id} | 
| 1.25 | PATCH /settings/order-routing-mapping/profiles/{id} | 
| 1.25 | PUT /settings/order-routing-mapping/profiles/{id} | 
| 1.25 | DELETE /settings/order-routing-mapping/profiles/{id} | 
| 1.25 | GET /settings/order-routing-mapping/profiles/{profileId}/settings | 
| 1.25 | POST /settings/order-routing-mapping/profiles/{profileId}/settings | 
| 1.25 | GET /settings/order-routing-mapping/profiles/{profileId}/settings/{id} | 
| 1.25 | PATCH /settings/order-routing-mapping/profiles/{profileId}/settings/{id} | 
| 1.25 | PUT /settings/order-routing-mapping/profiles/{profileId}/settings/{id} | 
| 1.25 | DELETE /settings/order-routing-mapping/profiles/{profileId}/settings/{id} | 
| 1.25 | GET /marginplus-account/{id}/ledger | 
| 1.23 | POST /maker-admin/killswitch/{commandId} | 
| 1.23 | GET /marginplus-account/statement | 
| 1.21 | POST /margin-account/{id}/trade/multileg-order | 
| 1.21 | GET /margin-account/{id}/trade/multileg-order | 
| 1.21 | GET /margin-account/{id}/trade/multileg-order/{requestNewId} | 
| 1.21 | GET /margin-account/{id}/trade/multileg-quotes | 
| 1.21 | GET /marginplus-account-admin/taker-stream-symbols | 
| 1.21 | POST /marginplus-account/{id}/ledger | 
| 1.21 | POST /marginplus-account/{id}/ledger | 
| 1.21 | GET /marginplus-account/{id}/taker-symbols | 
| 1.21 | GET /marginplus-account/{id}/trade/quotes | 
| 1.21 | GET /multileg-quotes | 
| 1.21 | POST /rfq-cancel-portfolio | 
| 1.21 | POST /rfq-cancel-taker | 
| 1.21 | POST /rfq-request-portfolio | 
| 1.21 | POST /rfq-request-taker | 
| 1.21 | POST /risk-trade/multileg-order | 
| 1.21 | GET /settings/marginplus-account | 
| 1.21 | POST /settings/marginplus-account | 
| 1.21 | GET /settings/marginplus-account-group | 
| 1.21 | POST /settings/marginplus-account-group | 
| 1.21 | GET /settings/marginplus-account-group/{id} | 
| 1.21 | PATCH /settings/marginplus-account-group/{id} | 
| 1.21 | PUT /settings/marginplus-account-group/{id} | 
| 1.21 | DELETE /settings/marginplus-account-group/{id} | 
| 1.21 | GET /settings/marginplus-account/{id} | 
| 1.21 | PATCH /settings/marginplus-account/{id} | 
| 1.21 | PUT /settings/marginplus-account/{id} | 
| 1.21 | GET /settings/marginplus-spread-group-profile | 
| 1.21 | POST /settings/marginplus-spread-group-profile | 
| 1.21 | GET /settings/marginplus-spread-group-profile/{id} | 
| 1.21 | PATCH /settings/marginplus-spread-group-profile/{id} | 
| 1.21 | PUT /settings/marginplus-spread-group-profile/{id} | 
| 1.21 | DELETE /settings/marginplus-spread-group-profile/{id} | 
| 1.21 | GET /marginplus-account | 
| 1.21 | GET /marginplus-account/{id} | 
| 1.20 | GET /portfolio/{id}/passive-hedge-positions | 
| 1.20 | GET /settings/margin-benchmark-rate | 
| 1.20 | POST /settings/margin-benchmark-rate | 
| 1.20 | GET /settings/margin-benchmark-rate/{currency} | 
| 1.20 | PATCH /settings/margin-benchmark-rate/{currency} | 
| 1.20 | PUT /settings/margin-benchmark-rate/{currency} | 
| 1.20 | DELETE /settings/margin-benchmark-rate/{currency} | 
| 1.19 | GET /portfolio/{id}/asset-positions | 
| 1.19 | GET /portfolio/{id}/positions | 
| 1.19 | GET /portfolio/{id}/skew-positions | 
| 1.19 | GET /settings/skew-profile | 
| 1.19 | POST /settings/skew-profile | 
| 1.19 | GET /settings/skew-profile/{id} | 
| 1.19 | PATCH /settings/skew-profile/{id} | 
| 1.19 | PUT /settings/skew-profile/{id} | 
| 1.19 | DELETE /settings/skew-profile/{id} | 
| 1.19 | GET /settings/skew-profile/{profileId}/rules | 
| 1.19 | POST /settings/skew-profile/{profileId}/rules | 
| 1.19 | GET /settings/skew-profile/{profileId}/rules/{id} | 
| 1.19 | PATCH /settings/skew-profile/{profileId}/rules/{id} | 
| 1.19 | PUT /settings/skew-profile/{profileId}/rules/{id} | 
| 1.19 | DELETE /settings/skew-profile/{profileId}/rules/{id} | 
| 1.18 | GET /pending-risk-checks | 
| 1.18 | POST /pending-risk-checks/{id}/action/finalize | 
| 1.18 | PATCH /pricing-algo-settings | 
| 1.18 | GET /pricing-algo-settings | 
| 1.17 | GET /portfolio/{id}/currency-positions | 
| 1.17 | GET /settings/broker/{brokerId}/order-routing-mapping | 
| 1.17 | POST /settings/broker/{brokerId}/order-routing-mapping | 
| 1.17 | GET /settings/broker/{brokerId}/order-routing-mapping/{id} | 
| 1.17 | PATCH /settings/broker/{brokerId}/order-routing-mapping/{id} | 
| 1.17 | PUT /settings/broker/{brokerId}/order-routing-mapping/{id} | 
| 1.17 | DELETE /settings/broker/{brokerId}/order-routing-mapping/{id} | 
| 1.17 | GET /settings/broker/{brokerId}/order-routing-profile | 
| 1.17 | POST /settings/broker/{brokerId}/order-routing-profile | 
| 1.17 | GET /settings/broker/{brokerId}/order-routing-profile/{id} | 
| 1.17 | PATCH /settings/broker/{brokerId}/order-routing-profile/{id} | 
| 1.17 | PUT /settings/broker/{brokerId}/order-routing-profile/{id} | 
| 1.17 | DELETE /settings/broker/{brokerId}/order-routing-profile/{id} | 
| 1.17 | GET /settings/broker/{brokerId}/portfolio | 
| 1.17 | POST /settings/broker/{brokerId}/portfolio | 
| 1.17 | GET /settings/broker/{brokerId}/portfolio/{id} | 
| 1.17 | PATCH /settings/broker/{brokerId}/portfolio/{id} | 
| 1.17 | PUT /settings/broker/{brokerId}/portfolio/{id} | 
| 1.17 | DELETE /settings/broker/{brokerId}/portfolio/{id} | 
| 1.16 | POST /portfolio/{id}/asset-systematic-hedge-module/action | 
| 1.16 | POST /portfolio/{id}/currency-systematic-hedge-module/action | 
| 1.14 | GET /portfolio | 
| 1.14 | GET /settings/portfolio | 
| 1.14 | POST /settings/portfolio | 
| 1.14 | GET /settings/portfolio/{id} | 
| 1.14 | PATCH /settings/portfolio/{id} | 
| 1.14 | PUT /settings/portfolio/{id} | 
| 1.14 | DELETE /settings/portfolio/{id} | 
| 1.13 | GET /settings/maker-stream-rules | 
| 1.13 | POST /settings/maker-stream-rules | 
| 1.13 | GET /settings/maker-stream-rules/{id} | 
| 1.13 | PATCH /settings/maker-stream-rules/{id} | 
| 1.13 | PUT /settings/maker-stream-rules/{id} | 
| 1.13 | DELETE /settings/maker-stream-rules/{id} | 
| 1.13 | GET /settings/margin-entity-account | 
| 1.13 | POST /settings/margin-entity-account | 
| 1.13 | GET /settings/margin-entity-account/{id} | 
| 1.13 | PATCH /settings/margin-entity-account/{id} | 
| 1.13 | PUT /settings/margin-entity-account/{id} | 
| 1.13 | DELETE /settings/margin-entity-account/{id} | 
| 1.12 | GET /entity | 
| 1.12 | GET /entity-currency-exposure | 
| 1.12 | PUT /entity/{id} | 
| 1.12 | GET /organization | 
| 1.12 | PUT /organization/{id} | 
| 1.10 | GET /systematic-hedge-portfolio/{id}/buckets | 
| 1.09 | GET /settings/maker-pools | 
| 1.09 | POST /settings/maker-pools | 
| 1.09 | GET /settings/maker-pools/{id} | 
| 1.09 | PATCH /settings/maker-pools/{id} | 
| 1.09 | PUT /settings/maker-pools/{id} | 
| 1.09 | DELETE /settings/maker-pools/{id} | 
| 1.09 | GET /settings/margin-commission-profile | 
| 1.09 | POST /settings/margin-commission-profile | 
| 1.09 | GET /settings/margin-commission-profile/{id} | 
| 1.09 | PATCH /settings/margin-commission-profile/{id} | 
| 1.09 | PUT /settings/margin-commission-profile/{id} | 
| 1.09 | DELETE /settings/margin-commission-profile/{id} | 
| 1.09 | GET /settings/margin-conversion-rate-profile | 
| 1.09 | POST /settings/margin-conversion-rate-profile | 
| 1.09 | GET /settings/margin-conversion-rate-profile/{id} | 
| 1.09 | PATCH /settings/margin-conversion-rate-profile/{id} | 
| 1.09 | PUT /settings/margin-conversion-rate-profile/{id} | 
| 1.09 | DELETE /settings/margin-conversion-rate-profile/{id} | 
| 1.09 | GET /settings/margin-profile | 
| 1.09 | POST /settings/margin-profile | 
| 1.09 | GET /settings/margin-profile/{id} | 
| 1.09 | PATCH /settings/margin-profile/{id} | 
| 1.09 | PUT /settings/margin-profile/{id} | 
| 1.09 | DELETE /settings/margin-profile/{id} | 
| 1.09 | GET /settings/margin-swaps-profile | 
| 1.09 | POST /settings/margin-swaps-profile | 
| 1.09 | GET /settings/margin-swaps-profile/{id} | 
| 1.09 | PATCH /settings/margin-swaps-profile/{id} | 
| 1.09 | PUT /settings/margin-swaps-profile/{id} | 
| 1.09 | DELETE /settings/margin-swaps-profile/{id} | 
| 1.09 | GET /settings/price-channel-rule/profiles | 
| 1.09 | POST /settings/price-channel-rule/profiles | 
| 1.09 | GET /settings/price-channel-rule/profiles/{id} | 
| 1.09 | PATCH /settings/price-channel-rule/profiles/{id} | 
| 1.09 | PUT /settings/price-channel-rule/profiles/{id} | 
| 1.09 | DELETE /settings/price-channel-rule/profiles/{id} | 
| 1.09 | GET /settings/price-channel-rule/profiles/{profileId}/settings | 
| 1.09 | POST /settings/price-channel-rule/profiles/{profileId}/settings | 
| 1.09 | GET /settings/price-channel-rule/profiles/{profileId}/settings/{id} | 
| 1.09 | PATCH /settings/price-channel-rule/profiles/{profileId}/settings/{id} | 
| 1.09 | PUT /settings/price-channel-rule/profiles/{profileId}/settings/{id} | 
| 1.09 | DELETE /settings/price-channel-rule/profiles/{profileId}/settings/{id} | 
| 1.08 | POST /cfd-dividend | 
| 1.08 | POST /cfd-split | 
| 1.06 | GET /settings/margin-account-profile | 
| 1.06 | POST /settings/margin-account-profile | 
| 1.06 | GET /settings/margin-account-profile/{id} | 
| 1.06 | PATCH /settings/margin-account-profile/{id} | 
| 1.06 | PUT /settings/margin-account-profile/{id} | 
| 1.06 | DELETE /settings/margin-account-profile/{id} | 
| 1.06 | GET /settings/margin-risk-profile | 
| 1.06 | POST /settings/margin-risk-profile | 
| 1.06 | GET /settings/margin-risk-profile/{id} | 
| 1.06 | PATCH /settings/margin-risk-profile/{id} | 
| 1.06 | PUT /settings/margin-risk-profile/{id} | 
| 1.06 | DELETE /settings/margin-risk-profile/{id} | 
| 1.06 | GET /settings/systematic-hedge-trade-profile | 
| 1.06 | POST /settings/systematic-hedge-trade-profile | 
| 1.06 | GET /settings/systematic-hedge-trade-profile/{id} | 
| 1.06 | PATCH /settings/systematic-hedge-trade-profile/{id} | 
| 1.06 | PUT /settings/systematic-hedge-trade-profile/{id} | 
| 1.06 | DELETE /settings/systematic-hedge-trade-profile/{id} | 
| 1.05 | GET /currency-exposure | 
| 1.05 | GET adapter-currency-exposure | 
| 1.03 | GET /settings/margin-taker-login-account | 
| 1.03 | POST /settings/margin-taker-login-account | 
| 1.03 | GET /settings/margin-taker-login-account/{id} | 
| 1.03 | PATCH /settings/margin-taker-login-account/{id} | 
| 1.03 | PUT /settings/margin-taker-login-account/{id} | 
| 1.03 | DELETE /settings/margin-taker-login-account/{id} | 
| 1.03 | GET settings/margin-adapter-account | 
| 1.03 | GET settings/margin-adapter-account/{id} | 
| 1.03 | PATCH settings/margin-adapter-account/{id} | 
| 1.03 | PUT settings/margin-adapter-account/{id} | 
| 1.03 | POST settings/margin-adapter-account | 
| 1.03 | DELETE settings/margin-adapter-account/{id} | 
| 1.02 | GET /settings/price-channel-rule | 
| 1.02 | POST /settings/price-channel-rule | 
| 1.02 | GET /settings/price-channel-rule/{id} | 
| 1.02 | PATCH /settings/price-channel-rule/{id} | 
| 1.02 | PUT /settings/price-channel-rule/{id} | 
| 1.02 | DELETE /settings/price-channel-rule/{id} | 
| 1.01 | GET /core-symbol | 
| 1.01 | GET /margin-account-admin/{id}/taker-symbols | 
| 1.01 | GET /settings/systematic-hedging-profile | 
| 1.01 | POST /settings/systematic-hedging-profile | 
| 1.01 | GET /settings/systematic-hedging-profile/{id} | 
| 1.01 | PATCH /settings/systematic-hedging-profile/{id} | 
| 1.01 | PUT /settings/systematic-hedging-profile/{id} | 
| 1.01 | DELETE /settings/systematic-hedging-profile/{id} | 
| 1.01 | GET /settings/systematic-hedging-profile/{profileId}/buckets | 
| 1.01 | POST /settings/systematic-hedging-profile/{profileId}/buckets | 
| 1.01 | GET /settings/systematic-hedging-profile/{profileId}/buckets/{id} | 
| 1.01 | PATCH /settings/systematic-hedging-profile/{profileId}/buckets/{id} | 
| 1.01 | PUT /settings/systematic-hedging-profile/{profileId}/buckets/{id} | 
| 1.01 | DELETE /settings/systematic-hedging-profile/{profileId}/buckets/{id} | 
| 1.01 | GET /systematic-hedge-portfolio | 
| 1.01 | PATCH /systematic-hedge-portfolio/{portfolioId}/all-buckets | 
| 1.01 | PATCH /systematic-hedge-portfolio/{portfolioId}/buckets/{bucketId} | 
| 1.01 | GET /taker | 
| 1.01 | GET /taker/{id}/taker-symbols | 
| 1.01 | GET settings/margin-account | 
| 1.01 | GET settings/margin-account/{id} | 
| 1.01 | PATCH settings/margin-account/{id} | 
| 1.01 | PUT settings/margin-account/{id} | 
| 1.01 | POST settings/margin-account | 
| 1.01 | DELETE settings/margin-account/{id} | 
| 1.01 | GET /margin-account/{id}/ledger | 
| 1.01 | PUT /marginplus-account-admin/user/{id}/password | 
| 1.01 | PUT /marginplus-account-admin/user/{id}/set_email_address | 

