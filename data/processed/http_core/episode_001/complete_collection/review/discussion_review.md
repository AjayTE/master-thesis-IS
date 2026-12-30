# HTTP-EPISODE-001 — Human review packet

This document is generated from the normalized public-source collection.
It is a reading aid, not an annotation or interpretation of the discussion.
Preserve the source links and quote exact wording when annotating.

Text-bearing source records: 56

## Discussion records

### D001 — issue — issue:202

- Date: 2019-03-19T17:10:56Z
- Author: evert
- Record ID: 422852549
- State: closed
- Source: https://github.com/httpwg/http-core/issues/202

**Title:** Tighten language around GET request bodies

I'm active on Stack Overflow a lot, and one thing that occasionally pops up is: Can a GET or DELETE request have a request body?

My answer to this currently stands at a score of -1: https://stackoverflow.com/questions/299628/is-an-entity-body-allowed-for-an-http-delete-request/54735278#54735278

But I think it's correct.

This is the wording for `DELETE`:

> A payload within a DELETE request message has no defined semantics;
> sending a payload body on a DELETE request might cause some existing
> implementations to reject the request.

Some people interpret 'no defined semantics' as, "I can define the semantics myself". That interpretation is somewhat similar to how someone might look at a `POST` request and argue: the HTTP standard doesn't really say what the effect of a `POST` request is.

So English and well, semantics aside... My understanding is that the intent for those paragraphs is so that generic parsers are possible, and a generic parsers don't need to know specifics about the methods to figure out whether to parse the body or not.

However, a real world effect is that:

1. People misinterpret the paragraph and assign a new meaning.
2. Others outright reject requests with a body.
3. Some of those in group #2 are intermediaries and cause problems for group #1.

I think the specification could benefit from stronger wording. I think even a sentence like this would help:

> Implementations SHOULD not add a payload to DELETE requests.

But I would argue that, given that this is creating some interop issues that this is even more preferable:

> Implementations SHOULD reject DELETE requests with a payload.

---

### D002 — issue_comment — issue:202

- Date: 2019-03-25T13:44:54Z
- Author: mnot
- Record ID: 476203178
- Source: https://github.com/httpwg/http-core/issues/202#issuecomment-476203178

Discussed amongst editors; 

- [ ] GET can be strengthened with "... sender SHOULD NOT generate..." language. We may want to reinforce that this is not coupled with parsing in semantics or messaging
- [ ] DELETE should have a conversation about what the use cases are and whether this is recommended and what current implementations do with it. If we decide to allow it, it'll probably look something like the language around OPTIONS.

---

### D003 — issue_comment — issue:202

- Date: 2019-03-25T15:33:36Z
- Author: mcmanus
- Record ID: 476250487
- Source: https://github.com/httpwg/http-core/issues/202#issuecomment-476250487

ietf104: general agreement on SHOULDing against GET bodies

e2e arguments cited wrt treating DELETE with the same level of guidance. Julian argues it is more like OPTIONS which could have a body depending on media type.

---

### D004 — issue_comment — issue:202

- Date: 2019-03-25T17:03:25Z
- Author: evert
- Record ID: 476290303
- Source: https://github.com/httpwg/http-core/issues/202#issuecomment-476290303

One big difference with OPTIONS is that it's a safe method, so even if a body is ignored it doesn't have side-effects, unless a request body with an `Expect` header is used.

---

### D005 — issue_comment — issue:202

- Date: 2019-06-13T11:39:45Z
- Author: yxhuvud
- Record ID: 501666759
- Source: https://github.com/httpwg/http-core/issues/202#issuecomment-501666759

Regarding DELETE, current use cases can be found in the json:api ( documentation.https://jsonapi.org/format/#crud-updating-to-many-relationships )

(see also https://github.com/OAI/OpenAPI-Specification/issues/1801 for more discussion)

---

### D006 — pull_request — pr:250

- Date: 2019-09-03T07:55:00Z
- Author: mnot
- Record ID: 313465735
- State: closed
- Source: https://github.com/httpwg/http-core/pull/250

**Title:** Tighten language around GET request bodies (Mnot 202)

Fixes #202.

---

### D007 — pr_review — pr:250

- Date: 2019-09-03T08:09:26Z
- Author: reschke
- Record ID: 282825640
- State: CHANGES_REQUESTED
- Source: https://github.com/httpwg/http-core/pull/250#pullrequestreview-282825640

Not sure about havign a new normative requirement for DELETE. Did we agree on this.

That said, we also need to mention the normative change for GET in "Changes from 7231".

---

### D008 — issue_comment — issue:202

- Date: 2019-09-03T11:55:17Z
- Author: reschke
- Record ID: 527426411
- Source: https://github.com/httpwg/http-core/issues/202#issuecomment-527426411

@yxhuvud - I believe the example use of DELETE with body in json:api is very misguided. It uses the payload to identify the actual resources to be deleted, while the resource identified by the request URI is not deleted.

---

### D009 — issue_comment — issue:202

- Date: 2019-09-03T12:06:08Z
- Author: reschke
- Record ID: 527429510
- Source: https://github.com/httpwg/http-core/issues/202#issuecomment-527429510

Given the example from json:api, maybe we need to explain that sendig a payload body can not modify the base semantics of the request: deleting the resource identified by the request URI. Or is this a separate issue?

---

### D010 — pr_review — pr:250

- Date: 2019-09-03T23:02:26Z
- Author: royfielding
- Record ID: 283304321
- State: CHANGES_REQUESTED
- Source: https://github.com/httpwg/http-core/pull/250#pullrequestreview-283304321

For editorial consistency, I have been removing cases where requirements are applied to plurals or to larger-than-necessary scope.  In this case, I think it should be

```
   A payload within a GET request message has no defined semantics.
   A client SHOULD NOT generate a payload body in a GET request.
   Sending a payload body on a GET request might cause some existing
   implementations to reject the request.
```

---

### D011 — issue_comment — issue:202

- Date: 2019-09-03T23:08:11Z
- Author: royfielding
- Record ID: 527674389
- Source: https://github.com/httpwg/http-core/issues/202#issuecomment-527674389

If you mean like
`A payload within a GET request message has no defined semantics and cannot be used to alter those semantics.`

+1 to that.

I also see no reason to change specification of DELETE, other than to be consistent with GET.

---

### D012 — pr_comment — pr:250

- Date: 2019-09-04T04:23:43Z
- Author: mnot
- Record ID: 527733716
- Source: https://github.com/httpwg/http-core/pull/250#issuecomment-527733716

I'm fine with that; it was borderline.

---

### D013 — pr_review — pr:250

- Date: 2019-09-04T06:54:10Z
- Author: reschke
- Record ID: 283408705
- State: CHANGES_REQUESTED
- Source: https://github.com/httpwg/http-core/pull/250#pullrequestreview-283408705

1) This is a new normative requirement on GET;  good, but needs to be mentioned as a change.

2) The change on DELETE is not what we discussed in the WG. I propose to take this out here and move it into a separate issue.

---

### D014 — issue_comment — issue:202

- Date: 2019-09-05T13:13:49Z
- Author: reschke
- Record ID: 528357083
- Source: https://github.com/httpwg/http-core/issues/202#issuecomment-528357083

@royfielding: consistency is good, but DELETE is very different from GET. If we change something here, it should lead to consistency with OPTIONS. My proposal is to restrict this change to GET, and consider DELETE separately.

---

### D015 — pr_comment — pr:250

- Date: 2019-09-30T06:06:42Z
- Author: mnot
- Record ID: 536415222
- Source: https://github.com/httpwg/http-core/pull/250#issuecomment-536415222

Change note added.

Creating a new issue doesn't make any difference; they're just how we track what we need to do. 

IIRC there was one person who mentioned an existence proof of a DELETE body -- which is very analogous to the situation with GET. We know that some people do them, but we also know that they're not interoperable, and this is not an intended extension of the protocol.

---

### D016 — pr_comment — pr:250

- Date: 2019-09-30T06:10:28Z
- Author: reschke
- Record ID: 536416125
- Source: https://github.com/httpwg/http-core/pull/250#issuecomment-536416125

I strongly believe that the issues for GET and DELETE are *very* different, and that handling them in a single ticket is harmful.

Can we please focus on GET first?

---

### D017 — pr_comment — pr:250

- Date: 2019-09-30T06:18:53Z
- Author: mnot
- Record ID: 536418324
- Source: https://github.com/httpwg/http-core/pull/250#issuecomment-536418324

Please update the PR and create the issue, then.

---

### D018 — pr_comment — pr:250

- Date: 2019-09-30T06:33:54Z
- Author: reschke
- Record ID: 536422255
- Source: https://github.com/httpwg/http-core/pull/250#issuecomment-536422255

will do.

---

### D019 — pr_comment — pr:250

- Date: 2019-09-30T09:29:48Z
- Author: asbjornu
- Record ID: 536481823
- Source: https://github.com/httpwg/http-core/pull/250#issuecomment-536481823

Would it be possible to mention the problems around caching with a body on `GET` requests? As `GET` with a body is in use by large vendors such as Elasticsearch (see elastic/elasticsearch#16024) and their interpretation of the spec being that this is "just fine" (see https://github.com/elastic/elasticsearch-php/issues/737#issuecomment-378590773), I think a stronger language should be used to discourage implementations from using a body with `GET` requests.

This also brings up what we discussed at the HTTP Workshop in May around creating a header to declare that the request body should also be considered a part of the cache key, as well as the possibility of creating a new `SEARCH` method ([currently drafted](https://tools.ietf.org/html/draft-snell-search-method-01) by @jasnell).

---

### D020 — issue — issue:258

- Date: 2019-09-30T11:17:29Z
- Author: reschke
- Record ID: 500211047
- State: closed
- Source: https://github.com/httpwg/http-core/issues/258

**Title:** Tighten language around DELETE request bodies

(split from https://github.com/httpwg/http-core/issues/202)

---

### D021 — issue_comment — issue:202

- Date: 2019-09-30T11:18:13Z
- Author: reschke
- Record ID: 536517225
- Source: https://github.com/httpwg/http-core/issues/202#issuecomment-536517225

I have opened a separate ticket for DELETE (https://github.com/httpwg/http-core/issues/258). Let's just discuss GET over here.

---

### D022 — pr_review — pr:250

- Date: 2019-09-30T11:23:44Z
- Author: reschke
- Record ID: 294906831
- State: APPROVED
- Source: https://github.com/httpwg/http-core/pull/250#pullrequestreview-294906831

[No text body in source record.]

---

### D023 — issue_comment — issue:258

- Date: 2019-09-30T11:41:09Z
- Author: reschke
- Record ID: 536524043
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-536524043

So the main question seems to be: is the situation for DELETE the same as for GET, or maybe more similar to OPTIONS.

As far as I remember, the latter is what we discussed in Prague 2019 (https://github.com/httpwg/http-core/issues/202#issuecomment-476203178)

---

### D024 — pr_comment — pr:250

- Date: 2019-10-01T08:25:45Z
- Author: reschke
- Record ID: 536927257
- Source: https://github.com/httpwg/http-core/pull/250#issuecomment-536927257

@asbjornu - the pull request has this:

>  A payload within a GET request message has no defined semantics. A client SHOULD NOT generate a body in a GET request. Sending a payload body on a  GET request might cause some existing implementations to reject the request.

IIUC, you'd like this also to mention other failure modes such as GET request suceeding, but result might be inproperly cached?

(the other points IMHO are out of scope for the HTTP core revision; maybe they should be tracked in the http-extensions repo instead).

---

### D025 — pr_comment — pr:250

- Date: 2019-10-01T09:41:46Z
- Author: asbjornu
- Record ID: 536957136
- Source: https://github.com/httpwg/http-core/pull/250#issuecomment-536957136

@reschke:

> IIUC, you'd like this also to mention other failure modes such as GET request suceeding, but result might be inproperly cached?

Yes, exactly. Just as an informational warning so implementers understand the dangers they are putting themselves into by ignoring "SHOULD NOT".

> (the other points IMHO are out of scope for the HTTP core revision; maybe they should be tracked in the http-extensions repo instead).

Should I create an issue for `SEARCH` and one for a cache header in the [`httpwg/http-extensions` repository](https://github.com/httpwg/http-extensions)?

---

### D026 — pr_comment — pr:250

- Date: 2019-10-01T09:48:37Z
- Author: reschke
- Record ID: 536959668
- Source: https://github.com/httpwg/http-core/pull/250#issuecomment-536959668

1) Ack. @mnot ?

2) Yes.

---

### D027 — issue_comment — issue:258

- Date: 2019-10-02T04:15:04Z
- Author: evert
- Record ID: 537327274
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-537327274

I might be wrong, but I believe the intent of the DELETE method is to just delete the target resource.

Most of the cases out there that use a request body in the DELETE method, is to use 'delete' as a sort of rpc call to delete other, unrelated resources.

While I think that this use-case is valid, I think that it would be better solved with:

1.  A PATCH request on a resource that represents multiple underlying entities, some of which ought to be removed.
2. A DELETE request (without a body) on a resource that exactly represents the full collection of resources that should be deleted.
3. A POST request with some custom media-type with delete instructions.

Given that DELETE (unlike OPTIONS) is a non-safe method, and conforming services are likely to ignore request bodies and simply delete the context resource, I believe that DELETE should get the same treatment as GET:

* Emphasize that the request body has no semantic meaning.
* Improve the prose so there's less chance of misinterpretation (like GET)

---

### D028 — issue_comment — issue:258

- Date: 2019-10-02T04:22:36Z
- Author: reschke
- Record ID: 537328666
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-537328666

I agree that using the payload to instruct the server to delete something other than the identified resource is incorrect, and we could mention that.

There are uses cases though where the payload would add additional information about the deletion (keep version history? move to waste basket? archive?). In all these cases, this would be consistent with the overall semantics.

---

### D029 — pr_comment — pr:250

- Date: 2019-10-02T07:44:56Z
- Author: asbjornu
- Record ID: 537377245
- Source: https://github.com/httpwg/http-core/pull/250#issuecomment-537377245

@reschke: Ok, httpwg/http-extensions#942 and httpwg/http-extensions#943 created.

---

### D030 — issue_comment — issue:258

- Date: 2019-10-03T01:40:18Z
- Author: mnot
- Record ID: 537750233
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-537750233

That's very theoretical. I suspect DELETE is very much in the same bucket as GET -- i.e., many intermediaries, servers, etc. will block a DELETE request with a body.

---

### D031 — issue_comment — issue:258

- Date: 2019-10-03T16:47:47Z
- Author: reschke
- Record ID: 538028540
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-538028540

I disagree that it's theoretical.

This would be a normative change from RFC 723x, so if you think that handling of DELETE is more like GET (than for instance OPTIONS), please prove it.

---

### D032 — issue_comment — issue:258

- Date: 2019-10-04T00:29:32Z
- Author: mnot
- Record ID: 538180246
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-538180246

The onus isn't on me to prove that we can use DELETE in a way that isn't currently countenanced by the specs; if you want to open it up, do the work.

---

### D033 — issue_comment — issue:258

- Date: 2019-10-04T04:36:47Z
- Author: reschke
- Record ID: 538228904
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-538228904

Now I'm confused.

Currently we say:

> A payload within a DELETE request message has no defined semantics; sending a payload body on a DELETE request might cause some existing implementations to reject the request.

That doesn't imply that you can't define semantics for it though.

---

### D034 — pr_review_comment — pr:250

- Date: 2019-10-29T13:49:20Z
- Author: reschke
- Record ID: 340084399
- Review-comment file: `draft-ietf-httpbis-semantics-latest.xml`
- Source: https://github.com/httpwg/http-core/pull/250#discussion_r340084399

"... or might cause surprising effects in HTTP caches which ignore the payload."

---

### D035 — pr_review — pr:250

- Date: 2019-10-29T13:49:21Z
- Author: reschke
- Record ID: 308522040
- State: COMMENTED
- Source: https://github.com/httpwg/http-core/pull/250#pullrequestreview-308522040

[No text body in source record.]

---

### D036 — pr_review_comment — pr:250

- Date: 2019-10-29T17:33:10Z
- Author: royfielding
- Record ID: 340224151
- Review-comment file: `draft-ietf-httpbis-semantics-latest.xml`
- Source: https://github.com/httpwg/http-core/pull/250#discussion_r340224151

caches that ignore the request payload? I'm not sure what you mean here.

---

### D037 — pr_review — pr:250

- Date: 2019-10-29T17:33:11Z
- Author: royfielding
- Record ID: 308703722
- State: COMMENTED
- Source: https://github.com/httpwg/http-core/pull/250#pullrequestreview-308703722

[No text body in source record.]

---

### D038 — pr_review — pr:250

- Date: 2019-10-29T17:36:04Z
- Author: royfielding
- Record ID: 308705709
- State: APPROVED
- Source: https://github.com/httpwg/http-core/pull/250#pullrequestreview-308705709

[No text body in source record.]

---

### D039 — pr_review — pr:250

- Date: 2019-10-29T17:53:46Z
- Author: reschke
- Record ID: 308718000
- State: COMMENTED
- Source: https://github.com/httpwg/http-core/pull/250#pullrequestreview-308718000

[No text body in source record.]

---

### D040 — pr_review_comment — pr:250

- Date: 2019-10-29T17:53:46Z
- Author: reschke
- Record ID: 340235289
- Review-comment file: `draft-ietf-httpbis-semantics-latest.xml`
- Source: https://github.com/httpwg/http-core/pull/250#discussion_r340235289

A cache might just pass the request payload to the server, but then cache the result despite the fact it might vary on the request body. So that kind of failure would only be indirectly observable.

I think it's worth pointing this out...

---

### D041 — pr_review — pr:250

- Date: 2019-10-30T01:10:35Z
- Author: mnot
- Record ID: 308918315
- State: COMMENTED
- Source: https://github.com/httpwg/http-core/pull/250#pullrequestreview-308918315

[No text body in source record.]

---

### D042 — pr_review_comment — pr:250

- Date: 2019-10-30T01:10:35Z
- Author: mnot
- Record ID: 340393763
- Review-comment file: `draft-ietf-httpbis-semantics-latest.xml`
- Source: https://github.com/httpwg/http-core/pull/250#discussion_r340393763

perhaps "... or might cache caches to reuse the response erroneously."

---

### D043 — pr_review — pr:250

- Date: 2019-11-02T23:55:42Z
- Author: royfielding
- Record ID: 310793789
- State: APPROVED
- Source: https://github.com/httpwg/http-core/pull/250#pullrequestreview-310793789

[No text body in source record.]

---

### D044 — issue_comment — issue:258

- Date: 2019-11-17T16:55:52Z
- Author: reschke
- Record ID: 554764905
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-554764905

Example: https://access.redhat.com/documentation/en-us/red_hat_virtualization/4.0/html/version_3_rest_api_guide/sect-examples#DELETE_Request_Including_Body_with_cURL

---

### D045 — issue_comment — issue:258

- Date: 2019-11-18T01:44:48Z
- Author: royfielding
- Record ID: 554816345
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-554816345

We can sit here forever and point out individual examples where developers are trying to use a body with DELETE. That's hopeless, particularly for examples like that redhat one where they are providing control data that needs to be in the header fields. In any case, sending a body with DELETE is not interoperable. Compliant servers will read and ignore them. Non-compliant servers will treat the body as the next request, resulting in request smuggling.

https://stackoverflow.com/questions/299628/is-an-entity-body-allowed-for-an-http-delete-request

---

### D046 — issue_comment — issue:258

- Date: 2019-11-18T01:47:16Z
- Author: royfielding
- Record ID: 554816766
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-554816766

> Now I'm confused.
> 
> Currently we say:
> 
> > A payload within a DELETE request message has no defined semantics; sending a payload body on a DELETE request might cause some existing implementations to reject the request.
> 
> That doesn't imply that you can't define semantics for it though.

Yes, that is exactly what it implies.  If you send a body, the recipient cannot use that body to have any meaningful impact on the request semantics.

---

### D047 — issue_comment — issue:258

- Date: 2019-11-18T05:18:14Z
- Author: reschke
- Record ID: 554855593
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-554855593

Doesn't compute for me.

An intermediary that discards a DELETE body clearly is broken, right?

For an origin server to support certain payloads in DELETE requests has always been ok. If the user agents knows who he's talking to, why not allow him to send the payload?

Where is the harm?

All I would add would be a warning that even if you provide additional information to the DELETE request, it still needs to be aligned with the base semantics.

---

### D048 — issue_comment — issue:258

- Date: 2019-11-18T06:28:40Z
- Author: royfielding
- Record ID: 554872021
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-554872021

> An intermediary that discards a DELETE body clearly is broken, right?

Nope. It's only required to read and discard the body.

---

### D049 — issue_comment — issue:258

- Date: 2019-11-18T06:34:41Z
- Author: reschke
- Record ID: 554873353
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-554873353

Says who?

---

### D050 — issue_comment — issue:258

- Date: 2019-11-18T06:34:47Z
- Author: royfielding
- Record ID: 554873375
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-554873375

For example,

  https://www.ibm.com/support/pages/isam-webseal-responds-400-bad-request-http-delete-body-content

---

### D051 — issue_comment — issue:258

- Date: 2019-11-18T06:44:43Z
- Author: royfielding
- Record ID: 554875742
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-554875742

I know we get a lot of grief from those sentences about "has no defined semantics", but I am quite certain that they are trying to forbid using a body while at the same time avoiding message parsers that are dependent on the request semantics. HEAD was a disaster and I was trying to prevent any further damage.

---

### D052 — issue_comment — issue:258

- Date: 2019-11-18T06:59:12Z
- Author: reschke
- Record ID: 554879367
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-554879367

IMHO: at the end of the day, this ticket is about making a normative change that *will* break some existing use cases, so it would need a better reason than "it might not work".

But let's do a proper analysis first. You said that an intermediate MUST read the payload, but MAY drop it (right?). What part of the spec supports this? And is this specific to DELETE, or does it also apply to "PATCH" or "FOO"?

---

### D053 — issue_comment — issue:258

- Date: 2019-11-18T09:03:09Z
- Author: mnot
- Record ID: 554920001
- Source: https://github.com/httpwg/http-core/issues/258#issuecomment-554920001

Discussed in Singapore; room sense was to behave like GET (body not allowed).

---

### D054 — pull_request — pr:300

- Date: 2020-02-03T16:22:33Z
- Author: mnot
- Record ID: 370404640
- State: closed
- Source: https://github.com/httpwg/http-core/pull/300

**Title:** Clarify that request bodies on DELETE are not interoperable

Fixes #258

---

### D055 — pr_review — pr:300

- Date: 2020-02-04T10:04:30Z
- Author: royfielding
- Record ID: 352852815
- State: APPROVED
- Source: https://github.com/httpwg/http-core/pull/300#pullrequestreview-352852815

[No text body in source record.]

---

### D056 — pr_comment — pr:300

- Date: 2020-02-04T10:14:41Z
- Author: reschke
- Record ID: 581836867
- Source: https://github.com/httpwg/http-core/pull/300#issuecomment-581836867

:-(

---
