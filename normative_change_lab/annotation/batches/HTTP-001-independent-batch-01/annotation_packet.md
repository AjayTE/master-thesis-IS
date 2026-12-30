# HTTP-001 independent annotation batch 01

**Codebook:** v2.2. **Records:** 44 previously unannotated discussion records.

This dossier is a reading aid. The CSV is the annotation instrument. The source text below is copied from the frozen v2.2 template; line endings are normalized to LF. Preserve exact wording when selecting spans.

**Important:** this is an independent human annotation round. Do not consult the other annotator's labels, previous model-generated labels, or the pilot's record-level annotations while completing your own file.

## Annotation records

## D004 — issue_comment — issue:202

**Date:** 2019-03-25T17:03:25Z
**Author:** evert
**GitHub record ID:** 476290303
**Source:** https://github.com/httpwg/http-core/issues/202#issuecomment-476290303

text
One big difference with OPTIONS is that it's a safe method, so even if a body is ignored it doesn't have side-effects, unless a request body with an `Expect` header is used.


---

## D005 — issue_comment — issue:202

**Date:** 2019-06-13T11:39:45Z
**Author:** yxhuvud
**GitHub record ID:** 501666759
**Source:** https://github.com/httpwg/http-core/issues/202#issuecomment-501666759

text
Regarding DELETE, current use cases can be found in the json:api ( documentation.https://jsonapi.org/format/#crud-updating-to-many-relationships )

(see also https://github.com/OAI/OpenAPI-Specification/issues/1801 for more discussion)


---

## D006 — pull_request — pr:250

**Title:** Tighten language around GET request bodies (Mnot 202)
**Date:** 2019-09-03T07:55:00Z
**Author:** mnot
**GitHub record ID:** 313465735
**Source:** https://github.com/httpwg/http-core/pull/250

text
Fixes #202.


---

## D008 — issue_comment — issue:202

**Date:** 2019-09-03T11:55:17Z
**Author:** reschke
**GitHub record ID:** 527426411
**Source:** https://github.com/httpwg/http-core/issues/202#issuecomment-527426411

text
@yxhuvud - I believe the example use of DELETE with body in json:api is very misguided. It uses the payload to identify the actual resources to be deleted, while the resource identified by the request URI is not deleted.


---

## D009 — issue_comment — issue:202

**Date:** 2019-09-03T12:06:08Z
**Author:** reschke
**GitHub record ID:** 527429510
**Source:** https://github.com/httpwg/http-core/issues/202#issuecomment-527429510

text
Given the example from json:api, maybe we need to explain that sendig a payload body can not modify the base semantics of the request: deleting the resource identified by the request URI. Or is this a separate issue?


---

## D011 — issue_comment — issue:202

**Date:** 2019-09-03T23:08:11Z
**Author:** royfielding
**GitHub record ID:** 527674389
**Source:** https://github.com/httpwg/http-core/issues/202#issuecomment-527674389

text
If you mean like
`A payload within a GET request message has no defined semantics and cannot be used to alter those semantics.`

+1 to that.

I also see no reason to change specification of DELETE, other than to be consistent with GET.


---

## D012 — pr_comment — pr:250

**Date:** 2019-09-04T04:23:43Z
**Author:** mnot
**GitHub record ID:** 527733716
**Source:** https://github.com/httpwg/http-core/pull/250#issuecomment-527733716

text
I'm fine with that; it was borderline.


---

## D014 — issue_comment — issue:202

**Date:** 2019-09-05T13:13:49Z
**Author:** reschke
**GitHub record ID:** 528357083
**Source:** https://github.com/httpwg/http-core/issues/202#issuecomment-528357083

text
@royfielding: consistency is good, but DELETE is very different from GET. If we change something here, it should lead to consistency with OPTIONS. My proposal is to restrict this change to GET, and consider DELETE separately.


---

## D015 — pr_comment — pr:250

**Date:** 2019-09-30T06:06:42Z
**Author:** mnot
**GitHub record ID:** 536415222
**Source:** https://github.com/httpwg/http-core/pull/250#issuecomment-536415222

text
Change note added.

Creating a new issue doesn't make any difference; they're just how we track what we need to do. 

IIRC there was one person who mentioned an existence proof of a DELETE body -- which is very analogous to the situation with GET. We know that some people do them, but we also know that they're not interoperable, and this is not an intended extension of the protocol.


---

## D016 — pr_comment — pr:250

**Date:** 2019-09-30T06:10:28Z
**Author:** reschke
**GitHub record ID:** 536416125
**Source:** https://github.com/httpwg/http-core/pull/250#issuecomment-536416125

text
I strongly believe that the issues for GET and DELETE are *very* different, and that handling them in a single ticket is harmful.

Can we please focus on GET first?


---

## D017 — pr_comment — pr:250

**Date:** 2019-09-30T06:18:53Z
**Author:** mnot
**GitHub record ID:** 536418324
**Source:** https://github.com/httpwg/http-core/pull/250#issuecomment-536418324

text
Please update the PR and create the issue, then.


---

## D018 — pr_comment — pr:250

**Date:** 2019-09-30T06:33:54Z
**Author:** reschke
**GitHub record ID:** 536422255
**Source:** https://github.com/httpwg/http-core/pull/250#issuecomment-536422255

text
will do.


---

## D019 — pr_comment — pr:250

**Date:** 2019-09-30T09:29:48Z
**Author:** asbjornu
**GitHub record ID:** 536481823
**Source:** https://github.com/httpwg/http-core/pull/250#issuecomment-536481823

text
Would it be possible to mention the problems around caching with a body on `GET` requests? As `GET` with a body is in use by large vendors such as Elasticsearch (see elastic/elasticsearch#16024) and their interpretation of the spec being that this is "just fine" (see https://github.com/elastic/elasticsearch-php/issues/737#issuecomment-378590773), I think a stronger language should be used to discourage implementations from using a body with `GET` requests.

This also brings up what we discussed at the HTTP Workshop in May around creating a header to declare that the request body should also be considered a part of the cache key, as well as the possibility of creating a new `SEARCH` method ([currently drafted](https://tools.ietf.org/html/draft-snell-search-method-01) by @jasnell).


---

## D020 — issue — issue:258

**Title:** Tighten language around DELETE request bodies
**Date:** 2019-09-30T11:17:29Z
**Author:** reschke
**GitHub record ID:** 500211047
**Source:** https://github.com/httpwg/http-core/issues/258

text
(split from https://github.com/httpwg/http-core/issues/202)


---

## D021 — issue_comment — issue:202

**Date:** 2019-09-30T11:18:13Z
**Author:** reschke
**GitHub record ID:** 536517225
**Source:** https://github.com/httpwg/http-core/issues/202#issuecomment-536517225

text
I have opened a separate ticket for DELETE (https://github.com/httpwg/http-core/issues/258). Let's just discuss GET over here.


---

## D022 — pr_review — pr:250

**Date:** 2019-09-30T11:23:44Z
**Author:** reschke
**GitHub record ID:** 294906831
**Source:** https://github.com/httpwg/http-core/pull/250#pullrequestreview-294906831

text



---

## D023 — issue_comment — issue:258

**Date:** 2019-09-30T11:41:09Z
**Author:** reschke
**GitHub record ID:** 536524043
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-536524043

text
So the main question seems to be: is the situation for DELETE the same as for GET, or maybe more similar to OPTIONS.

As far as I remember, the latter is what we discussed in Prague 2019 (https://github.com/httpwg/http-core/issues/202#issuecomment-476203178)


---

## D024 — pr_comment — pr:250

**Date:** 2019-10-01T08:25:45Z
**Author:** reschke
**GitHub record ID:** 536927257
**Source:** https://github.com/httpwg/http-core/pull/250#issuecomment-536927257

text
@asbjornu - the pull request has this:

>  A payload within a GET request message has no defined semantics. A client SHOULD NOT generate a body in a GET request. Sending a payload body on a  GET request might cause some existing implementations to reject the request.

IIUC, you'd like this also to mention other failure modes such as GET request suceeding, but result might be inproperly cached?

(the other points IMHO are out of scope for the HTTP core revision; maybe they should be tracked in the http-extensions repo instead).


---

## D025 — pr_comment — pr:250

**Date:** 2019-10-01T09:41:46Z
**Author:** asbjornu
**GitHub record ID:** 536957136
**Source:** https://github.com/httpwg/http-core/pull/250#issuecomment-536957136

text
@reschke:

> IIUC, you'd like this also to mention other failure modes such as GET request suceeding, but result might be inproperly cached?

Yes, exactly. Just as an informational warning so implementers understand the dangers they are putting themselves into by ignoring "SHOULD NOT".

> (the other points IMHO are out of scope for the HTTP core revision; maybe they should be tracked in the http-extensions repo instead).

Should I create an issue for `SEARCH` and one for a cache header in the [`httpwg/http-extensions` repository](https://github.com/httpwg/http-extensions)?


---

## D026 — pr_comment — pr:250

**Date:** 2019-10-01T09:48:37Z
**Author:** reschke
**GitHub record ID:** 536959668
**Source:** https://github.com/httpwg/http-core/pull/250#issuecomment-536959668

text
1) Ack. @mnot ?

2) Yes.


---

## D029 — pr_comment — pr:250

**Date:** 2019-10-02T07:44:56Z
**Author:** asbjornu
**GitHub record ID:** 537377245
**Source:** https://github.com/httpwg/http-core/pull/250#issuecomment-537377245

text
@reschke: Ok, httpwg/http-extensions#942 and httpwg/http-extensions#943 created.


---

## D031 — issue_comment — issue:258

**Date:** 2019-10-03T16:47:47Z
**Author:** reschke
**GitHub record ID:** 538028540
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-538028540

text
I disagree that it's theoretical.

This would be a normative change from RFC 723x, so if you think that handling of DELETE is more like GET (than for instance OPTIONS), please prove it.


---

## D032 — issue_comment — issue:258

**Date:** 2019-10-04T00:29:32Z
**Author:** mnot
**GitHub record ID:** 538180246
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-538180246

text
The onus isn't on me to prove that we can use DELETE in a way that isn't currently countenanced by the specs; if you want to open it up, do the work.


---

## D033 — issue_comment — issue:258

**Date:** 2019-10-04T04:36:47Z
**Author:** reschke
**GitHub record ID:** 538228904
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-538228904

text
Now I'm confused.

Currently we say:

> A payload within a DELETE request message has no defined semantics; sending a payload body on a DELETE request might cause some existing implementations to reject the request.

That doesn't imply that you can't define semantics for it though.


---

## D034 — pr_review_comment — pr:250

**Date:** 2019-10-29T13:49:20Z
**Author:** reschke
**GitHub record ID:** 340084399
**Source:** https://github.com/httpwg/http-core/pull/250#discussion_r340084399

text
"... or might cause surprising effects in HTTP caches which ignore the payload."


---

## D035 — pr_review — pr:250

**Date:** 2019-10-29T13:49:21Z
**Author:** reschke
**GitHub record ID:** 308522040
**Source:** https://github.com/httpwg/http-core/pull/250#pullrequestreview-308522040

text



---

## D036 — pr_review_comment — pr:250

**Date:** 2019-10-29T17:33:10Z
**Author:** royfielding
**GitHub record ID:** 340224151
**Source:** https://github.com/httpwg/http-core/pull/250#discussion_r340224151

text
caches that ignore the request payload? I'm not sure what you mean here.


---

## D037 — pr_review — pr:250

**Date:** 2019-10-29T17:33:11Z
**Author:** royfielding
**GitHub record ID:** 308703722
**Source:** https://github.com/httpwg/http-core/pull/250#pullrequestreview-308703722

text



---

## D038 — pr_review — pr:250

**Date:** 2019-10-29T17:36:04Z
**Author:** royfielding
**GitHub record ID:** 308705709
**Source:** https://github.com/httpwg/http-core/pull/250#pullrequestreview-308705709

text



---

## D039 — pr_review — pr:250

**Date:** 2019-10-29T17:53:46Z
**Author:** reschke
**GitHub record ID:** 308718000
**Source:** https://github.com/httpwg/http-core/pull/250#pullrequestreview-308718000

text



---

## D040 — pr_review_comment — pr:250

**Date:** 2019-10-29T17:53:46Z
**Author:** reschke
**GitHub record ID:** 340235289
**Source:** https://github.com/httpwg/http-core/pull/250#discussion_r340235289

text
A cache might just pass the request payload to the server, but then cache the result despite the fact it might vary on the request body. So that kind of failure would only be indirectly observable.

I think it's worth pointing this out...


---

## D041 — pr_review — pr:250

**Date:** 2019-10-30T01:10:35Z
**Author:** mnot
**GitHub record ID:** 308918315
**Source:** https://github.com/httpwg/http-core/pull/250#pullrequestreview-308918315

text



---

## D042 — pr_review_comment — pr:250

**Date:** 2019-10-30T01:10:35Z
**Author:** mnot
**GitHub record ID:** 340393763
**Source:** https://github.com/httpwg/http-core/pull/250#discussion_r340393763

text
perhaps "... or might cache caches to reuse the response erroneously."


---

## D043 — pr_review — pr:250

**Date:** 2019-11-02T23:55:42Z
**Author:** royfielding
**GitHub record ID:** 310793789
**Source:** https://github.com/httpwg/http-core/pull/250#pullrequestreview-310793789

text



---

## D044 — issue_comment — issue:258

**Date:** 2019-11-17T16:55:52Z
**Author:** reschke
**GitHub record ID:** 554764905
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-554764905

text
Example: https://access.redhat.com/documentation/en-us/red_hat_virtualization/4.0/html/version_3_rest_api_guide/sect-examples#DELETE_Request_Including_Body_with_cURL


---

## D046 — issue_comment — issue:258

**Date:** 2019-11-18T01:47:16Z
**Author:** royfielding
**GitHub record ID:** 554816766
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-554816766

text
> Now I'm confused.
> 
> Currently we say:
> 
> > A payload within a DELETE request message has no defined semantics; sending a payload body on a DELETE request might cause some existing implementations to reject the request.
> 
> That doesn't imply that you can't define semantics for it though.

Yes, that is exactly what it implies.  If you send a body, the recipient cannot use that body to have any meaningful impact on the request semantics.


---

## D048 — issue_comment — issue:258

**Date:** 2019-11-18T06:28:40Z
**Author:** royfielding
**GitHub record ID:** 554872021
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-554872021

text
> An intermediary that discards a DELETE body clearly is broken, right?

Nope. It's only required to read and discard the body.


---

## D049 — issue_comment — issue:258

**Date:** 2019-11-18T06:34:41Z
**Author:** reschke
**GitHub record ID:** 554873353
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-554873353

text
Says who?


---

## D050 — issue_comment — issue:258

**Date:** 2019-11-18T06:34:47Z
**Author:** royfielding
**GitHub record ID:** 554873375
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-554873375

text
For example,

  https://www.ibm.com/support/pages/isam-webseal-responds-400-bad-request-http-delete-body-content


---

## D051 — issue_comment — issue:258

**Date:** 2019-11-18T06:44:43Z
**Author:** royfielding
**GitHub record ID:** 554875742
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-554875742

text
I know we get a lot of grief from those sentences about "has no defined semantics", but I am quite certain that they are trying to forbid using a body while at the same time avoiding message parsers that are dependent on the request semantics. HEAD was a disaster and I was trying to prevent any further damage.


---

## D052 — issue_comment — issue:258

**Date:** 2019-11-18T06:59:12Z
**Author:** reschke
**GitHub record ID:** 554879367
**Source:** https://github.com/httpwg/http-core/issues/258#issuecomment-554879367

text
IMHO: at the end of the day, this ticket is about making a normative change that *will* break some existing use cases, so it would need a better reason than "it might not work".

But let's do a proper analysis first. You said that an intermediate MUST read the payload, but MAY drop it (right?). What part of the spec supports this? And is this specific to DELETE, or does it also apply to "PATCH" or "FOO"?


---

## D054 — pull_request — pr:300

**Title:** Clarify that request bodies on DELETE are not interoperable
**Date:** 2020-02-03T16:22:33Z
**Author:** mnot
**GitHub record ID:** 370404640
**Source:** https://github.com/httpwg/http-core/pull/300

text
Fixes #258


---

## D055 — pr_review — pr:300

**Date:** 2020-02-04T10:04:30Z
**Author:** royfielding
**GitHub record ID:** 352852815
**Source:** https://github.com/httpwg/http-core/pull/300#pullrequestreview-352852815

text



---

## D056 — pr_comment — pr:300

**Date:** 2020-02-04T10:14:41Z
**Author:** reschke
**GitHub record ID:** 581836867
**Source:** https://github.com/httpwg/http-core/pull/300#issuecomment-581836867

text
:-(


---
