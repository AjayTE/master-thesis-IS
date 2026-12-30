# HTTP Core — 60-candidate episode screening packet

**Purpose:** preliminary human screening for full episode collection, not final inclusion and not normative-change adjudication.

**Source frame:** deterministic Phase 1.5 review batch from the 433-PR discovery frame. The packet intentionally omits automated triage scores, priority labels and sampling strata from each candidate entry.

**Important:** the excerpts are bounded changed-line evidence, not complete PR diffs, full commit histories, issue discussions, meeting minutes or final document versions. A candidate issue reference is a discovery hint, not a verified causal link. Review the primary sources before making a final inclusion decision.

## Candidates

## PR153-MERGE-7e08fc47 — Pull request #153

- Date: 2018-10-16T10:14:37+02:00
- Merge subject: Merge pull request #153 from httpwg/mnot-139
- PR: https://github.com/httpwg/http-core/pull/153
- Candidate issue reference(s), **unverified**: 139
- Commit: 7e08fc474cc7338bb7a47e9cfc84465320d175f4
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
obsoletes="7234" x:maturity-level="proposed" xmlns:x="http://purl.org/net/xml2rfc/ext" xmlns:rdf='http://www.w3.org/1999/02/22-rdf-syntax-ns#'>
When combining the new response with one or more stored responses, a cache
&MUST; use the header fields provided in the new response, aside from
<x:ref>Content-Range</x:ref>, to replace all instances of the
corresponding header fields in the stored response.
For each stored response identified for update, the cache &MUST; use the
header fields provided in the <x:ref>304 (Not Modified)</x:ref> response
to replace all instances of the corresponding header fields in the stored
response.
response, the cache &MUST; use the header fields provided in the HEAD
response to replace all instances of the corresponding header fields in
the stored response and append new header fields to the stored response's
header section unless otherwise restricted by the
<x:ref>Cache-Control</x:ref> header field.
<c>obsoleted</c>
<rdf:Description>
<status xmlns="urn:ietf:id:draft-ietf-httpbis-p2-semantics#">obsoleted</status>
</rdf:Description>
The "Warning" header field was used to carry additional information
in the status code. This specification obsoletes it, as it is not widely
```

### Removed changed-line excerpts

```text
obsoletes="7234" x:maturity-level="proposed" xmlns:x="http://purl.org/net/xml2rfc/ext">
When combining the new response with one or more stored responses, a
cache &MUST;:
<list style="symbols">
<t>delete any <x:ref>Warning</x:ref> header fields in the stored response
with warn-code 1xx (see <xref target="header.warning" />);</t>
<t>retain any <x:ref>Warning</x:ref> header fields in the stored response
with warn-code 2xx; and,</t>
<t>use other header fields provided in the new response, aside
from <x:ref>Content-Range</x:ref>, to replace all instances of the
corresponding header fields in the stored response.</t>
</list>
<t>
When a heuristic is used to calculate freshness lifetime, a cache &SHOULD;
generate a <x:ref>Warning</x:ref> header field with a 113 warn-code (see
<xref target="warn.113"/>) in the response if its current_age is more than
24 hours and such a warning is not already present.
</t>
<t>
A cache &SHOULD; generate a <x:ref>Warning</x:ref> header field with the
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR171-MERGE-ca96fe62 — Pull request #171

- Date: 2018-12-02T13:10:54+11:00
- Merge subject: Merge pull request #171 from httpwg/mnot-129
- PR: https://github.com/httpwg/http-core/pull/171
- Candidate issue reference(s), **unverified**: 129
- Commit: ca96fe62163bd8e61c1f8de6700ccb18c36dd2d2
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
target="header.cache-control" />) does not appear in the response,
and</t></li>
satisfy any subsequent request unless a response directive that allows such
responses to be stored is present.
Clients can send the max-age or min-fresh request directives (<xref
target="cache-request-directive" />) to constrain or relax freshness
calculations for the corresponding response. However, caches are not
required to honor them.
See <xref target="cache.control.extensions"/> for information about how
Cache-Control directives defined elsewhere are handled.
<t>
This section defines cache request directives. They are advisory; caches
&MAY; implement them, but are not required to.
</t>


The "max-age" request directive indicates that the client prefers a
response whose age is less than or equal to the specified number of
seconds. Unless the max-stale request directive is also present, the
client does not wish to receive a stale response.
```

### Removed changed-line excerpts

```text
target="header.cache-control" />) does not appear in request or response
header fields, and</t></li>
satisfy any subsequent request unless a cache directive that allows such
responses to be stored is present in the response.
<li><t>the presented request does not contain the no-cache pragma (<xref
target="header.pragma"/>), nor the no-cache cache directive (<xref
target="cache-request-directive"/>), unless the stored response is
successfully validated (<xref target="validation.model"/>), and</t></li>
Clients can send the max-age or min-fresh cache directives in a request to
constrain or relax freshness calculations for the corresponding response
(<xref target="cache-request-directive" />).
A cache &MUST; obey the requirements of the Cache-Control
directives defined in this section. See <xref
target="cache.control.extensions"/> for information about how Cache-Control
directives defined elsewhere are handled.
The "max-age" request directive indicates that the client is unwilling
to accept a response whose age is greater than the specified number of
seconds. Unless the max-stale request directive is also present, the client
is not willing to accept a stale response.
The "max-stale" request directive indicates that the client is willing
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR177-MERGE-a929d5c8 — Pull request #177

- Date: 2018-12-02T14:42:50+11:00
- Merge subject: Merge pull request #177 from httpwg/mnot-42
- PR: https://github.com/httpwg/http-core/pull/177
- Candidate issue reference(s), **unverified**: 42
- Commit: a929d5c89256c18f5ecd0def630ec27a54283b5b
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
Please update the "Hypertext Transfer Protocol (HTTP) Header Field
Registry" registry at <eref
target="https://www.iana.org/assignments/http-headers"/> with the
header field names listed in the two tables of <xref
target="header.field.definitions"/>.
Please update the "Hypertext Transfer Protocol (HTTP) Header Field
Registry" registry at <eref
target="https://www.iana.org/assignments/http-headers"/> with the
header field names listed in the two tables of <xref
target="header.fields"/>.

<t>The "Hypertext Transfer Protocol (HTTP) Header Field Registry" defines the
namespace for HTTP header field names</t>.

<t>Any party can request registration of a HTTP header field. See <xref
target="considerations.for.new.header.fields"/> for considerations to take
into account when creating a new HTTP header field.</t>

<t>The "HTTP Header Field Name" registry is located at
"https://www.iana.org/assignments/http-headers/". Registration requests can
```

### Removed changed-line excerpts

```text
Please update the "Message Headers" registry of
"Permanent Message Header Field Names" at
<eref target="https://www.iana.org/assignments/message-headers"/> with the
header field names listed in the table of
<xref target="header.field.definitions"/>.
Please update the "Message Headers" registry of
"Permanent Message Header Field Names" at
<eref target="https://www.iana.org/assignments/message-headers"/> with the
header field names listed in the two tables of
<xref target="header.fields"/>.
<t>
HTTP header fields are registered within the "Message Headers" registry
located at <eref target="https://www.iana.org/assignments/message-headers"/>,
as defined by <xref target="BCP90"/>, with the protocol "http".
</t>
"Message Headers" registry.
Please update the "Message Headers" registry of
"Permanent Message Header Field Names" at
<eref target="https://www.iana.org/assignments/message-headers"/> with the
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR189-MERGE-43087375 — Pull request #189

- Date: 2019-01-09T11:45:01+11:00
- Merge subject: Merge pull request #189 from httpwg/mnot-46a
- PR: https://github.com/httpwg/http-core/pull/189
- Candidate issue reference(s), **unverified**: 46
- Commit: 430873753543c0296a31d69be2e55c004f6ed91a
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<t>
For each of these header fields, a request that does not contain it
implies that the user agent has no preference on that axis of negotiation.
If the header field is present in a request and none of the available
representations for the response can be considered acceptable according to
it, the origin server can either honor the header field by sending a
<x:ref>406 (Not Acceptable)</x:ref> response or disregard the header field
by treating the response as if it is not subject to content negotiation
for that request header field. This does not imply, however, that the
client will be able to use the representation.
</t>
<t>
&Note; Sending these header fields makes it easier for a server to
identify an individual by virtue of the user agent's request
characteristics (<xref target="fingerprinting"/>).
</t>
<t>
Each of these header fields defines a wildcard value (often, "*") to
select unspecified values. If no wildcard is present, all values not
explicitly mentioned in the field are considered "not acceptable" to the
```

### Removed changed-line excerpts

```text
The "Accept" header field can be used by user agents to specify
response media types that are acceptable. Accept header fields can be used to
indicate that the request is specifically limited to a small set of desired
types, as in the case of a request for an in-line image.
<t>
A request without any Accept header field implies that the user agent
will accept any media type in response. If the header field is present in a
request and none of the available representations for the response have a
media type that is listed as acceptable, the origin server can either honor
the header field by sending a <x:ref>406 (Not Acceptable)</x:ref> response
or disregard the header field by treating the response as if it is not
subject to content negotiation.
</t>
The "Accept-Charset" header field can be sent by a user agent to
indicate what charsets are acceptable in textual response content.
This field allows user agents capable of understanding more comprehensive
Accept-Charset field. If no "*" is present in an Accept-Charset field,
then any charsets not explicitly mentioned in the field are
considered "not acceptable" to the client.
</t>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR208-MERGE-06c44d5d — Pull request #208

- Date: 2019-03-26T16:06:22+01:00
- Merge subject: Merge pull request #208 from httpwg/reschke-i207
- PR: https://github.com/httpwg/http-core/pull/208
- Candidate issue reference(s), **unverified**: 207
- Commit: 06c44d5dbae3f710288686475e08fca3745b6320
- Changed specification files: draft-ietf-httpbis-cache-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<texttable align="left"
```

### Removed changed-line excerpts

```text
<texttable xmlns:my="#my"
align="left"
<c>stale-if-error</c>
<c>
<xref xmlns:x="http://purl.org/net/xml2rfc/ext"
target="RFC5861"
x:fmt=","
x:sec="4"/>
</c>
<c>stale-while-revalidate</c>
<c>
<xref xmlns:x="http://purl.org/net/xml2rfc/ext"
target="RFC5861"
x:fmt=","
x:sec="3"/>
</c>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR209-MERGE-e475f367 — Pull request #209

- Date: 2019-03-28T13:17:50+01:00
- Merge subject: Merge pull request #209 from httpwg/reschke-i164
- PR: https://github.com/httpwg/http-core/pull/209
- Candidate issue reference(s), **unverified**: 164
- Commit: e475f367533c520dca23b1b5e696348d720b82cd
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<x:ref>Cache-Control</x:ref> = [ cache-directive ] *( OWS "," OWS [ cache-directive
] )
Empty elements do not contribute to the count of elements present.
A recipient &MUST; parse and ignore
#element =&gt; [ element ] *( OWS "," OWS [ element ] )
Note that because of the potential presence of empty list elements, the
RFC 5234 ABNF cannot enforce the cardinality of list elements, and
consequently all cases are mapped is if there was no cardinality specified.
</t>
<t>
<x:ref>Allow</x:ref> = [ method ] *( OWS "," OWS [ method ] )
<x:ref>Authentication-Info</x:ref> = [ auth-param ] *( OWS "," OWS [ auth-param ] )
<x:ref>Content-Encoding</x:ref> = [ content-coding ] *( OWS "," OWS [ content-coding
] )
<x:ref>Content-Language</x:ref> = [ language-tag ] *( OWS "," OWS [ language-tag ]
)
<x:ref>If-Match</x:ref> = "*" / ( [ entity-tag ] *( OWS "," OWS [ entity-tag ] ) )
<x:ref>If-None-Match</x:ref> = "*" / ( [ entity-tag ] *( OWS "," OWS [ entity-tag ]
) )
<x:ref>Proxy-Authenticate</x:ref> = [ challenge ] *( OWS "," OWS [ challenge ] )
```

### Removed changed-line excerpts

```text
<x:ref>Cache-Control</x:ref> = *( "," OWS ) cache-directive *( OWS "," [ OWS
cache-directive ] )
For compatibility with legacy list rules, a recipient &MUST; parse and ignore
#element =&gt; [ ( "," / element ) *( OWS "," [ OWS element ] ) ]

1#element =&gt; *( "," OWS ) element *( OWS "," [ OWS element ] )
Empty elements do not contribute to the count of elements present.
<x:ref>Allow</x:ref> = [ ( "," / method ) *( OWS "," [ OWS method ] ) ]
<x:ref>Authentication-Info</x:ref> = [ ( "," / auth-param ) *( OWS "," [ OWS
auth-param ] ) ]
<x:ref>Content-Encoding</x:ref> = *( "," OWS ) content-coding *( OWS "," [ OWS
content-coding ] )
<x:ref>Content-Language</x:ref> = *( "," OWS ) language-tag *( OWS "," [ OWS
language-tag ] )
<x:ref>If-Match</x:ref> = "*" / ( *( "," OWS ) entity-tag *( OWS "," [ OWS
entity-tag ] ) )
<x:ref>If-None-Match</x:ref> = "*" / ( *( "," OWS ) entity-tag *( OWS "," [ OWS
entity-tag ] ) )
<x:ref>Proxy-Authenticate</x:ref> = *( "," OWS ) challenge *( OWS "," [ OWS
challenge ] )
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR229-MERGE-c78309d7 — Pull request #229

- Date: 2019-07-24T15:38:35-07:00
- Merge subject: Merge pull request #229 from httpwg/mnot-54
- PR: https://github.com/httpwg/http-core/pull/229
- Candidate issue reference(s), **unverified**: 54
- Commit: c78309d775a6b3c78d5b3e5df0c8938114648c8f
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<li><t>The request method is understood by the cache, and</t></li>
<li>In <xref target="response.cacheability"/>, remove concept of "cacheable methods" in favor of prose (<eref target="https://github.com/httpwg/http-core/issues/54"/>)</li>
<section title="Methods and Caching" anchor="cacheable.methods">
For a cache to store and use a response, the associated method needs to
explicitly allow caching, and detail under what conditions a response can
be used to satisfy subsequent requests; a method definition which does not
do so cannot be cached. For additional requirements see <xref
target="Caching"/>.
</t>
<t>
This specification defines caching semantics for GET, HEAD, and POST,
although the overwhelming majority of cache implementations only support
GET and HEAD.
<li>In <xref target="cacheable.methods"/>, remove concept of "cacheable methods" in favor of prose (<eref target="https://github.com/httpwg/http-core/issues/54"/>)</li>
```

### Removed changed-line excerpts

```text
<li><t>The request method is understood by the cache and defined as being
cacheable, and</t></li>
<section title="Cacheable Methods" anchor="cacheable.methods">
<iref item="cacheable" primary="true"/>
Request methods can be defined as "<x:dfn
anchor="cacheable">cacheable</x:dfn>" to indicate that responses to them are
allowed to be stored for future reuse; for specific requirements see
<xref target="Caching"/>. In general, safe methods that do not depend on a current or
authoritative response are defined as cacheable; this specification defines
GET, HEAD, and POST as cacheable, although the overwhelming majority of
cache implementations only support GET and HEAD.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR248-MERGE-c5cc6f39 — Pull request #248

- Date: 2019-09-03T16:12:59-07:00
- Merge subject: Merge pull request #248 from httpwg/mnot-242
- PR: https://github.com/httpwg/http-core/pull/248
- Candidate issue reference(s), **unverified**: 242
- Commit: c5cc6f390b54ba4a84d4ad16e532fa2e163ff213
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<li>has a status code that is defined as heuristically cacheable
<iref item="heuristically cacheable"/>
freshness whose status codes are defined as "<x:dfn>heuristically cacheable</x:dfn>" (e.g., see
<xref target="overview.of.status.codes"/>), and those responses without
explicit freshness that have been marked as explicitly cacheable (e.g.,
with a "public" response directive).
</t>
<t>
Note that in previous specifications heuristically cacheable response status
codes were called "cacheable by default."
due to their status codes not being defined as heuristically cacheable; see
<li>Changed "cacheable by default" to "heuristically cacheable" throughout (<eref target="https://github.com/httpwg/http-core/issues/242"/>)</li>
Responses with status codes that are defined as heuristically cacheable
<xref target="Caching"/>; all other status codes are not heuristically cacheable.
A 200 response is heuristically cacheable; i.e., unless otherwise indicated by
A 203 response is heuristically cacheable; i.e., unless otherwise indicated by
A 204 response is heuristically cacheable; i.e., unless otherwise indicated by
A 206 response is heuristically cacheable; i.e., unless otherwise indicated by
A 300 response is heuristically cacheable; i.e., unless otherwise indicated by
A 301 response is heuristically cacheable; i.e., unless otherwise indicated by
```

### Removed changed-line excerpts

```text
<li>has a status code that is defined as cacheable by default
freshness whose status codes are defined as cacheable by default (see
<xref target="overview.of.status.codes"/>), and those responses without explicit freshness that have
been marked as explicitly cacheable (e.g., with a "public" response
directive).
due to their status codes not being defined as cacheable by default; see
Responses with status codes that are defined as cacheable by default
<xref target="Caching"/>; all other status codes are not cacheable by default.
A 200 response is cacheable by default; i.e., unless otherwise indicated by
A 203 response is cacheable by default; i.e., unless otherwise indicated by
A 204 response is cacheable by default; i.e., unless otherwise indicated by
A 206 response is cacheable by default; i.e., unless otherwise indicated by
A 300 response is cacheable by default; i.e., unless otherwise indicated by
A 301 response is cacheable by default; i.e., unless otherwise indicated by
A 308 response is cacheable by default; i.e., unless otherwise indicated by
A 404 response is cacheable by default; i.e., unless otherwise indicated by
A 405 response is cacheable by default; i.e., unless otherwise indicated by
A 410 response is cacheable by default; i.e., unless otherwise indicated by
A 414 response is cacheable by default; i.e., unless otherwise indicated by
A 501 response is cacheable by default; i.e., unless otherwise indicated by
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR222-MERGE-85935d9f — Pull request #222

- Date: 2019-09-05T11:59:43+10:00
- Merge subject: Merge pull request #222 from httpwg/mnot-27
- PR: https://github.com/httpwg/http-core/pull/222
- Candidate issue reference(s), **unverified**: 27
- Commit: 85935d9fe247ce13a71e3f2c21b47b8cf24f1413
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
from asynchronous close events. The conditions under which a client can
automatically retry a sequence of outstanding requests are defined in
<xref target="idempotent.methods"/>.
</t>
<t>
Some requests can be automatically retried by a client in the event of
an underlying connection failure, as described in
<xref target="idempotent.methods"/>.
</t>
A client &SHOULD-NOT; automatically retry a request with a non-idempotent
the original request was never applied.
For example, a user agent that knows (through design or configuration)
that a POST request to a given resource is safe can repeat that request
automatically. Likewise, a user agent designed specifically to operate on
a version control repository might be able to recover from partial failure
conditions by checking the target resource revision(s) after a failed
connection, reverting or fixing any changes that were partially applied,
and then automatically retrying the requests that failed.
</t>
<t>
```

### Removed changed-line excerpts

```text
from asynchronous close events.
</t>
<t>
When an inbound connection is closed prematurely, a client &MAY; open a new
connection and automatically retransmit an aborted sequence of requests if
all of those requests have idempotent methods (<xref target="idempotent.methods"/>).
</t>
A user agent &MUST-NOT; automatically retry a request with a non-idempotent
the original request was never applied. For example, a user agent that
knows (through design or configuration) that a POST request to a given
resource is safe can repeat that request automatically.
Likewise, a user agent designed specifically to operate on a version
control repository might be able to recover from partial failure conditions
by checking the target resource revision(s) after a failed connection,
reverting or fixing any changes that were partially applied, and then
automatically retrying the requests that failed.
A proxy &MUST-NOT; automatically retry non-idempotent requests.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR253-MERGE-ab1be1fe — Pull request #253

- Date: 2019-10-15T17:07:33-07:00
- Merge subject: Merge pull request #253 from httpwg/mnot-159
- PR: https://github.com/httpwg/http-core/pull/253
- Candidate issue reference(s), **unverified**: 159
- Commit: ab1be1feffc329e69a6ce76de3b98fbcfb02b9f1
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
The message body (if any) of an HTTP message is used to carry the payload
body (<xref target="payload.body"/>) of that request or response. The
message body is identical to the payload body unless a transfer coding has
been applied, as described in <xref target="header.transfer-encoding"/>.
The rules for determining when a message body is present in an HTTP/1.1
message differ for requests and responses.
The presence of a message body in a response depends on both the request
method to which it is responding and the response status code (<xref
target="status.line"/>), and corresponds to when a payload body is
allowed; see <xref target="payload.body"/>.
<x:has anchor="payload.body"/>
<li>Move version non-specific text from <xref target="message.body"/> into semantics as "payload body" (<eref target="https://github.com/httpwg/http-core/issues/159"/>)</li>
target="header.fields"/>), and finally a
payload body (if any, <xref target="payload.body"/>).
metadata (<xref target="header.fields"/>), and finally a
payload body (if any, <xref target="payload.body"/>).
<section title="Payload Body" anchor="payload.body">
<t>
The payload body contains the data of a request or response. This is
distinct from the message body (e.g., <xref target="message.body"/>),
```

### Removed changed-line excerpts

```text
The message body (if any) of an HTTP message is used to carry the
payload body of that request or response.  The message body is
identical to the payload body unless a transfer coding has been
applied, as described in <xref target="header.transfer-encoding"/>.
The rules for when a message body is allowed in a message differ for
requests and responses.
The presence of a message body in a response depends on both
the request method to which it is responding and the response
status code (<xref target="status.line"/>).
Responses to the HEAD request method (<xref target="HEAD"/>) never include a message body
because the associated response header fields (e.g.,
<x:ref>Transfer-Encoding</x:ref>, <x:ref>Content-Length</x:ref>, etc.),
if present, indicate only what their values would have been if the request
method had been GET (<xref target="GET"/>).
<x:ref>2xx (Successful)</x:ref> responses to a CONNECT request method
(<xref target="CONNECT"/>) switch to tunnel mode instead of having a message body.
All <x:ref>1xx (Informational)</x:ref>, <x:ref>204 (No Content)</x:ref>, and
<x:ref>304 (Not Modified)</x:ref> responses do not include a message body.
All other responses do include a message body, although the body
might be of zero length.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR219-MERGE-9e53de1c — Pull request #219

- Date: 2019-10-28T14:57:46-07:00
- Merge subject: Merge pull request #219 from httpwg/mnot-16
- PR: https://github.com/httpwg/http-core/pull/219
- Candidate issue reference(s), **unverified**: 16
- Commit: 9e53de1cd7fac7c7c36a160813a43051bd8e4b08
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
&Note; the coding name "trailers" is reserved because its use would
conflict with the keyword "trailers" in the <x:ref>TE</x:ref>
&OPTIONAL; trailer section containing trailer fields. Chunked enables content
<sourcecode type="abnf7230"><iref primary="true" item="Grammar" subitem="chunked-body"><!--terminal production--></iref><iref primary="true" item="Grammar" subitem="chunk"/><iref primary="true" item="Grammar" subitem="chunk-size"/><iref primary="true" item="Grammar" subitem="last-chunk"/><iref primary="false" item="Grammar" subitem="trailer-section"/><iref primary="false" item="Grammar" subitem="chunk-ext"/><iref primary="true" item="Grammar" subitem="chunk-data"/>
<x:ref>trailer-section</x:ref>
trailer section, and finally terminated by an empty line.
<section title="Chunked Trailer Section" anchor="chunked.trailer.section">
<x:anchor-alias value="trailer-section"/>
A trailer section allows the sender to include additional fields at the end
of a chunked message in order to supply metadata that might be dynamically
check, digital signature, or post-processing status. The proper use and
limitations of trailer fields are defined in <xref target="trailer.fields"/>.
<sourcecode type="abnf7230"><iref primary="true" item="Grammar" subitem="trailer-section"/><iref primary="false" item="Grammar" subitem="header-field"/>
<x:ref>trailer-section</x:ref>   = *( <x:ref>header-field</x:ref> <x:ref>CRLF</x:ref> )
A recipient that decodes and removes the chunked encoding from a message
(e.g., for storage or forwarding to a non-HTTP/1.1 peer) &MUST; discard
any received trailer fields, store/forward them separately from the header
fields, or selectively merge into the header section only those trailer
fields corresponding to header field definitions that are understood by
the recipient to explicitly permit and define how their corresponding
```

### Removed changed-line excerpts

```text
&Note; the coding name "trailers" is reserved because it would clash
with the use of the keyword "trailers" in the <x:ref>TE</x:ref>
&OPTIONAL; trailer containing header fields. Chunked enables content
<sourcecode type="abnf7230"><iref primary="true" item="Grammar" subitem="chunked-body"><!--terminal production--></iref><iref primary="true" item="Grammar" subitem="chunk"/><iref primary="true" item="Grammar" subitem="chunk-size"/><iref primary="true" item="Grammar" subitem="last-chunk"/><iref primary="false" item="Grammar" subitem="trailer-part"/><iref primary="false" item="Grammar" subitem="chunk-ext"/><iref primary="true" item="Grammar" subitem="chunk-data"/>
<x:ref>trailer-part</x:ref>
trailer, and finally terminated by an empty line.
<section title="Chunked Trailer Part" anchor="chunked.trailer.part">
<x:anchor-alias value="trailer-part"/>
A trailer allows the sender to include additional fields at the end of a
chunked message in order to supply metadata that might be dynamically
check, digital signature, or post-processing status. The trailer fields are
identical to header fields, except they are sent in a chunked trailer
instead of the message's header section.
<sourcecode type="abnf7230"><iref primary="true" item="Grammar" subitem="trailer-part"/><iref primary="false" item="Grammar" subitem="header-field"/>
<x:ref>trailer-part</x:ref>   = *( <x:ref>header-field</x:ref> <x:ref>CRLF</x:ref> )
A sender &MUST-NOT; generate a trailer that contains a field necessary for
message framing (e.g., <x:ref>Transfer-Encoding</x:ref> and
<x:ref>Content-Length</x:ref>), routing (e.g., <x:ref>Host</x:ref>),
request modifiers (e.g., controls and conditionals in
<xref target="request.header.fields"/>), authentication (e.g., see <xref target="request.auth"/>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR249-MERGE-a5539800 — Pull request #249

- Date: 2019-11-02T17:52:43-07:00
- Merge subject: Merge pull request #249 from httpwg/mnot-236
- PR: https://github.com/httpwg/http-core/pull/249
- Candidate issue reference(s), **unverified**: 236
- Commit: a5539800bb5c7b0134cf62e8f35fdc966f979098
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<section title="TLS Connection Closure" anchor="tls.connection.closure">
<t>
TLS provides a facility for secure connection closure. When a valid
closure alert is received, an implementation can be assured that no
further data will be received on that connection.  TLS
implementations &MUST; initiate an exchange of closure alerts before
closing a connection. A TLS implementation &MAY;, after sending a
closure alert, close the connection without waiting for the peer to
send its closure alert, generating an "incomplete close".  Note that
an implementation which does this &MAY; choose to reuse the session.
This &SHOULD; only be done when the application knows (typically
through detecting HTTP message boundaries) that it has received all
the message data that it cares about.
</t>
<t>
As specified in <xref target="RFC8446"/>, any implementation which receives a
connection close without first receiving a valid closure alert (a
"premature close") &MUST-NOT; reuse that session.  Note that a
premature close does not call into question the security of the data
already received, but simply indicates that subsequent data might
```

### Removed changed-line excerpts

```text
<rfc obsoletes="7230,7231,7232,7233,7235,7538,7615"
This document obsoletes RFC 7231, RFC 7232, RFC 7233,
Transport Layer Security (TLS, <xref target="RFC5246"/>) is used to
given TCP port for TLS-secured connections (<xref target="RFC5246"/>).
The process for authoritative access to an "https" identified
resource is defined in <xref target="RFC2818"/>.
(Transport Layer Security, <xref target="RFC5246"/>).
(see <xref target="RFC2818"/>). Correctly implementing such verification

("Transport Layer Security", <xref target="RFC5246"/>) prior to exchanging
<reference anchor='RFC5246'>
<title>The Transport Layer Security (TLS) Protocol Version 1.2</title>
<author initials='T.' surname='Dierks' fullname='T. Dierks'/>
<author initials='E.' surname='Rescorla' fullname='E. Rescorla'>
<organization>RTFM, Inc.</organization>
<date year='2008' month='August' />
<seriesInfo name='RFC' value='5246' />
<xref target="RFC2145" format="none">RFC 2145</xref>, and
<xref target="RFC2616" format="none">RFC 2616</xref>, including
Paul J. Leach, and Yves Lafon.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR283-MERGE-05aeac02 — Pull request #283

- Date: 2020-02-03T10:31:52+01:00
- Merge subject: Merge pull request #283 from httpwg/mnot-111
- PR: https://github.com/httpwg/http-core/pull/283
- Candidate issue reference(s), **unverified**: 111
- Commit: 05aeac02b33ebcb1cb89453d89bea193ce3307e2
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
If the field value is "*", or if the field value is a list of entity-tags
field value that is earlier than or equal to the conditional timestamp;
response, but it has a <x:ref>Date</x:ref> field value that is earlier than
<section title="Field Definitions" anchor="header.field.definitions">
This section defines the syntax and semantics of HTTP fields
<th>Field Name</th>
The Age field value is a non-negative integer, representing time in seconds
If the no-cache response directive specifies one or more field names,
in the response that have the field name(s) listed &MUST-NOT; be sent
The field names given are not limited to the set of header
response directives with field names are often handled by caches
If the private response directive specifies one or more field names,
this requirement is limited to the field values associated with the
the specified field names(s), whereas it &MAY; store the remainder of the
The field names given are not limited to the set of header
message content. Also, private response directives with field names are
Historically, HTTP required the Expires field value to be no more than a
<section title="Field Registration" anchor="header.field.registration">
Please update the "Hypertext Transfer Protocol (HTTP) Field
target="https://www.iana.org/assignments/http-fields"/> with the
```

### Removed changed-line excerpts

```text
If the field-value is "*", or if the field-value is a list of entity-tags
field-value that is earlier than or equal to the conditional timestamp;
response, but it has a <x:ref>Date</x:ref> field-value that is earlier than
<section title="Header Field Definitions" anchor="header.field.definitions">
This section defines the syntax and semantics of HTTP header fields
<th>Header Field Name</th>
The Age field-value is a non-negative integer, representing time in seconds
If the no-cache response directive specifies one or more field-names,
in the response that have the field-name(s) listed &MUST-NOT; be sent
The field-names given are not limited to the set of header
response directives with field-names are often handled by caches
If the private response directive specifies one or more field-names,
this requirement is limited to the field-values associated with the
the specified field-names(s), whereas it &MAY; store the remainder of the
The field-names given are not limited to the set of header
message content. Also, private response directives with field-names are
Historically, HTTP required the Expires field-value to be no more than a
<section title="Header Field Registration" anchor="header.field.registration">
Please update the "Hypertext Transfer Protocol (HTTP) Header Field
target="https://www.iana.org/assignments/http-headers"/> with the
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR241-MERGE-cd4b9f59 — Pull request #241

- Date: 2020-02-03T12:22:00+01:00
- Merge subject: Merge pull request #241 from httpwg/mnot-120
- PR: https://github.com/httpwg/http-core/pull/241
- Candidate issue reference(s), **unverified**: 120
- Commit: cd4b9f59c7642bf3aacc2abb418ee9462ec9c750
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
A cache &MUST-NOT; store a response to a request unless:
<li><t>the request method is understood by the cache;</t></li>
<li><t>the response status code is final (see
<xref target="associating.response.to.request"/>);</t></li>
<li><t>if the "must-understand" cache directive (see <xref
target="header.cache-control"/>) is present or the response status code is
206 or 304: the cache understands the response status code;</t></li>
<li><t>the "no-store" cache directive is not present in the response
(see <xref target="header.cache-control"/>);</t></li>
<li><t>if the cache is shared: the "private" response directive is not
present in the response
(see <xref target="cache-response-directive.private" />);</t></li>
<li><t>if the cache is shared: the <x:ref>Authorization</x:ref> header field
is not present in the request
(see <xref target="header.authorization"/>) or a
response directive is present that explicitly allows shared caching
(see <xref target="caching.authenticated.responses" />);
and,</t></li>
<li><t>the response contains at least one of:</t>
<li>a public response directive
```

### Removed changed-line excerpts

```text
A cache &MUST-NOT; store a response to any request, unless:
<li><t>The request method is understood by the cache, and</t></li>
<li><t>the response status code is final (see <xref
target="associating.response.to.request"/>), and</t></li>
<li><t>the response status code is understood by the cache, and</t></li>
<li><t>the "no-store" cache directive (see <xref
target="header.cache-control" />) does not appear in the response,
and</t></li>
<li><t>the "private" response directive (see <xref
target="cache-response-directive.private" />) does not appear in the
response, if the cache is shared, and</t></li>
<li><t>the <x:ref>Authorization</x:ref> header field (see
<xref target="header.authorization"/>) does not appear in the request, if the cache is
shared, unless the response explicitly allows it (see <xref
target="caching.authenticated.responses" />), and</t></li>
<li><t>the response either:</t>
<li>contains an <x:ref>Expires</x:ref> header field (see
<xref target="header.expires"/>), or</li>
<li>contains a max-age response directive (see <xref
target="cache-response-directive.max-age" />), or</li>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR296-MERGE-c534ffad — Pull request #296

- Date: 2020-02-04T10:33:28+01:00
- Merge subject: Merge pull request #296 from httpwg/reschke-262
- PR: https://github.com/httpwg/http-core/pull/296
- Candidate issue reference(s), **unverified**: 262
- Commit: c534ffaddc4b4492ed13f399041b26b54e41101b
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
request and the response contains an <x:ref>ETag</x:ref> field, then
For example, an ETag field in a <x:ref>201 (Created)</x:ref> response communicates the
<iref primary="true" item="ETag field" x:for-anchor=""/>
The "ETag" field in a response provides the current entity-tag for
<t>
The Etag field can appear in the trailer section as well (see
<xref target="trailer.fields"/>). Note, however, that recipients might
ignore it when it is not sent as a header field.
</t>
<li>In <xref target="header.etag"/>, note that Etag can be used in trailers (<eref target="https://github.com/httpwg/http-core/issues/262"/>)</li>
```

### Removed changed-line excerpts

```text
request and the response contains an <x:ref>ETag</x:ref> header field, then
For example, an ETag header field in a <x:ref>201 (Created)</x:ref> response communicates the
<iref primary="true" item="ETag header field" x:for-anchor=""/>
The "ETag" header field in a response provides the current entity-tag for
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR322-MERGE-f2e0cbb2 — Pull request #322

- Date: 2020-03-03T16:59:37+01:00
- Merge subject: Merge pull request #322 from httpwg/reschke-i303
- PR: https://github.com/httpwg/http-core/pull/322
- Candidate issue reference(s), **unverified**: 303
- Commit: f2e0cbb236cad03c901885fcc4e67db8bbd2cc14
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL
NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED",
"MAY", and "OPTIONAL" in this document are to be interpreted as
described in BCP 14 <xref target="RFC2119"/> <xref target="RFC8174"/> when, and only when, they
appear in all capitals, as shown here.
<author initials="S." surname="Bradner" fullname="Scott Bradner"/>
<date month="March" year="1997"/>
</front>
<seriesInfo name="BCP" value="14"/>
<seriesInfo name="RFC" value="2119"/>
</reference>

<reference anchor="RFC8174">
<front>
<title>Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words</title>
<author initials='B.' surname='Leiba' fullname='Barry Leiba'/>
<date year="2017" month="May"/>
<seriesInfo name='BCP' value='14'/>
<seriesInfo name='RFC' value='8174'/>
<li>In <xref target="intro.requirements"/>, reference RFC 8174 as well (<eref target="https://github.com/httpwg/http-core/issues/303"/>)</li>
```

### Removed changed-line excerpts

```text
The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT",
"SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this
document are to be interpreted as described in <xref target="RFC2119"/>.
<author fullname="Scott Bradner" initials="S." surname="Bradner">
<organization>Harvard University</organization>
<address><email>sob@harvard.edu</email></address>
</author>
<date month="March" year="1997" />
<seriesInfo name="BCP" value="14" />
<seriesInfo name="RFC" value="2119" />
The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT",
"SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this
document are to be interpreted as described in <xref target="RFC2119"/>.
<author initials="S." surname="Bradner" fullname="Scott Bradner">
<organization>Harvard University</organization>
<address><email>sob@harvard.edu</email></address>
</author>
The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT",
"SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this
document are to be interpreted as described in <xref target="RFC2119"/>.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR316-MERGE-6b9f795f — Pull request #316

- Date: 2020-04-28T09:09:19+10:00
- Merge subject: Merge pull request #316 from httpwg/mnot-259
- PR: https://github.com/httpwg/http-core/pull/316
- Candidate issue reference(s), **unverified**: 259;340
- Commit: 6b9f795fe13995d8904cf5e95babbbea82e67231
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
contains a representation of the target resource
<li><t>The presented target URI (<xref target="target.resource"/>) and
response by copying the method, target URI, and request header fields
When a cache makes an inbound HEAD request for a given target URI and
A cache &MUST; invalidate the target URI
(<xref target="target.resource"/>) as well as the URI(s) in the
that URI differs from the host part in the target URI
(<xref target="target.resource"/>). This helps prevent denial-of-service attacks.
A cache &MUST; invalidate the target URI
(<xref target="target.resource"/>) when it receives a non-error response
the cache will either remove all stored responses related to the target URI
or will mark these as "invalid" and in need of a mandatory
<x:has anchor="target.resource"/>
<li>Throughout, replace "effective request URI", "request-target" and similar with "target URI" (<eref target="https://github.com/httpwg/http-core/issues/259"/>)</li>
<t>
A client &MUST; send a Host header field in an HTTP/1.1 request even
if the request-target is in the absolute-form, since this
allows the Host information to be forwarded through ancient HTTP/1.0
proxies that might not have implemented Host.
</t>
```

### Removed changed-line excerpts

```text
contains a representation of the resource identified by the request target
<li><t>The presented effective request URI (<xref target="effective.request.uri"/>) and
response by copying the method, request-target, and request header fields
When a cache makes an inbound HEAD request for a given request target and
A cache &MUST; invalidate the effective Request URI
(<xref target="effective.request.uri"/>) as well as the URI(s) in the
that URI differs from the host part in the effective request URI
(<xref target="effective.request.uri"/>). This helps prevent denial-of-service attacks.
A cache &MUST; invalidate the effective request URI
(<xref target="effective.request.uri"/>) when it receives a non-error response
the cache will either remove all stored responses related to the effective
request URI or will mark these as "invalid" and in need of a mandatory
<x:has anchor="effective.request.uri"/>
<section title="Effective Request URI" anchor="h1.effective.request.uri">
<iref primary="false" item="effective request URI"/>
target URI, a server reconstructs the intended target as an
<x:ref>effective request URI</x:ref> to properly service the request
(<xref target="effective.request.uri"/>).
the effective request URI is the same as the request-target. Otherwise, the
effective request URI is constructed as follows:
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR345-MERGE-5aae65ff — Pull request #345

- Date: 2020-04-28T09:15:06+10:00
- Merge subject: Merge pull request #345 from httpwg/mnot-334
- PR: https://github.com/httpwg/http-core/pull/345
- Candidate issue reference(s), **unverified**: 334
- Commit: 5aae65ff5c218b0d323cb7b28ddafca5f15477bb
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
cache &MAY; store a response body that is not complete (<xref target="operation"/>) if the stored response
is recorded as being incomplete. Likewise, a <x:ref>206 (Partial
<x:has anchor="operation"/>
<li>In <xref target="incomplete.responses"/>, move definition of "complete" into semantics (<eref target="https://github.com/httpwg/http-core/issues/334"/>)</li>
<iref primary="true" item="complete"/>
<iref primary="true" item="incomplete"/>
<t>
One of the functions of the message framing mechanism is to assure that
messages are <x:dfn>complete</x:dfn>. A message is considered complete
when all of the octets indicated by its framing are available. Note that,
when no explicit framing is used, a response message that is ended
by the transport connection's close is considered complete even though it
might be indistinguishable from an incomplete response, unless a
transport-level error indicates that it is not complete.
</t>
<li>In <xref target="operation"/>, introduce concept of "complete" messages (<eref target="https://github.com/httpwg/http-core/issues/334"/>)</li>
```

### Removed changed-line excerpts

```text
<t>
A response message is considered complete when all of the octets indicated
by its framing are available. Note that, when no explicit framing is
provided, a response message that is ended by the connection's close is
considered complete even though it might be indistinguishable from an
incomplete response (see <xref target="Messaging" x:fmt=","
x:rel="#message.body.length"/>). A cache &SHOULD; consider a close-terminated
response incomplete if the connection termination is detected to be an
error. A server that wishes to avoid premature termination resulting in an
incorrect cached response &SHOULD; send the response with explicit framing.
</t>
cache &MAY; store an incomplete response message body if the stored response
is recorded as incomplete. Likewise, a <x:ref>206 (Partial
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR343-MERGE-75a8b1c3 — Pull request #343

- Date: 2020-04-28T18:25:29+10:00
- Merge subject: Merge pull request #343 from httpwg/mnot-59
- PR: https://github.com/httpwg/http-core/pull/343
- Candidate issue reference(s), **unverified**: 59
- Commit: 75a8b1c3ffb10a0613b4e4057fd4d2a8eeaa5d9d
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
an invalid <x:ref>Content-Length</x:ref> header field, then the message
framing is invalid and the recipient &MUST; treat it as an unrecoverable
error, unless the field value can be successfully parsed as a
comma-separated list (<xref target="abnf.extension"/>), all values in the
list are valid, and all values in the list are the same.
<li>In <xref target="message.body.length"/>, adjust requirements for handling multiple content-length values (<eref target="https://github.com/httpwg/http-core/issues/59"/>)</li>
If a message is received that has a Content-Length header field value
consisting of the same decimal value as a comma-separated list (<xref
target="abnf.extension"/>) &mdash; for example, "Content-Length: 42, 42" &mdash;
indicating that duplicate Content-Length header fields have been generated
or combined by an upstream message processor, then the recipient &MUST;
either reject the message as invalid or replace the duplicated field
values with a single valid Content-Length field containing that decimal
value prior to determining the message body length or forwarding the
message.
<li>In <xref target="header.content-length"/>, adjust requirements for handling multiple content-length values (<eref target="https://github.com/httpwg/http-core/issues/59"/>)</li>
```

### Removed changed-line excerpts

```text
either multiple <x:ref>Content-Length</x:ref> header fields having
differing field values or a single Content-Length header field having an
invalid value, then the message framing is invalid and
the recipient &MUST; treat it as an unrecoverable error.
If a message is received that has multiple Content-Length header fields
with field values consisting of the same decimal value, or a single
Content-Length header field with a field value containing a list of
identical decimal values (e.g., "Content-Length: 42, 42"), indicating that
duplicate Content-Length header fields have been generated or combined by an
upstream message processor, then the recipient &MUST; either reject the
message as invalid or replace the duplicated field values with a single
valid Content-Length field containing that decimal value prior to
determining the message body length or forwarding the message.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR341-MERGE-ca0e4801 — Pull request #341

- Date: 2020-05-19T13:56:08+02:00
- Merge subject: Merge pull request #341 from httpwg/mnot-18
- PR: https://github.com/httpwg/http-core/pull/341
- Candidate issue reference(s), **unverified**: none recorded
- Commit: ca0e48014420636c024f9ff4bba29fba1d3dfeea
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<t>
Note that HTTP/1.1 does not define any means to limit the size of a
chunked response such that an intermediary can be assured of buffering the
entire response.
</t>
<t>
The keyword "trailers" indicates that the sender will not discard trailer fields,
as described in <xref target="trailer.fields"/>.
</t>
<li>Move TE: trailers into <xref target="Semantics"/> (<eref target="https://github.com/httpwg/http-core/issues/18"/>)</li>
The presence of the keyword "trailers" in the TE header field (<xref
target="field.te"/>) indicates that the client is willing to accept
trailer fields, on behalf of itself and any downstream clients. For
requests from an intermediary, this implies that all
downstream clients are willing to accept trailer fields in the forwarded
response. Note that the presence of "trailers" does not mean that the
client(s) will process any particular trailer field in the response; only
that the trailer section as a whole will not be dropped by any of the
clients.
<li>Move TE: trailers from <xref target="Messaging"/> into <xref target="trailers.limitations"/> (<eref target="https://github.com/httpwg/http-core/issues/18"/>)</li>
```

### Removed changed-line excerpts

```text
<t>
The presence of the keyword "trailers" indicates that the client is willing
to accept trailer fields in a chunked transfer coding, as defined in
<xref target="chunked.trailer.section"/>, on behalf of itself and any downstream
clients. For requests from an intermediary, this implies that either:
(a) all downstream clients are willing to accept trailer fields in the
forwarded response; or,
(b) the intermediary will attempt to buffer the response on behalf of
downstream recipients.
Note that HTTP/1.1 does not define any means to limit the size of a
chunked response such that an intermediary can be assured of buffering the
entire response.
</t>
A client can send a <x:ref>TE</x:ref> header field indicating "trailers"
is acceptable, as described in <xref target="field.te"/>, to inform the
server that it will not discard trailer fields.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR376-MERGE-99a79cf7 — Pull request #376

- Date: 2020-06-03T09:12:48-07:00
- Merge subject: Merge pull request #376 from httpwg/reschke-273
- PR: https://github.com/httpwg/http-core/pull/376
- Candidate issue reference(s), **unverified**: 273
- Commit: 99a79cf7033af99aee709e7ffe43f8bcafa5fd29
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<th>Field Name</th>
<th>Comments</th>
<td>standard</td>
<td>
(reserved)
</td>
<li>In <xref target="header.field.syntax"/>, adjust IANA "Close" entry for new registry format (<eref target="https://github.com/httpwg/http-core/issues/273"/>)</li>
<t>
The "Hypertext Transfer Protocol (HTTP) Field Name Registry" defines the
namespace for HTTP field names.
</t>
<t>
Any party can request registration of a HTTP field. See <xref
target="considerations.for.new.header.fields"/> for considerations to take
into account when creating a new HTTP field.
</t>
<t>
The "Hypertext Transfer Protocol (HTTP) Field Name Registry" is located at
<eref target="https://www.iana.org/assignments/http-fields/"/>.
Registration requests can be made by following the instructions located
```

### Removed changed-line excerpts

```text
<th>Header Field Name</th>
<th>Protocol</th>
<td>http</td>
<td>reserved</td>

<t>The "Hypertext Transfer Protocol (HTTP) Field Name Registry" defines the
namespace for HTTP field names.</t>

<t>Any party can request registration of a HTTP field. See <xref
target="considerations.for.new.header.fields"/> for considerations to take
into account when creating a new HTTP field.</t>

<t>The "Hypertext Transfer Protocol (HTTP) Field Name Registry" is located at
"https://www.iana.org/assignments/http-fields/". Registration requests can
be made by following the instructions located there or by sending an email to
the "ietf-http-wg@ietf.org" mailing list.</t>

<t>Field names are registered on the advice of a Designated Expert
(appointed by the IESG or their delegate). Fields with the status
'permanent' are Specification Required (using terminology from
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR393-MERGE-e26777df — Pull request #393

- Date: 2020-07-07T14:51:14-07:00
- Merge subject: Merge pull request #393 from httpwg/reschke-192
- PR: https://github.com/httpwg/http-core/pull/393
- Candidate issue reference(s), **unverified**: 192
- Commit: e26777df5ad9f69e118df0c86b4ea8b818c4dc7d
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="Semantics" x:rel="#abnf.extension.sender"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-cache-latest.parsed-abnf">
<x:ref>Cache-Control</x:ref> = cache-directive *( OWS "," OWS cache-directive )
<li><xref target="collected.abnf"/> now uses the sender variant of the "#" list expansion (<eref target="https://github.com/httpwg/http-core/issues/192"/>)</li>
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="Semantics" x:rel="#abnf.extension.sender"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-messaging-latest.parsed-abnf">
<x:ref>Connection</x:ref> = connection-option *( OWS "," OWS connection-option )
<x:ref>TE</x:ref> = [ t-codings *( OWS "," OWS t-codings ) ]
<x:ref>Transfer-Encoding</x:ref> = transfer-coding *( OWS "," OWS transfer-coding )
<x:ref>Upgrade</x:ref> = protocol *( OWS "," OWS protocol )
<li><xref target="collected.abnf"/> now uses the sender variant of the "#" list expansion (<eref target="https://github.com/httpwg/http-core/issues/192"/>)</li>
<section title="Sender Requirements" anchor="abnf.extension.sender">
<t>
<xref target="collected.abnf"/> shows the collected ABNF for senders
after the list constructs have been expanded.
</t>
<section title="Recipient Requirements" anchor="abnf.extension.recipient">
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="abnf.extension.sender"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-semantics-latest.parsed-abnf">
<x:ref>Allow</x:ref> = [ method *( OWS "," OWS method ) ]
<x:ref>Authentication-Info</x:ref> = [ auth-param *( OWS "," OWS auth-param ) ]
<x:ref>Content-Encoding</x:ref> = content-coding *( OWS "," OWS content-coding )
<x:ref>Content-Language</x:ref> = language-tag *( OWS "," OWS language-tag )
```

### Removed changed-line excerpts

```text


<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="Semantics" x:rel="#abnf.extension"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-cache-latest.parsed-abnf">
<x:ref>Cache-Control</x:ref> = [ cache-directive ] *( OWS "," OWS [ cache-directive
] )

<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="Semantics" x:rel="#abnf.extension"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-messaging-latest.parsed-abnf">
<x:ref>Connection</x:ref> = [ connection-option ] *( OWS "," OWS [ connection-option
] )
<x:ref>TE</x:ref> = [ t-codings ] *( OWS "," OWS [ t-codings ] )
<x:ref>Transfer-Encoding</x:ref> = [ transfer-coding ] *( OWS "," OWS [
transfer-coding ] )
<x:ref>Upgrade</x:ref> = [ protocol ] *( OWS "," OWS [ protocol ] )
<section title="Sender Requirements">
<section title="Recipient Requirements">
<t>
<xref target="collected.abnf"/> shows the collected ABNF for recipients
after the list constructs have been expanded.
</t>

```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR384-MERGE-ff88ac88 — Pull request #384

- Date: 2020-07-09T16:32:17+10:00
- Merge subject: Merge pull request #384 from httpwg/mnot-44
- PR: https://github.com/httpwg/http-core/pull/384
- Candidate issue reference(s), **unverified**: none recorded
- Commit: ff88ac88d881fae5d8fc533f5eca30fd5c85ab99
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<x:ref>HTTP-date</x:ref> = &lt;HTTP-date, see <xref target="Semantics" x:fmt="," x:sec="11.1.1.1"/>&gt;
<x:ref>field-name</x:ref> = &lt;field-name, see <xref target="Semantics" x:fmt="," x:sec="5.3"/>&gt;
<x:ref>quoted-string</x:ref> = &lt;quoted-string, see <xref target="Semantics" x:fmt="," x:sec="5.4.1.2"/>&gt;
<x:ref>token</x:ref> = &lt;token, see <xref target="Semantics" x:fmt="," x:sec="5.4.1.1"/>&gt;
<x:ref>comment</x:ref> = &lt;comment, see <xref target="Semantics" x:fmt="," x:sec="5.4.1.3"/>&gt;
<x:ref>field-name</x:ref> = &lt;field-name, see <xref target="Semantics" x:fmt="," x:sec="5.3"/>&gt;
<x:ref>field-value</x:ref> = &lt;field-value, see <xref target="Semantics" x:fmt="," x:sec="5.4"/>&gt;
<x:ref>obs-text</x:ref> = &lt;obs-text, see <xref target="Semantics" x:fmt="," x:sec="5.4.1.2"/>&gt;
<x:ref>quoted-string</x:ref> = &lt;quoted-string, see <xref target="Semantics" x:fmt="," x:sec="5.4.1.2"/>&gt;
<x:ref>token</x:ref> = &lt;token, see <xref target="Semantics" x:fmt="," x:sec="5.4.1.1"/>&gt;
</section>

<section title="Extending and Versioning HTTP" anchor="extending.versioning">

<t>
While HTTP's core semantics don't change between protocol versions, the
expression of them "on the wire" can change, and so the
HTTP version number changes when incompatible changes are made to the wire
format. Additionally, HTTP allows incremental, backwards-compatible
changes to be made to the protocol without changing its version through
```

### Removed changed-line excerpts

```text
<x:ref>HTTP-date</x:ref> = &lt;HTTP-date, see <xref target="Semantics" x:fmt="," x:sec="10.1.1.1"/>&gt;
<x:ref>field-name</x:ref> = &lt;field-name, see <xref target="Semantics" x:fmt="," x:sec="4.3"/>&gt;
<x:ref>quoted-string</x:ref> = &lt;quoted-string, see <xref target="Semantics" x:fmt="," x:sec="4.4.1.2"/>&gt;
<x:ref>token</x:ref> = &lt;token, see <xref target="Semantics" x:fmt="," x:sec="4.4.1.1"/>&gt;
<x:ref>comment</x:ref> = &lt;comment, see <xref target="Semantics" x:fmt="," x:sec="4.4.1.3"/>&gt;
<x:ref>field-name</x:ref> = &lt;field-name, see <xref target="Semantics" x:fmt="," x:sec="4.3"/>&gt;
<x:ref>field-value</x:ref> = &lt;field-value, see <xref target="Semantics" x:fmt="," x:sec="4.4"/>&gt;
<x:ref>obs-text</x:ref> = &lt;obs-text, see <xref target="Semantics" x:fmt="," x:sec="4.4.1.2"/>&gt;
<x:ref>quoted-string</x:ref> = &lt;quoted-string, see <xref target="Semantics" x:fmt="," x:sec="4.4.1.2"/>&gt;
<x:ref>token</x:ref> = &lt;token, see <xref target="Semantics" x:fmt="," x:sec="4.4.1.1"/>&gt;
<li>In <xref target="field.values"/>, update note about field ABNF  (<eref target="https://github.com/httpwg/http-core/issues/380"/>)</li>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR397-MERGE-9f0d9580 — Pull request #397

- Date: 2020-07-10T09:29:38+02:00
- Merge subject: Merge pull request #397 from httpwg/mnot-372
- PR: https://github.com/httpwg/http-core/pull/397
- Candidate issue reference(s), **unverified**: 372
- Commit: 9f0d9580279cc904fccf4e2d6108330bedb16477
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<x:dfn>request</x:dfn> message with a method (<xref
target="methods"/>) and request target. The request might also
contain header fields for request modifiers, client information, and
representation metadata (<xref target="header.and.trailer.fields"/>),
a payload body (<xref target="payload.body"/>) to be processed
in accordance with the method, and trailer fields for metadata
collected while sending the payload.
<x:dfn>response</x:dfn> messages, each including a success or error
code (<xref target="status.codes"/>). The response might also contain
header fields for server information, resource metadata, and representation
metadata (<xref target="header.and.trailer.fields"/>),
a payload body (<xref target="payload.body"/>) to be interpreted
in accordance with the status code, and trailer fields for metadata
collected while sending the payload.
<li>Rephrase prose in <xref target="operation"/> to become version-agnostic (<eref target="https://github.com/httpwg/http-core/issues/372"/>)</li>
```

### Removed changed-line excerpts

```text
<x:dfn>request</x:dfn> message, beginning with a method (<xref
target="methods"/>) and request target, followed by header fields containing request
modifiers, client information, and representation metadata (<xref
target="header.and.trailer.fields"/>), and finally a
payload body (if any, <xref target="payload.body"/>).
<x:dfn>response</x:dfn> messages, each beginning with a success or error
code (<xref target="status.codes"/>), possibly followed by header fields
containing server information, resource metadata, and representation
metadata (<xref target="header.and.trailer.fields"/>), and finally a
payload body (if any, <xref target="payload.body"/>).
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR408-MERGE-c65efc0e — Pull request #408

- Date: 2020-07-22T10:37:43-07:00
- Merge subject: Merge pull request #408 from httpwg/reschke-203
- PR: https://github.com/httpwg/http-core/pull/408
- Candidate issue reference(s), **unverified**: 203
- Commit: c65efc0e2c53a97b6be9b8042b02dabbc88339f9
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
order to properly handle this request.
<x:ref>Expect</x:ref> =      1#<x:ref>expectation</x:ref>
<x:ref>expectation</x:ref> = <x:ref>token</x:ref> [ "=" ( <x:ref>token</x:ref> / <x:ref>quoted-string</x:ref> ) *<x:ref>parameter</x:ref> ]
The only expectation defined by this specification is "100-continue"
(with no defined parameters).
</t>
<t>
A server that receives an Expect field value containing a member other than
<x:ref>Expect</x:ref> = expectation *( OWS "," OWS expectation )
<x:ref>expectation</x:ref> = token [ "=" ( token / quoted-string ) *parameter ]
<t>
Restore list-based grammar for <x:ref>Expect</x:ref> for compatibility with
RFC 2616.
(<xref target="field.expect"/>)
</t>
<li>In <xref target="field.expect"/>, change the ABNF back to be a list of expectations, as defined in RFC 2616 (<eref target="https://github.com/httpwg/http-core/issues/203"/>)</li>
```

### Removed changed-line excerpts

```text
order to properly handle this request. The only such expectation defined
by this specification is <x:ref>100-continue</x:ref>.
<x:ref>Expect</x:ref>  = "100-continue"
A server that receives an Expect field value other than
<x:ref>Expect</x:ref> = "100-continue"
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR435-MERGE-1b1efa4a — Pull request #435

- Date: 2020-08-19T11:29:38+10:00
- Merge subject: Merge pull request #435 from httpwg/mnot-6
- PR: https://github.com/httpwg/http-core/pull/435
- Candidate issue reference(s), **unverified**: 6
- Commit: 1b1efa4afc923bd7d1d92af9101abe617951ee2b
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<section title="Attacks using Shared-dictionary Compression" anchor="compression.attacks">
<t>
Some attacks on encrypted protocols use the differences in size created by
dynamic compression to reveal confidential information; for example, <xref
target="BREACH"/>. These attacks rely on creating a redundancy between
attacker-controlled content and the confidential information, such that a
dynamic compression algorithm using the same dictionary for both content
will compress more efficiently when the attacker-controlled content matches
parts of the confidential content.
</t>
<t>
HTTP messages can be compressed in a number of ways, including using TLS
compression, content-codings, transfer-codings, and other extension or
version-specific mechanisms.
</t>
<t>
The most effective mitigation for this risk is to disable compression on
sensitive data, or to strictly separate sensitive data from attacker-controlled
data so that they cannot share the same compression dictionary. With
careful design, a compression scheme can be designed in a way that is not
```

### Removed changed-line excerpts

_No removed changed-line excerpt was supplied in the bounded evidence record._

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR437-MERGE-5d9b94a7 — Pull request #437

- Date: 2020-08-26T23:04:56-07:00
- Merge subject: Merge pull request #437 from httpwg/mnot-404
- PR: https://github.com/httpwg/http-core/pull/437
- Candidate issue reference(s), **unverified**: 404
- Commit: 5d9b94a7d3a9f733ccb523d9fef8ef36622e3d77
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
Otherwise, if the request is received over a secured connection,
Example 2: the following message received over a secured connection
<section title="TLS Connection Initiation" anchor="tls.connection.initiation">
<t>
Conceptually, HTTP/TLS is simply sending HTTP messages over a connection
secured via TLS <xref target="RFC8446"/>.
</t>
<t>
The HTTP client also acts as the TLS client. It initiates a connection to
the server on the appropriate port and sends the TLS ClientHello to begin
the TLS handshake. When the TLS handshake has finished, the client may then
initiate the first HTTP request. All HTTP data &MUST; be sent as TLS
"application data", but is otherwise treated like a normal connection for
HTTP (including potential reuse as a persistent connection).
</t>
</section>

<li>In <xref target="tls.connection.initiation"/>, add text from RFC 2818 (<eref target="https://github.com/httpwg/http-core/issues/236"/>)</li>
<x:anchor-alias value="secured"/>

```

### Removed changed-line excerpts

```text
Otherwise, if the request is received over a TLS-secured TCP connection,
Example 2: the following message received over a TLS-secured TCP connection
specification, similar to how this specification defines origin server
access for resolution of the "http" (<xref target="http.uri"/>) and
"https" (<xref target="https.uri"/>) schemes.
</section>
<section title="Direct Authoritative Access" anchor="authoritative.access">
is specific to associating authority with whomever controls the origin
The "https" scheme associates authority based on the ability
of a server to use a private key associated with a certificate that
the client considers to be trustworthy for the identified host.
If a server presents a certificate that verifiably applies to the host,
along with proof that it controls the corresponding private key, then a
client will accept a secured connection to that server as being
authoritative for all origins with the same scheme and host.
A client is therefore relying upon a chain of trust, conveyed from some
trust anchor (which is usually prearranged or configured), through a
chain of certificates (e.g., <xref target="RFC5280"/>) to a final
certificate that binds a private key to the host name of the origin.
The handshake and certificate validation in
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR477-MERGE-1a140982 — Pull request #477

- Date: 2020-10-23T10:54:04+02:00
- Merge subject: Merge pull request #477 from httpwg/reschke-476
- PR: https://github.com/httpwg/http-core/pull/477
- Candidate issue reference(s), **unverified**: 476
- Commit: 1a140982925d6eda030085536d0e06983f5f6002
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<th>Comments</th>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
<td/>
```

### Removed changed-line excerpts

```text
<t>
Furthermore, the field name "*" is reserved, since using that name as
<table align="left">
<thead>
<tr>
<th>Field Name</th>
<th>Status</th>
<th>Ref.</th>
<th>Comments</th>
</tr>
</thead>
<tbody>
<tr>
<td>*</td>
<td>standard</td>
<td>
<xref target="field.vary" format="counter"/>
</td>
<td>
(reserved)
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR479-MERGE-cb06e74a — Pull request #479

- Date: 2020-10-27T12:02:18+01:00
- Merge subject: Merge pull request #479 from httpwg/mnot-473
- PR: https://github.com/httpwg/http-core/pull/479
- Candidate issue reference(s), **unverified**: 473
- Commit: cb06e74ac9408f407903a180da9c9a621d094d81
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
a cache recipient &SHOULD; match the field value
<li>In <xref target="storing.fields"/>, make it clear that only response headers need be stored (<eref target="https://github.com/httpwg/http-core/issues/457"/>)</li>
<li>In <xref target="expiration.model"/>, remove spurious "UTC" (<eref target="https://github.com/httpwg/http-core/issues/472"/>)</li>
<li>In <xref target="expiration.model"/>, correct the date-related rule names to consider case-insensitive (<eref target="https://github.com/httpwg/http-core/issues/473"/>)</li>
HTTP-date is case sensitive. Note that <xref target="Caching" x:fmt="of" x:rel="#expiration.model"/> relaxes this for cache recipients.
</t>
<t>
<li>In <xref target="http.date"/>, mention that caching relaxes date sensitivity (<eref target="https://github.com/httpwg/http-core/issues/473"/>)</li>
```

### Removed changed-line excerpts

```text
a cache recipient &SHOULD; match day, week, and time-zone names
<li>In <xref target="storing.fields"/>, make it clear that only response headers need be stored (<eref target="https://github.com/httpwg/http-core/issues/457"/>)</li>
<li>In <xref target="expiration.model"/>, remove spurious "UTC" (<eref target="https://github.com/httpwg/http-core/issues/472"/>)</li>
HTTP-date is case sensitive.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR487-MERGE-f443d143 — Pull request #487

- Date: 2020-11-12T16:43:46+11:00
- Merge subject: Merge pull request #487 from httpwg/mnot-448
- PR: https://github.com/httpwg/http-core/pull/487
- Candidate issue reference(s), **unverified**: 448
- Commit: f443d143c8ce85e094da7cfbd46e6d55014c728a
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<section title="Field Extensibility" anchor="field-extensibility">
<t>
HTTP's most widely used extensibility point is the definition of new header and
trailer fields.
</t>
<t>
New fields can be defined such that, when they are understood by a
recipient, they override or enhance the interpretation of previously
defined fields, define preconditions on request evaluation, or
refine the meaning of responses.
</t>
<t>
However, defining a field doesn't guarantee its deployment or recognition
by recipients. Most fields are designed with the expectation that a recipient
can safely ignore (but forward downstream) any field not recognized.
In other cases, the sender's ability to understand a given field might be
indicated by its prior communication, perhaps in the protocol version
or fields that it sent in prior messages, or its use of a specific media type.
Likewise, direct inspection of support might be possible through an
OPTIONS request or by interacting with a defined well-known URI
```

### Removed changed-line excerpts

```text
<section title="Field Name Extensibility" anchor="field-extensibility">
<t>
There is no limit on the introduction of new field names, each presumably
defining new semantics.
</t>
<t>
New fields can be defined such that, when they are understood by a
recipient, they might override or enhance the interpretation of previously
defined fields, define preconditions on request evaluation, or
refine the meaning of responses.
</t>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR528-MERGE-41377f16 — Pull request #528

- Date: 2020-11-23T09:32:39+01:00
- Merge subject: Merge pull request #528 from httpwg/reschke-506
- PR: https://github.com/httpwg/http-core/pull/528
- Candidate issue reference(s), **unverified**: 506
- Commit: 41377f16a229769f3ed847bfb21f95eee218cd70
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
and the cache directive names summarized in the table below.
<?BEGININC build/draft-ietf-httpbis-cache-latest.cache-directives ?>
<!--AUTOGENERATED FROM extract-cache-directives-defs.xslt, do not edit manually-->
<table align="left" anchor="iana.cache.directive.registration.table">
<thead>
<tr>
<th>Cache Directive</th>
<th>Reference</th>
</tr>
</thead>
<tbody>
<tr>
<td>max-age</td>
<td>
<xref target="cache-request-directive.max-age"/>, <xref target="cache-response-directive.max-age"/>
</td>
</tr>
<tr>
<td>max-stale</td>
<td>
```

### Removed changed-line excerpts

```text
<?BEGININC build/draft-ietf-httpbis-cache-latest.cache-directives ?>
<!--AUTOGENERATED FROM extract-cache-directives-defs.xslt, do not edit manually-->
<table align="left" anchor="iana.cache.directive.registration.table">
<thead>
<tr>
<th>Cache Directive</th>
<th>Reference</th>
</tr>
</thead>
<tbody>
<tr>
<td>max-age</td>
<td>
<xref target="cache-request-directive.max-age"/>, <xref target="cache-response-directive.max-age"/>
</td>
</tr>
<tr>
<td>max-stale</td>
<td>
<xref target="cache-request-directive.max-stale"/>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR524-MERGE-b59bc63e — Pull request #524

- Date: 2020-11-26T08:10:47+11:00
- Merge subject: Merge pull request #524 from httpwg/mnot-444
- PR: https://github.com/httpwg/http-core/pull/524
- Candidate issue reference(s), **unverified**: 444
- Commit: b59bc63ea870f1443c808a968c81cdb89f932782
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
hypertext information systems. It is typically used for distributed information systems, where
obsoleted by "HTTP/1.1" <xref target="Messaging"/>.
and "HTTP/1.1" <xref target="Messaging"/>.
```

### Removed changed-line excerpts

```text
hypertext information systems. HTTP is defined by a series of documents
that collectively form the HTTP/1.1 specification:
</t>
<ul>
<li>"HTTP Semantics" <xref target="Semantics"/></li>
<li>"HTTP Caching" (this document)</li>
<li>"HTTP/1.1 Messaging" <xref target="Messaging"/></li>
</ul>
<t>
HTTP is typically used for distributed information systems, where
obsoleted by "HTTP/1.1 Messaging" <xref target="Messaging"/>.
and "HTTP/1.1 Messaging" <xref target="Messaging"/>.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR541-MERGE-6852136f — Pull request #541

- Date: 2020-11-30T10:43:13+01:00
- Merge subject: Merge pull request #541 from httpwg/fielding-i510
- PR: https://github.com/httpwg/http-core/pull/541
- Candidate issue reference(s), **unverified**: 510
- Commit: 6852136fc7275539b540fab7442fb4a1e04ab1cc
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
validator;</li>
<li>The validator is about to be used by a client in an
<x:ref>If-Modified-Since</x:ref>,
<li>That cache entry includes a <x:ref>Date</x:ref> value which is
at least one second after the Last-Modified value and
the client has reason to believe that they were generated by the
same clock or that there is enough difference between the Last-Modified
and Date values to make clock synchronization issues unlikely;</li>
<li>That cache entry includes a <x:ref>Date</x:ref> value which is
at least one second after the Last-Modified value and
the cache has reason to believe that they were generated by the
same clock or that there is enough difference between the Last-Modified
and Date values to make clock synchronization issues unlikely.</li>
```

### Removed changed-line excerpts

```text
validator.</li>
<li>The validator is about to be used by a client in an <x:ref>If-Modified-Since</x:ref>,
<li>That cache entry includes a <x:ref>Date</x:ref> value, which gives the
time when the origin server sent the original response, and</li>
<li><ul>
<li>The presented Last-Modified time is at least one second before the Date
value, and the client has reason to believe that they were generated by the
same clock, or</li>
<li>there is enough difference between the presented
Last-Modified time and Date value to make clock synchronisation issues
unlikely, in the judgement of the client.</li>
</ul></li>
<li>That cache entry includes a <x:ref>Date</x:ref> value, which gives the
time when the origin server sent the original response, and</li>
<li><ul>
<li>The presented Last-Modified time is at least one second before the Date
value, and the cache has reason to believe that they were generated by the
same clock, or</li>
<li>there is enough difference between the presented
Last-Modified time and Date value to make clock synchronisation issues
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR536-MERGE-988b3ca2 — Pull request #536

- Date: 2020-12-10T18:26:27-08:00
- Merge subject: Merge pull request #536 from httpwg/reschke-531
- PR: https://github.com/httpwg/http-core/pull/536
- Candidate issue reference(s), **unverified**: 531
- Commit: 988b3ca2c93c4862e4b7b000c388d8bceee75f56
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<x:ref>transfer-coding</x:ref> =
&lt;transfer-coding, see <xref target="field.te"/>&gt;
; defined in <xref target="field.te"/>
They are used in the <x:ref>Transfer-Encoding</x:ref>
(<xref target="field.transfer-encoding"/>) and <x:ref>TE</x:ref>
(<xref target="field.te"/>) header fields (the latter also
defining the "transfer-coding" grammar).
<x:defines>transfer-coding</x:defines>
<x:ref>transfer-coding</x:ref> = &lt;transfer-coding, see <xref target="Semantics" x:fmt="," x:sec="10.1.4"/>&gt;
<li>In <xref target="transfer.codings"/>, moved transfer-coding ABNF to <xref target="field.te"/> (<eref target="https://github.com/httpwg/http-core/issues/531"/>)</li>
<x:anchor-alias value="transfer-coding"/>
<x:anchor-alias value="transfer-parameter"/>
optional parameters (except for the special case "trailers").
</t>
<sourcecode type="abnf7230"><iref primary="true" item="Grammar" subitem="TE"/><iref primary="true" item="Grammar" subitem="t-codings"/><iref primary="true" item="Grammar" subitem="transfer-coding"/><iref primary="true" item="Grammar" subitem="transfer-parameter"/>
<x:ref>TE</x:ref>                 = #<x:ref>t-codings</x:ref>
<x:ref>t-codings</x:ref>          = "trailers" / ( <x:ref>transfer-coding</x:ref> [ <x:ref>weight</x:ref> ] )
<x:ref>transfer-coding</x:ref>    = <x:ref>token</x:ref> *( <x:ref>OWS</x:ref> ";" <x:ref>OWS</x:ref> <x:ref>transfer-parameter</x:ref> )
<x:ref>transfer-parameter</x:ref> = <x:ref>token</x:ref> <x:ref>BWS</x:ref> "=" <x:ref>BWS</x:ref> ( <x:ref>token</x:ref> / <x:ref>quoted-string</x:ref> )
<x:ref>t-codings</x:ref> = "trailers" / ( transfer-coding [ weight ] )
```

### Removed changed-line excerpts

```text
<x:anchor-alias value="transfer-coding"/>
<x:anchor-alias value="transfer-extension"/>
<sourcecode type="abnf7230"><iref primary="true" item="Grammar" subitem="transfer-coding"/>
<x:ref>transfer-coding</x:ref> = <x:ref>token</x:ref> *( <x:ref>OWS</x:ref> ";" <x:ref>OWS</x:ref> <x:ref>transfer-parameter</x:ref> )
</sourcecode>
<t anchor="rule.parameter">
<x:anchor-alias value="transfer-parameter"/>
Parameters are in the form of a name=value pair.
</t>
<sourcecode type="abnf7230"><iref primary="true" item="Grammar" subitem="transfer-parameter"/>
<x:ref>transfer-parameter</x:ref> = <x:ref>token</x:ref> <x:ref>BWS</x:ref> "=" <x:ref>BWS</x:ref> ( <x:ref>token</x:ref> / <x:ref>quoted-string</x:ref> )
</sourcecode>
They are used in the <x:ref>TE</x:ref> (<xref target="field.te"/>) and
<x:ref>Transfer-Encoding</x:ref> (<xref target="field.transfer-encoding"/>)
header fields.
<x:ref>transfer-coding</x:ref> = token *( OWS ";" OWS transfer-parameter )
<x:ref>transfer-parameter</x:ref> = token BWS "=" BWS ( token / quoted-string )
<t>
The rule below is defined in <xref target="Messaging"/>;
</t>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR664-MERGE-75df289a — Pull request #664

- Date: 2021-01-08T10:54:47-08:00
- Merge subject: Merge pull request #664 from httpwg/mnot-658
- PR: https://github.com/httpwg/http-core/pull/664
- Candidate issue reference(s), **unverified**: 658
- Commit: 75df289a3a04417cbfe1c07be533cd07d108cbaa
- Changed specification files: draft-ietf-httpbis-cache-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
received precondition header fields and their precedence. In summary, the <x:ref>If-Match</x:ref> and
applicable to a cache, and <x:ref>If-None-Match</x:ref> takes precedence over
<x:ref>If-Modified-Since</x:ref>. See <xref target="precedence"/> for
a complete specification of precondition precedence.
```

### Removed changed-line excerpts

```text
received precondition header fields and their precedence, as defined in
<xref target="precedence"/>. The <x:ref>If-Match</x:ref> and
applicable to a cache.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR671-MERGE-d5a12626 — Pull request #671

- Date: 2021-01-12T06:10:01+01:00
- Merge subject: Merge pull request #671 from httpwg/mnot-669
- PR: https://github.com/httpwg/http-core/pull/671
- Candidate issue reference(s), **unverified**: 669
- Commit: d5a126266a74ba1952dce052b258f8f850393959
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<t>
If a request contains an <x:ref>If-Modified-Since</x:ref> header field and
the <x:ref>Last-Modified</x:ref> header field is not present in a selected
stored response, a cache &SHOULD; use the stored response's
<x:ref>Date</x:ref> field value (or, if no Date field is present, the time
that the stored response was received) to evaluate the conditional.
</t>
<t>
A recipient with a clock that receives a response with an invalid Date
header field value &MAY; replace that value with the time that
response was received.
</t>
<li>In <xref target="field.date"/>, specify that recipients can replace an invalid Date header field value with the time received (<eref target="https://github.com/httpwg/http-core/issues/669"/>)</li>
```

### Removed changed-line excerpts

```text
If the field value is "*", or if the field value is a list of entity-tags
and at least one of them matches the entity-tag of the selected stored
response, a cache recipient &SHOULD; generate a
<x:ref>304 (Not Modified)</x:ref> response (using the metadata of the
selected stored response) instead of sending that stored response.
A cache recipient &SHOULD; generate a <x:ref>304 (Not Modified)</x:ref>
response (using the metadata of the selected stored response) if one of the
following cases is true:
<ol>
<li>
the selected stored response has a <x:ref>Last-Modified</x:ref>
field value that is earlier than or equal to the conditional timestamp;
</li>
<li>
no <x:ref>Last-Modified</x:ref> header field is present in the selected stored
response, but it has a <x:ref>Date</x:ref> field value that is earlier than
or equal to the conditional timestamp; or,
</li>
<li>
neither <x:ref>Last-Modified</x:ref> nor <x:ref>Date</x:ref> is present
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR720-MERGE-b582afe0 — Pull request #720

- Date: 2021-01-31T19:58:53+01:00
- Merge subject: Merge pull request #720 from httpwg/reschke-714
- PR: https://github.com/httpwg/http-core/pull/720
- Candidate issue reference(s), **unverified**: 714
- Commit: b582afe0feef025d44d038dc9b452ee68fbdfe1b
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<t>
A representation could be encoded with multiple content codings. However, most
content codings are alternative ways to accomplish the same purpose
(e.g., data compression). When selecting between multiple content codings that
have the same purpose, the acceptable content coding with the highest
non-zero qvalue is preferred.
</t>
<li>In <xref target="field.accept-encoding"/>, clarify that selection <em>between</em> multiple acceptable codings is only relevant when they have the same purpose (<eref target="https://github.com/httpwg/http-core/issues/714"/>)</li>
```

### Removed changed-line excerpts

```text
<li>If multiple content-codings are acceptable, then the acceptable
content-coding with the highest non-zero qvalue is preferred.</li>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR768-MERGE-9f33245b — Pull request #768

- Date: 2021-02-16T10:23:10-08:00
- Merge subject: Merge pull request #768 from httpwg/mnot-749
- PR: https://github.com/httpwg/http-core/pull/768
- Candidate issue reference(s), **unverified**: 749
- Commit: 9f33245b3175f5d98763928be12988a22db8d5e1
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
HTTP/1.1 does not define any means to limit the size of a
entire response. Additionally, very large chunk sizes may cause overflows
or loss of precision if their values are not represented accurately in a
receiving implementation. Therefore, recipients &MUST; anticipate
potentially large decimal numerals and prevent parsing errors due to
integer conversion overflows or precision loss due to integer
representation.
<li>In <xref target="chunked.encoding"/>, clarify large chunk handling issues (<eref target="https://github.com/httpwg/http-core/issues/749"/>)</li>
or precision loss due to integer conversion
<li>In <xref target="field.content-length"/>, be more explicit about invalid and incorrect values (<eref target="https://github.com/httpwg/http-core/issues/748"/> and <eref target="https://github.com/httpwg/http-core/issues/749"/>)</li>
```

### Removed changed-line excerpts

```text
Note that HTTP/1.1 does not define any means to limit the size of a
entire response.
<li>In <xref target="field.content-length"/>, be more explicit about invalid and incorrect values (<eref target="https://github.com/httpwg/http-core/issues/748"/>)</li>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR803-MERGE-bb3c9629 — Pull request #803

- Date: 2021-03-24T19:36:35-07:00
- Merge subject: Merge pull request #803 from httpwg/reschke-287
- PR: https://github.com/httpwg/http-core/pull/803
- Candidate issue reference(s), **unverified**: 287
- Commit: bb3c96294008c7ce6192d50169bfbbd872f481db
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<xref target="Semantics" x:rel="#conformance"/> defines conformance criteria and contains considerations regarding error handling.
<x:ref>field-name</x:ref>    = &lt;field-name, see <xref target="fields.names"/>&gt;
<x:has anchor="fields.names"/>
See <xref target="Semantics" x:rel="#acks"/>.
are defined in <xref target="Semantics" x:rel="#conformance"/>.
<x:ref>field-name</x:ref>    = &lt;field-name, see <xref target="fields.names"/>&gt;
<x:ref>field-value</x:ref>   = &lt;field-value, see <xref target="fields.values"/>&gt;
as described in <xref target="Semantics" x:rel="#conformance"/>.
<section title="Negotiating Transfer Codings" anchor="transfer.coding.negotiation">
<x:has anchor="fields.names"/>
<x:has anchor="fields.values"/>
<section title="Conversion of Content-Encoding" anchor="conversion.of.content-encoding">
<section title="Conversion of Content-Transfer-Encoding" anchor="conversion.of.content-transfer-encoding">
See <xref target="Semantics" x:rel="#acks"/>.
<xref target="fields.components"/> defines some generic syntactic
<section title="Length Requirements" anchor="length.requirements">
<section title="Error Handling" anchor="error.handling">
(<xref target="representation.data.and.metadata"/>).
<section title="Field Names" anchor="fields.names">
"Hypertext Transfer Protocol (HTTP) Field Name Registry"; see <xref target="fields.registry"/>.
```

### Removed changed-line excerpts

```text
<xref target="Semantics-conformance"/> defines conformance criteria and contains considerations regarding error handling.
<x:ref>field-name</x:ref>    = &lt;field-name, see <xref target="field-names"/>&gt;
<x:has anchor="field-names"/>
<x:has anchor="Semantics-acks" target="acks"/>
<x:has anchor="Semantics-conformance" target="conformance"/>
See <xref target="Semantics-acks"/>.
are defined in <xref target="Semantics-conformance"/>.
<x:ref>field-name</x:ref>    = &lt;field-name, see <xref target="field-names"/>&gt;
<x:ref>field-value</x:ref>   = &lt;field-value, see <xref target="field-values"/>&gt;
as described in <xref target="Semantics-conformance"/>.
<section title="Negotiating Transfer Codings" anchor="transfer-coding-negotiation">
<x:has anchor="field-names"/>
<x:has anchor="field-values"/>
<x:has anchor="Semantics-acks" target="acks"/>
<x:has anchor="Semantics-conformance" target="conformance"/>
<section title="Conversion of Content-Encoding" anchor="conversion.content-encoding">
<section title="Conversion of Content-Transfer-Encoding" anchor="conversion.content-transfer-encoding">
See <xref target="Semantics-acks"/>.
<xref target="field-components"/> defines some generic syntactic
<section title="Length Requirements" anchor="length-requirements">
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR802-MERGE-faf561e7 — Pull request #802

- Date: 2021-03-25T15:49:41-07:00
- Merge subject: Merge pull request #802 from httpwg/fielding-i722
- PR: https://github.com/httpwg/http-core/pull/802
- Candidate issue reference(s), **unverified**: none recorded
- Commit: faf561e7a8981d6bd2edd53961481a1e4e0cde0e
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
The target URI is the <x:ref>request-target</x:ref> when the
request-target is in <x:ref>absolute-form</x:ref>. In that case,
a server will parse the URI into its generic components for further
evaluation.
Otherwise, the server reconstructs the target URI from the connection
context and various parts of the request message in order to identify the
target resource (<xref target="target.resource"/>):
If the server's configuration provides for a fixed URI scheme, or a scheme
is provided by a trusted outbound gateway, that scheme is used for the
target URI. This is common in large-scale deployments because a gateway
server will receive the client's connection context and replace that with
their own connection to the inbound server.
If the request-target is in <x:ref>authority-form</x:ref>,
the target URI's authority component is the request-target.
Otherwise, the target URI's authority component is the field value of the
<x:ref>Host</x:ref> header field. If there is no <x:ref>Host</x:ref>
header field or if its field value is empty or invalid,
the target URI's authority component is empty.
<x:ref>path</x:ref> and <x:ref>query</x:ref> component is empty.
Otherwise, the target URI's combined <x:ref>path</x:ref> and
```

### Removed changed-line excerpts

```text
Since the request-target often contains only part of the user agent's
target URI, a server constructs its value to properly service the request
(<xref target="target.resource"/>).
If the <x:ref>request-target</x:ref> is in <x:ref>absolute-form</x:ref>,
the target URI is the same as the request-target. Otherwise, the
target URI is constructed as follows:
If the server's configuration (or outbound gateway) provides a fixed URI
scheme, that scheme is used for the target URI.
If the server's configuration (or outbound gateway) provides a fixed URI
<x:ref>authority</x:ref> component, that authority is used for the
target URI. If not, then if the request-target is in
<x:ref>authority-form</x:ref>, the target URI's authority
component is the same as the request-target.
If not, then if a <x:ref>Host</x:ref> header field is supplied with a
non-empty field value, the authority component is the same as the
Host field value. Otherwise, the authority component is assigned
the default name configured for the server and, if the connection's
incoming TCP port number differs from the default port for the target
URI's scheme, then a colon (":") and the incoming port number (in
decimal form) are appended to the authority component.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR810-MERGE-d179d380 — Pull request #810

- Date: 2021-03-26T09:01:55-07:00
- Merge subject: Merge pull request #810 from httpwg/mnot-793
- PR: https://github.com/httpwg/http-core/pull/810
- Candidate issue reference(s), **unverified**: 793
- Commit: d179d3807dcb9b8ea928292e88dee96b91b1f481
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<li>In <xref target="decoding.chunked"/>, don't remove the Trailer header field (<eref target="https://github.com/httpwg/http-core/issues/793"/>)</li>
<t>
Because the <x:ref>Trailer</x:ref> field is not removed by intermediaries,
it can also be used by downstream recipients to discover when a
trailer field has been removed from a message.
</t>
<li>In <xref target="field.trailer"/>, note that the Trailer field can be used to discover deleted trailers (<eref target="https://github.com/httpwg/http-core/issues/793"/>)</li>
```

### Removed changed-line excerpts

```text
Remove Trailer from existing header fields
<li>Trailer (<xref target="field.trailer"/>)</li>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR813-MERGE-a2c8b97a — Pull request #813

- Date: 2021-03-26T09:13:22-07:00
- Merge subject: Merge pull request #813 from httpwg/fielding-i678
- PR: https://github.com/httpwg/http-core/pull/813
- Candidate issue reference(s), **unverified**: none recorded
- Commit: a2c8b97a2132400ab12d4d36bdc443f997b57ecf
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<iref primary="false" item="close" x:for-anchor=""/>
connection. HTTP implementations &SHOULD; support persistent connections.
<x:ref>Connection</x:ref> header field
(<xref target="field.connection"/>), if any:
<li>If the <x:ref>close</x:ref> connection option is present
(<xref target="persistent.tear-down"/>), the
send the <x:ref>close</x:ref> connection option in every request message.
send the <x:ref>close</x:ref> connection option in every response message
that does not have a <x:ref>1xx (Informational)</x:ref> status code.
sends or receives a <x:ref>close</x:ref> connection option or receives an
<iref primary="true" item="close" x:for-anchor=""/>
<x:anchor-alias value="close"/>
The "close" connection option is defined as a signal that the sender
will close this connection after completion of the response.
A sender &SHOULD; send a <x:ref>Connection</x:ref> header field
(<xref target="field.connection"/>) containing the close connection option
when it intends to close a connection. For example,
<sourcecode type="http-message">
Connection: close
</sourcecode>
```

### Removed changed-line excerpts

```text
connection. The "<x:ref>close</x:ref>" connection option is used to signal
that a connection will not persist after the current request/response.
HTTP implementations &SHOULD; support persistent connections.
<x:ref>Connection</x:ref> header field (<xref target="field.connection"/>), if any:
<li>If the "<x:ref>close</x:ref>" connection option is present, the
send the "close" connection option in every request message.
send the "close" connection option in every response message that
does not have a <x:ref>1xx (Informational)</x:ref> status code.
sends or receives a "<x:ref>close</x:ref>" connection option or receives an
<t anchor="field.close">
<iref primary="true" item="Fields" subitem="Close" x:for-anchor=""/>
<rdf:Description>
<comments xmlns="urn:ietf:id:draft-ietf-httpbis-p2-semantics#">(reserved)</comments>
</rdf:Description>
Note that the field name "Close" is reserved, since using that name as
an HTTP header field might conflict with the "close" connection defined
above.
</t>
<iref primary="false" item="close" x:for-anchor=""/>
The <x:ref>Connection</x:ref> header field
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR794-MERGE-f4a5eea4 — Pull request #794

- Date: 2021-03-26T11:02:34+01:00
- Merge subject: Merge pull request #794 from httpwg/mnot-771
- PR: https://github.com/httpwg/http-core/pull/794
- Candidate issue reference(s), **unverified**: none recorded
- Commit: f4a5eea464d8e05d639fc126bae68e18230adaee
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<sourcecode type="http-message">
</sourcecode>
<sourcecode type="http-message">
</sourcecode>
<sourcecode type="http-message">
</sourcecode>
<sourcecode type="http-message">
</sourcecode>
<sourcecode type="http-message">
</sourcecode>
<sourcecode type="http-message">
</sourcecode>
<sourcecode type="http-message">
</sourcecode>
<sourcecode type="http-message">
</sourcecode>
<sourcecode type="http-message">
Transfer-Encoding: gzip, chunked
</sourcecode>
<sourcecode type="pseudocode">
```

### Removed changed-line excerpts

```text
<artwork type="message/http; msgtype=&#34;request&#34;" x:indent-with="  ">
</artwork>
<artwork type="message/http; msgtype=&#34;request&#34;" x:indent-with="  ">
</artwork>
<artwork type="message/http; msgtype=&#34;request&#34;" x:indent-with="  ">
</artwork>
<artwork type="message/http; msgtype=&#34;request&#34;" x:indent-with="  ">
</artwork>
<artwork type="message/http; msgtype=&#34;request&#34;" x:indent-with="  ">
</artwork>
<artwork type="message/http; msgtype=&#34;request&#34;" x:indent-with="  ">
</artwork>
<artwork type="example" x:indent-with="  ">
</artwork>
<artwork type="example" x:indent-with="  ">
</artwork>
<artwork type="example">
Transfer-Encoding: gzip, chunked
</artwork>
<artwork type="code">
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR812-MERGE-7bbec4fe — Pull request #812

- Date: 2021-03-26T11:39:08+01:00
- Merge subject: Merge pull request #812 from httpwg/mnot-788
- PR: https://github.com/httpwg/http-core/pull/812
- Candidate issue reference(s), **unverified**: 788
- Commit: 7bbec4fef5a4447c90e5d57d752ff7bba8d1e175
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
The "http" and "https" URI are normalized and compared according to the
methods defined in <xref target="RFC3986" x:fmt="of" x:sec="6"/>, using
the defaults described above for each scheme.
HTTP does not require use of a specific method for determining
equivalence. For example, a cache key might be compared as a simple
string, after syntax-based normalization, or after scheme-based
normalization.
<t>
Two HTTP URIs that are equivalent after normalization (using any method)
can be assumed to identify the same resource, and any HTTP component &MAY;
perform normalization. As a result, distinct resources &SHOULD-NOT; be
identified by HTTP URIs that are equivalent after normalization (using any
method defined in <xref target="RFC3986" x:fmt="of" x:sec="6.2"/>).
</t>
<t>
Scheme-based normalization (<xref target="RFC3986" x:fmt="of"
x:sec="6.2.3"/>) of "http" and "https" URIs involves the following
additional rules:
</t>
<ul>
```

### Removed changed-line excerpts

```text
Since the "http" and "https" schemes conform to the URI generic syntax,
such URIs are normalized and compared according to the algorithm defined
in <xref target="RFC3986" x:fmt="of" x:sec="6"/>, using the defaults
described above for each scheme.
If the port is equal to the default port for a scheme, the normal form is
to omit the port subcomponent. When not being used as the
target of an OPTIONS request, an empty path component is equivalent
to an absolute path of "/", so the normal form is to provide a path of "/"
instead. The scheme and host are case-insensitive and normally provided in
lowercase; all other components are compared in a case-sensitive manner.
Characters other than those in the "reserved" set are equivalent to their
percent-encoded octets: the normal form is to not encode them
(see Sections <xref target="RFC3986" x:fmt="number" x:sec="2.1"/> and
<xref target="RFC3986" x:fmt="number" x:sec="2.2"/> of
<xref target="RFC3986"/>).
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR820-MERGE-9f49691a — Pull request #820

- Date: 2021-03-30T08:31:53+11:00
- Merge subject: Merge pull request #820 from httpwg/fielding-active
- PR: https://github.com/httpwg/http-core/pull/820
- Candidate issue reference(s), **unverified**: none recorded
- Commit: 9f49691adf4f85eb9ff3495bfe2acc8cfb7c8299
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
(<xref target="target.resource"/>) when it receives a non-error status
code in response to
A cache &MAY; invalidate other URIs when it receives a non-error status
code in response to an unsafe request method (including methods whose
safety is unknown).
fields (if present) are candidates for invalidation; other URIs might be
discovered through mechanisms not specified in this document.
applications use data after it is retrieved from an HTTP cache. For example, a
from the target URI's <x:ref>authority</x:ref> component, except that it
sends the scheme's default port if the target URI elides the port.
fully closed connection, such as another request sent by the
A server &MUST-NOT; apply a request to the target resource until it
receives the entire request header section, since later header field lines
might include conditionals, authentication credentials, or deliberately
misleading duplicate header fields that could impact request processing.
A recipient that receives a message with a major version number that it
implements and a minor version number higher than what it implements
&SHOULD; process the message as if it
A client that receives a response while it is still sending the associated
request &SHOULD; continue sending that request, unless it receives
```

### Removed changed-line excerpts

```text
(<xref target="target.resource"/>) when a non-error status code is received in response to
A cache &MAY; invalidate other URIs when a non-error status code is received
in response to an unsafe request method (including methods whose safety is unknown).
fields (if present) are candidates for invalidation; other URIs might be discovered
through mechanisms not specified in this document.
applications use data after it is retrieved from a HTTP cache. For example, a
from the target URI's <x:ref>authority</x:ref> component, except that the
scheme's default port is sent if the target URI elides the port.
fully closed connection, such as another request that was sent by the
A server &MUST-NOT; apply a request to the target resource until the entire
request header section is received, since later header field lines might
include conditionals, authentication credentials, or deliberately misleading
duplicate header fields that would impact request processing.
When an HTTP message is received with a major version number that the
recipient implements, but a higher minor version number than what the
recipient implements, the recipient &SHOULD; process the message as if it
A client that receives a response while the associated request is
still being sent &SHOULD; continue sending that request, unless it receives
connection option. In contrast, a connection-specific field that
is received without a corresponding connection option usually indicates
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR898-MERGE-1b342a6f — Pull request #898

- Date: 2021-07-09T13:08:05-07:00
- Merge subject: Merge pull request #898 from httpwg/mnot-896b
- PR: https://github.com/httpwg/http-core/pull/898
- Candidate issue reference(s), **unverified**: 896
- Commit: 1b342a6fdbd9363ada395e3c42df1c94a6035fd3
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<t>
Unless the caveat above applies, an origin server &MUST; reject
a request if any scheme-specific requirements are not met.
In particular, a request for an "https" resource &MUST; be rejected unless it has been
received over a connection that has been secured via a certificate
valid for that target URI's origin, as defined by <xref target="https.uri"/>.
</t>
<t>
Explicit requirements have been added to check the target URI scheme's semantics
and reject requests that don't meet any associated requirements.
(<xref target="routing.reject"/>)
</t>
<li>In <xref target="routing.reject"/>, check all target URIs for scheme semantic mismatches (<eref target="https://github.com/httpwg/http-core/issues/896"/>)</li>
```

### Removed changed-line excerpts

_No removed changed-line excerpt was supplied in the bounded evidence record._

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR853-MERGE-f6e1eff3 — Pull request #853

- Date: 2021-07-09T15:35:42-07:00
- Merge subject: Merge pull request #853 from httpwg/reschke-852
- PR: https://github.com/httpwg/http-core/pull/853
- Candidate issue reference(s), **unverified**: 852
- Commit: f6e1eff3951917bb68caf918ed2b1e5be15a107b
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
Response splitting (a.k.a., CRLF injection) is a common technique, used in
<reference anchor="Klein" target="https://packetstormsecurity.com/papers/general/whitepaper_httpresponse.pdf">
connection for "hung" requests (which indicate that the client ought to stop
<li>In <xref target="alpn.registration"/>, update the ALPN protocol ID for HTTP/1.1 (<eref target="https://github.com/httpwg/http-core/issues/49"/>)</li>
<section title="Acknowledgements" anchor="acks" numbered="false">
```

### Removed changed-line excerpts

```text
Response splitting (a.k.a, CRLF injection) is a common technique, used in
<reference anchor="Klein" target="http://packetstormsecurity.com/papers/general/whitepaper_httpresponse.pdf">
connection for "hung" requests (which indicate that the client ought stop
<li>In <xref target="alpn.registration"/>, update the APLN protocol id for HTTP/1.1 (<eref target="https://github.com/httpwg/http-core/issues/49"/>)</li>
<section title="Acknowledgments" anchor="acks" numbered="false">
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR907-MERGE-1f7eb27f — Pull request #907

- Date: 2021-07-24T10:12:24-07:00
- Merge subject: Merge pull request #907 from httpwg/fielding-i846
- PR: https://github.com/httpwg/http-core/pull/907
- Candidate issue reference(s), **unverified**: 846
- Commit: 1f7eb27f6d267487a8ae8acfbd1f7331cfb95fc0
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<xref target="HTTP" x:rel="#conformance"/> defines conformance criteria and contains considerations regarding error handling.
<xref target="HTTP"/> defines the following rules:
cache. See <xref target="HTTP" x:fmt="of" x:rel="#terminology"/>
(<xref target="HTTP11" x:rel="#security.considerations"/>)
(<xref target="HTTP" x:rel="#security.considerations"/>).
Note that the Set-Cookie response header field <xref target="COOKIE"/>
<xref target="HTTP" x:rel="#field.name.registration"/>.
<displayreference target="HTTP11" to="HTTP/1.1"/>

<reference anchor="HTTP11">
<reference anchor="HTTP">
<reference anchor="RFC5861">
<reference anchor="RFC5905">
<reference anchor="COOKIE">
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="HTTP" x:rel="#abnf.extension.sender"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-cache-latest.parsed-abnf">
<x:ref>HTTP-date</x:ref> = &lt;HTTP-date, see <xref target="HTTP" x:fmt="," x:sec="5.6.7"/>&gt;
<x:ref>OWS</x:ref> = &lt;OWS, see <xref target="HTTP" x:fmt="," x:sec="5.6.3"/>&gt;
<x:ref>field-name</x:ref> = &lt;field-name, see <xref target="HTTP" x:fmt="," x:sec="5.1"/>&gt;
<x:ref>quoted-string</x:ref> = &lt;quoted-string, see <xref target="HTTP" x:fmt="," x:sec="5.6.4"/>&gt;
<x:ref>token</x:ref> = &lt;token, see <xref target="HTTP" x:fmt="," x:sec="5.6.2"/>&gt;
```

### Removed changed-line excerpts

```text
<xref target="Semantics" x:rel="#conformance"/> defines conformance criteria and contains considerations regarding error handling.
<xref target="Semantics"/> defines the following rules:
cache. See <xref target="Semantics" x:fmt="of" x:rel="#terminology"/>
(<xref target="Messaging" x:rel="#security.considerations"/>)
(<xref target="Semantics" x:rel="#security.considerations"/>).
Note that the Set-Cookie response header field <xref target="RFC6265"/>
<xref target="Semantics" x:rel="#field.name.registration"/>.
<reference anchor="Messaging">
<reference anchor="Semantics">
<reference anchor='RFC5861'>
<reference anchor='RFC5905'>
<reference anchor="RFC6265">
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="Semantics" x:rel="#abnf.extension.sender"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-cache-latest.parsed-abnf">
<x:ref>HTTP-date</x:ref> = &lt;HTTP-date, see <xref target="Semantics" x:fmt="," x:sec="5.6.7"/>&gt;
<x:ref>OWS</x:ref> = &lt;OWS, see <xref target="Semantics" x:fmt="," x:sec="5.6.3"/>&gt;
<x:ref>field-name</x:ref> = &lt;field-name, see <xref target="Semantics" x:fmt="," x:sec="5.1"/>&gt;
<x:ref>quoted-string</x:ref> = &lt;quoted-string, see <xref target="Semantics" x:fmt="," x:sec="5.6.4"/>&gt;
<x:ref>token</x:ref> = &lt;token, see <xref target="Semantics" x:fmt="," x:sec="5.6.2"/>&gt;
See <xref target="Semantics" x:rel="#acks"/>.
<li>"HTTP Semantics" <xref target="Semantics"/></li>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR918-MERGE-1ee9681a — Pull request #918

- Date: 2021-08-02T09:41:28+10:00
- Merge subject: Merge pull request #918 from httpwg/reschke-914-weight
- PR: https://github.com/httpwg/http-core/pull/918
- Candidate issue reference(s), **unverified**: 914
- Commit: 1ee9681a3f18da11ba6b714c09ba9405e5e0f60d
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
The TE field value is a list of members, with each member (aside from
"trailers") consisting of a transfer coding name token with an optional
weight indicating the client's relative preference for that
transfer coding (<xref target="quality.values"/>) and
optional parameters for that transfer coding.
<li>In <xref target="field.te"/>, add a forward reference to "weight" (<eref target="https://github.com/httpwg/http-core/issues/914"/>)</li>
```

### Removed changed-line excerpts

```text
The TE field value consists of a list of tokens, each allowing for
optional parameters (except for the special case "trailers").
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR928-MERGE-9125c513 — Pull request #928

- Date: 2021-08-04T10:18:23-07:00
- Merge subject: Merge pull request #928 from httpwg/fielding-i915-9
- PR: https://github.com/httpwg/http-core/pull/928
- Candidate issue reference(s), **unverified**: 915
- Commit: 9125c513ad51079d6590797f864875098f7908a6
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
associate each received response message on that connection to the
first outstanding request that has not yet received a final
(non-<x:ref>1xx</x:ref>) response.
If a client receives data on a connection that doesn't have
outstanding requests, the client &MUST-NOT; consider that data to be a
valid response; the client &SHOULD; close the connection, since message
more CRLF (which can be discarded, as per
<xref target="message.parsing"/>).
```

### Removed changed-line excerpts

```text
associate each received response message on that connection to the highest
ordered request that has not yet received a final (non-<x:ref>1xx</x:ref>)
response.
If an HTTP/1.1 client receives data on a connection that doesn't have any
outstanding requests, it &MUST-NOT; consider them to be a response to a
not-yet-issued request; it &SHOULD; close the connection, since message
more CRLF (which can be discarded, as per <xref target="message.parsing"/>).
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR948-MERGE-590b54e9 — Pull request #948

- Date: 2021-08-12T06:02:06+02:00
- Merge subject: Merge pull request #948 from httpwg/reschke-947
- PR: https://github.com/httpwg/http-core/pull/948
- Candidate issue reference(s), **unverified**: 947
- Commit: 590b54e971489857bcee828fc2273ccf45306062
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<aside>
<t>
&Note; In HTTP/1.0, the status codes <x:ref>301 (Moved Permanently)</x:ref>
and <x:ref>302 (Found)</x:ref> were originally defined as method-preserving
(<xref target="HTTP10" x:fmt="," x:sec="9.3"/>) to match their implementation
at CERN; <x:ref>303 (See Other)</x:ref> was defined for a redirection that
changed its method to GET. However, early user agents split on whether to
redirect POST requests as POST (according to then-current specification)
or as GET (the safer alternative when redirected to a different site).
Prevailing practice eventually converged on changing the method to GET.
<x:ref>307 (Temporary Redirect)</x:ref> and
<x:ref>308 (Permanent Redirect)</x:ref> <xref target="RFC7538"/> were
later added to unambiguously indicate method-preserving redirects, and
<x:ref>301</x:ref>/<x:ref>302</x:ref> have been adjusted to allow a POST
request to be redirected as GET.
</t>
</aside>
<li>In <xref target="status.3xx"/>, slightly clarify history of redirect status codes (<eref target="https://github.com/httpwg/http-core/issues/947"/>)</li>
```

### Removed changed-line excerpts

```text
<aside>
<t>
&Note; In HTTP/1.0, the status codes <x:ref>301 (Moved Permanently)</x:ref>
and <x:ref>302 (Found)</x:ref> were defined for the first type of redirect
(<xref target="HTTP10" x:fmt="," x:sec="9.3"/>). Early user agents split
on whether the method applied to the redirect target would be the same as
the original request or would be rewritten as GET. Although HTTP
originally defined the former semantics for <x:ref>301</x:ref> and
<x:ref>302</x:ref> (to match its original implementation at CERN), and
defined <x:ref>303 (See Other)</x:ref> to match the latter semantics,
prevailing practice gradually converged on the latter semantics for
<x:ref>301</x:ref> and <x:ref>302</x:ref> as well. The first revision of
HTTP/1.1 added <x:ref>307 (Temporary Redirect)</x:ref> to indicate the
former semantics of <x:ref>302</x:ref> without being impacted by divergent practice.
For the same reason, <x:ref>308 (Permanent Redirect)</x:ref> was later on
added in <xref target="RFC7538"/> to match <x:ref>301</x:ref>.
Over 10 years later, most user agents still do method rewriting for
<x:ref>301</x:ref> and <x:ref>302</x:ref>; therefore, <xref target="RFC7231"/>
made that behavior conformant when the original request is POST.
</t>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR949-MERGE-3d26069c — Pull request #949

- Date: 2021-08-12T08:55:10-07:00
- Merge subject: Merge pull request #949 from httpwg/mnot-942
- PR: https://github.com/httpwg/http-core/pull/949
- Candidate issue reference(s), **unverified**: 942
- Commit: 3d26069cfa652d1f1d00898f25d2c4af84c81805
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<t>
A recipient &MUST; ignore the If-Modified-Since header field if the
resource does not have a modification date available.
</t>
<t>
A recipient &MUST; ignore the If-Unmodified-Since header field if the
resource does not have a modification date available.
</t>
<li>In <xref target="field.if-modified-since"/> and <xref target="field.if-unmodified-since"/>, restore text about missing modification date (<eref target="https://github.com/httpwg/http-core/issues/942"/>)</li>
```

### Removed changed-line excerpts

_No removed changed-line excerpt was supplied in the bounded evidence record._

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR955-MERGE-399ec0dc — Pull request #955

- Date: 2021-08-14T09:53:57+02:00
- Merge subject: Merge pull request #955 from httpwg/fielding-i953
- PR: https://github.com/httpwg/http-core/pull/955
- Candidate issue reference(s), **unverified**: none recorded
- Commit: 399ec0dc54a9ae1ca1e465e0874ddb83487cb305
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
A cache without a clock (<xref target="http.date"/>) &MUST; revalidate
stored responses upon every use.
The term "now" means the current value of this implementation's clock
(<xref target="http.date"/>).
The value of the clock at the time of the request that
resulted in the stored response.
The value of the clock at the time the response
<li>the "apparent_age": response_time minus date_value, if the
implementation's
An origin server without a clock (<xref target="http.date"/>)
&MUST-NOT; generate an Expires header field
or its value has been associated with the resource by a system with
a clock.
<li>Use term "clock" defined in <xref target="field.date"/> throughout (<eref target="https://github.com/httpwg/http-core/issues/953"/>)</li>
<x:anchor-alias value="clock"/>
<iref primary="true" item="clock"/>
An HTTP-date value represents time as an instance of Coordinated
Universal Time (UTC). The first two formats indicate UTC by the
three-letter abbreviation for Greenwich Mean Time, "GMT", a predecessor
of the UTC name; values in the asctime format are assumed to be in UTC.
```

### Removed changed-line excerpts

```text
A cache that does not have a clock available &MUST-NOT; use stored
responses without revalidating them upon every use.
The term "now" means "the current value of the clock at the host
performing the calculation". A host ought to use NTP (<xref
target="RFC5905"/>) or some similar protocol to synchronize its
clocks to Coordinated Universal Time.
The current value of the clock at the host at the time the request
resulting in the stored response was made.
The current value of the clock at the host at the time the response
<li>the "apparent_age": response_time minus date_value, if the local
An origin server without a clock &MUST-NOT; generate an Expires header field
or its value has been associated with the resource by a system or user
with a reliable clock.
<reference anchor="RFC5905">
<front>
<title>Network Time Protocol Version 4: Protocol and Algorithms Specification</title>
<author initials='D.' surname='Mills' fullname='David L. Mills'/>
<author initials='J.' surname='Martin' fullname='Jim Martin' role="editor"/>
<author initials='J.' surname='Burbank' fullname='Jack Burbank'/>
<author initials='W.' surname='Kasch' fullname='William Kasch'/>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR956-MERGE-46214351 — Pull request #956

- Date: 2021-08-17T09:51:54+02:00
- Merge subject: Merge pull request #956 from httpwg/fielding-i933
- PR: https://github.com/httpwg/http-core/pull/956
- Candidate issue reference(s), **unverified**: none recorded
- Commit: 46214351270a87deff66661a2bacf8aac4470968
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<t>
When generating a conditional request for validation, a cache:
</t>
<ul>
<li>&MUST; send the relevant entity-tags
(using <x:ref>If-Match</x:ref>, <x:ref>If-None-Match</x:ref>, or
<x:ref>If-Range</x:ref>) if the entity-tags were provided in the
stored response(s) being validated.</li>
<li>&SHOULD; send the <x:ref>Last-Modified</x:ref> value (using
<x:ref>If-Modified-Since</x:ref>) if the request is not for a subrange,
a single stored response is being validated, and that response
contains a Last-Modified value.</li>
<li>&MAY; send the <x:ref>Last-Modified</x:ref> value (using
<x:ref>If-Unmodified-Since</x:ref> or <x:ref>If-Range</x:ref>) if
the request is for a subrange, a single stored response is being
validated, and that response contains only a Last-Modified value
(not an entity-tag).</li>
</ul>
<t>
In most cases, both validators are generated in cache validation requests,
```

### Removed changed-line excerpts

```text
Validator fields convey metadata about the
<x:ref>selected representation</x:ref> (<xref target="representations"/>).
Note that, depending on the status code semantics, the
For example, an ETag field in a <x:ref>201 (Created)</x:ref> response communicates the
entity-tag of the newly created resource's representation, so that it can
be used in later conditional requests to prevent the "lost update"
problem (<xref target="preconditions"/>).
(<xref target="field.etag"/>).  Additional metadata that reflects resource state
Authoring and Versioning <xref target="WEBDAV"/>, that are beyond the scope of this specification.
A resource metadata value is referred to as a <x:dfn>validator</x:dfn>
when it is used within a precondition.

<section title="When to Use Entity-Tags and Last-Modified Dates" anchor="when.to.use.entity.tags.and.last-modified.dates">
<t>
In <x:ref>200 (OK)</x:ref> responses to GET or HEAD, an origin server:
</t>
<ul>
<li>&SHOULD; send an entity-tag validator unless it is not feasible to
generate one.</li>
<li>&MAY; send a weak entity-tag instead of a strong entity-tag, if
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR962-MERGE-094f104f — Pull request #962

- Date: 2021-08-17T12:57:41+02:00
- Merge subject: Merge pull request #962 from httpwg/fielding-i923
- PR: https://github.com/httpwg/http-core/pull/962
- Candidate issue reference(s), **unverified**: none recorded
- Commit: 094f104f9c5a2e4bdf0110db24e9099c59963fc4
- Changed specification files: draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
Historically, HTTP/1.x field values could be extended over multiple
"message" types regarding line length and encodings. Because of the line
length limitations, field values within message/http are allowed to use
line folding (<x:ref>obs-fold</x:ref>), as described in
<xref target="line.folding"/>, to convey the field value over multiple
lines. A recipient of message/http data &MUST; replace any obsolete line
folding with one or more SP characters when the message is consumed.
<li>In <xref target="line.folding"/>, include text about message/http that previously was in <xref target="HTTP"/> (<eref target="https://github.com/httpwg/http-core/issues/923"/>)</li>
A recipient &SHOULD; treat other allowed octets in field content
(i.e., <x:ref>obs-text</x:ref>) as opaque data.
Field values containing CR, LF, or NUL characters are invalid and dangerous,
those characters; a recipient of CR, LF, or NUL within a field value &MUST;
recipients &MAY; retain such characters for the sake of robustness when
they appear within a safe context (e.g., an application-specific quoted
string that will not be processed by any downstream HTTP parser).
<li>Move text about obs-fold in message/http to <xref target="HTTP11"/>; also note that LF is forbidden in field values just as CR and NUL (<eref target="https://github.com/httpwg/http-core/issues/923"/>)</li>
```

### Removed changed-line excerpts

```text
Historically, HTTP field line values could be extended over multiple
"message" types regarding line length and encodings.
A recipient &SHOULD; treat other octets in field content (obs-text) as
opaque data.
Field values containing CR or NUL characters are invalid and dangerous,
those characters; a recipient of CR or NUL within a field value &MUST;
recipients &MAY; retain such characters for the sake of robustness if they
only appear within safe field value contexts (e.g., opaque data).
<t>
Historically, HTTP field values could be extended over multiple lines by
preceding each extra line with at least one space or horizontal tab
(<x:ref>obs-fold</x:ref>). This document assumes that any such obsolete
line folding has been removed prior to interpreting the field value
(e.g., as described in <xref target="line.folding"/>).
</t>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR963-MERGE-25351834 — Pull request #963

- Date: 2021-08-17T21:00:30-07:00
- Merge subject: Merge pull request #963 from httpwg/mnot-958
- PR: https://github.com/httpwg/http-core/pull/963
- Candidate issue reference(s), **unverified**: 958
- Commit: 2535183485a6753da2d207aa6dee96233d449deb
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
The <x:dfn>cache key</x:dfn> is the information a cache uses to choose a response and
A cache might store multiple responses for a request target that is
subject to content negotiation. Caches differentiate these responses
by incorporating some of the original request's header fields
<li><t>request header fields nominated by the stored response (if any)
all the presented request header fields nominated by that Vary field value
match those fields in the original request (i.e., the
The header fields from two requests are defined to match if
If multiple stored responses match,
the cache will need to choose one to use.
When a nominated request header field has a known mechanism for ranking preference
(e.g., qvalues on <x:ref>Accept</x:ref> and similar request header
fields), that mechanism &MAY; be used to choose a preferred response.
If such a mechanism is not available, or leads to equally preferred
responses, the most recent
response (as determined by the <x:ref>Date</x:ref> header field) is
chosen, as
response (i.e., the one sent when the request does not express any preferences),
with the effect of choosing it for subsequent requests to that resource
even when more preferable responses are available. When a cache has
```

### Removed changed-line excerpts

```text
The <x:dfn>cache key</x:dfn> is the information a cache uses to select a response and
If a request target is subject to content negotiation, the cache might
store multiple responses for it. Caches differentiate these responses
by incorporating values of the original request's selecting header fields
<li><t>selecting header fields nominated by the stored response (if any)
all the selecting header fields (nominated by that Vary field value) in the
present request match those fields in the original request (i.e., the
The selecting header fields from two requests are defined to match if
<iref item="selected response" />
The stored response with matching selecting header fields is known as the
<x:dfn>selected response</x:dfn>.
</t>
<t>
If multiple selected responses are available (potentially including
responses without a Vary header field), the cache will need to choose one to use.
When a selecting header field has a known mechanism for doing so (e.g., qvalues on
<x:ref>Accept</x:ref> and similar request header fields), that mechanism &MAY; be
used to select a preferred response. If such a mechanism is not available, or leads to equally preferred responses, the most recent
response (as determined by the <x:ref>Date</x:ref> header field) is used, as
response (i.e., the one sent when no more preferable response is available),
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR967-MERGE-9c7e82f6 — Pull request #967

- Date: 2021-09-07T09:03:34-07:00
- Merge subject: Merge pull request #967 from httpwg/reschke-966
- PR: https://github.com/httpwg/http-core/pull/967
- Candidate issue reference(s), **unverified**: 966
- Commit: 9c7e82f6c3480bc4813ee9ec2531da4c9ef5b6d8
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="HTTP" x:rel="#abnf.extension"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-cache-latest.parsed-abnf">
<x:ref>absolute-path</x:ref> = &lt;absolute-path, see <xref target="uri.references"/>&gt;
as described in <xref target="HTTP" x:rel="#length.requirements"/>.
A client &MUST; send a <x:ref>Host</x:ref> header field (<xref target="field.host"/>)
in all HTTP/1.1 request messages.
<x:has anchor="uri.references"/>
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="HTTP" x:rel="#abnf.extension"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-messaging-latest.parsed-abnf">
<x:ref>absolute-path</x:ref> = &lt;absolute-path, see <xref target="HTTP" x:fmt="," x:sec="4.1"/>&gt;
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="abnf.extension"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-semantics-latest.parsed-abnf">
```

### Removed changed-line excerpts

```text
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="HTTP" x:rel="#abnf.extension.sender"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-cache-latest.parsed-abnf">
<x:ref>absolute-path</x:ref> = &lt;absolute-path, see <xref target="uri"/>&gt;
as described in <xref target="HTTP" x:rel="#conformance"/>.
A client &MUST; send a Host header field in all HTTP/1.1 request messages.
<x:has anchor="uri"/>
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="HTTP" x:rel="#abnf.extension.sender"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-messaging-latest.parsed-abnf">
<x:ref>absolute-path</x:ref> = &lt;absolute-path, see <xref target="HTTP" x:fmt="," x:sec="4"/>&gt;
<section xmlns:x="http://purl.org/net/xml2rfc/ext" title="Collected ABNF" anchor="collected.abnf"><t>In the collected ABNF below, list rules are expanded as per <xref target="abnf.extension.sender"/>.</t><sourcecode type="abnf" name="draft-ietf-httpbis-semantics-latest.parsed-abnf">
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR979-MERGE-30c44bbc — Pull request #979

- Date: 2021-09-21T05:15:32+02:00
- Merge subject: Merge pull request #979 from httpwg/reschke-978
- PR: https://github.com/httpwg/http-core/pull/979
- Candidate issue reference(s), **unverified**: 978
- Commit: 30c44bbc7735f3b2611dd5d3afcf998cce07b67e
- Changed specification files: draft-ietf-httpbis-cache-latest.xml, draft-ietf-httpbis-messaging-latest.xml, draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
<li>In <xref target="field.name.registration"/>, change status 'standard' to 'permanent' (<eref target="https://github.com/httpwg/http-core/issues/978"/>)</li>
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
<li>In <xref target="field.name.registration"/>, change status 'standard' to 'permanent' (<eref target="https://github.com/httpwg/http-core/issues/978"/>)</li>
"permanent", "provisional", "deprecated", or "obsoleted"
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
<td>permanent</td>
```

### Removed changed-line excerpts

```text
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
"permanent" or "provisional".
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
<td>standard</td>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR985-MERGE-02828f0d — Pull request #985

- Date: 2021-10-28T13:12:05+02:00
- Merge subject: Merge pull request #985 from httpwg/reschke-980
- PR: https://github.com/httpwg/http-core/pull/985
- Candidate issue reference(s), **unverified**: 980
- Commit: 02828f0dd4f33dddd184e2649157759f4a539399
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
If a non-empty Accept-Encoding header field is present in a request and none of the
without any content coding unless the identity coding is indicated as unacceptable.
<li>In <xref target="field.accept-encoding"/>, slightly relax requirements for handling Accept-Encoding field values (<eref target="https://github.com/httpwg/http-core/issues/980"/>)</li>
```

### Removed changed-line excerpts

```text
If an Accept-Encoding header field is present in a request and none of the
without any content coding.
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---

## PR1010-MERGE-02240750 — Pull request #1010

- Date: 2022-02-04T20:48:54-08:00
- Merge subject: Merge pull request #1010 from httpwg/fielding-1009
- PR: https://github.com/httpwg/http-core/pull/1010
- Candidate issue reference(s), **unverified**: none recorded
- Commit: 02240750ba9e5553b82dd4933bedbc392e076d33
- Changed specification files: draft-ietf-httpbis-semantics-latest.xml
- Diff evidence status: ok

### Added changed-line excerpts

```text
<sourcecode type="abnf7230"><iref primary="true" item="Grammar" subitem="Connection"/><iref primary="true" item="Grammar" subitem="connection-option"/>
<x:ref>Connection</x:ref>        = #<x:ref>connection-option</x:ref>
<x:ref>connection-option</x:ref> = <x:ref>token</x:ref>
</sourcecode>
<t>
Connection options are case-insensitive.
</t>
intermediary's own control options for the forwarded message).
Furthermore, intermediaries &SHOULD; remove or replace fields
that are known to require removal before forwarding, whether or not
they appear as a connection-option, after applying those fields'
semantics. This includes but is not limited to:
```

### Removed changed-line excerpts

```text
intermediary's own connection options for the forwarded message).
Furthermore, intermediaries &SHOULD; remove or replace field(s) whose
semantics are known to require removal before forwarding, whether or not they appear as a Connection
option, after applying those fields' semantics. This includes but is not limited to:
<t>
The Connection header field's value has the following grammar:
</t>
<sourcecode type="abnf7230"><iref primary="true" item="Grammar" subitem="Connection"/><iref primary="true" item="Grammar" subitem="connection-option"/>
<x:ref>Connection</x:ref>        = #<x:ref>connection-option</x:ref>
<x:ref>connection-option</x:ref> = <x:ref>token</x:ref>
</sourcecode>
<t>
Connection options are case-insensitive.
</t>
```

### Source-capture warning

Retrieval evidence only. Human inspection is required before deciding whether the change is normative or what its semantic effect is.

---
