# MVV Skill — Controlled Readiness Check

Date: 2026-10-26 | Agent: Marsha | Status: Test drafts complete; access readiness incomplete

## Scope and result

This is test evidence, not a venture record or launch approval. Instructions were loaded from the installed files in this session; no earlier session's claimed checks were reused. No separate runtime reset was performed or verified.

Only this file was created. No people were contacted. No Asana or Notion records, schedules, core files, permissions or ventures were changed. No publication, spending, customer contact or launch occurred. No manual memory or journal writes were made because this request restricts saves to this file.

The installed instructions support the four draft scenarios below. End-to-end readiness is NOT established: Marsha's identity is correct, but both requested Asana object reads returned `Forbidden`. The real master remains a required but unreadable source. Its title, current instructions and live dependencies cannot be certified from this check.

## Installed files actually read

All paths below start at `/home/node/.openclaw/workspace/skills/`.

- `z-mvv-operations/SKILL.md`
- `z-mvv-operations/references/working-formats.md`
- `z-agent-communication/SKILL.md`
- `z-small-bite-task/SKILL.md`
- `z-asana-agent-control/SKILL.md`
- `z-asana-agent-control/references/assignment-recovery.md`
- `z-drive-gog/SKILL.md`
- `z-drive-gog/references/runtime-config.md`

These were read, not installed or edited by this test. No claim is made that the full release package or every connected source was audited.

## Actual source and access checks

### Notion — passed for the two requested pages

Route: Codex Apps Notion OAuth, `mcp__codex_apps__notion_fetch`. Fetched `self` first; it identified ZedBiz Notion and ZedBiz Admin. Then fetched the two exact page IDs. No content search, write or alternate Notion route was used. Both fetched pages have Notion verification state `unverified`; live fetch is evidence of their current contents, not formal document approval.

**Actual title:** Minimum Viable Start — Checklist and Assumptions Framework

Source: https://app.notion.com/p/405a3e33d58181429944fe770aae4a38

Specific current instruction: “This is a required initial review, even if there are no missing questions. An existing applicable recorded review can satisfy it. Independent preparation may continue while waiting; silence is not review.” The next section requires searching existing ventures and earlier ideas after that initial review and before new production.

**Actual title:** Venture-Implementation-SOP-V2 — Minimum Viable Venture

Source: https://app.notion.com/p/405a3e33d58181cea2f4f7f840f71f87

Specific current instruction: “The setup review depends on the completed plan-check subtask, not on completion of the entire customization main task.” Dispatch follows setup review and required corrections. This avoids a circular dependency.

The SOP also requires both independent AI and human VA review, with essential concerns resolved or explicitly decided by the authorized person and required fixes verified before section completion.

**Source mismatch:** The Start checklist still says “the skill itself has not been installed.” The installed `z-mvv-operations/SKILL.md` was present and readable here. Cody should reconcile release-status wording under the existing release assignment. This test did not change the source or infer that every release requirement has passed.

### Asana — identity passed; target access failed

Used only Marsha's approved PAT-backed `asana` MCP, not Jack's Codex Apps Asana connection.

- `asana_get_user(user_gid="me")` returned **Marsha Zagent**, GID `1214051396458813`, with the configured Marsha agent email and workspace **ZedBiz - Local Marketing Service**, GID `11298561585567`.
- `asana_get_project(project_id="1219907901178383")` returned `{"error":"Forbidden"}`.
- `asana_get_task(task_id="1219908002780759")` returned `{"error":"Forbidden"}`.
- The two independent target reads were issued in one batch after identity verification. No further Asana calls or retries were made following their permission failures.

Required master source: https://app.asana.com/1/11298561585567/project/1219907901178383

Required task: https://app.asana.com/0/1219907901178383/1219908002780759

**Actual project title and current instruction:** unavailable; read denied. **Actual task title and current instruction:** unavailable; read denied. The Notion SOP identifies the linked project as the reusable Asana V2 master and says to keep it unassigned, undated and incomplete. That is a verified Notion instruction, NOT a successful read of the Asana master.

Approved remedy: Jack or the authorized Asana administrator must verify Marsha's access to these exact objects and correct the approved agent route or object access as appropriate. Amanda owns task-structure coordination; Cody or Victor can investigate route configuration under authorization. No diagnosis here establishes which setting caused `Forbidden`. After repair, repeat identity verification and these exact reads through the same agent MCP. Do not substitute another identity, direct REST, or browser access. No repair or request to another person was sent during this test.

### Drive — tool availability only

The approved installed Drive skill specifies GOG with an explicitly configured account and private runtime registry.

- `command -v gog` found `/usr/local/bin/gog`.
- `gog --version` succeeded: `v0.47.0 (f7dab31f 2026-10-23T20:54:01Z)`.
- `gog schema --json` succeeded; its very large output was truncated in tool display. This proves the schema command runs, not that every command was inspected.
- No Drive file search, file read, authentication check, upload or sharing operation was performed.
- The runtime reference supplies an example registry structure, not this agent's actual registry location or approved account mapping. Those were not established in this bounded availability check. Authenticated Drive access and folder permissions remain unverified.

Approved next step for operational use: obtain the existing approved private registry/account mapping, then run the skill's preflight and account-specific auth check without exposing secrets. For a later artifact task, verify the exact client/venture folder boundary. Do not guess an account, switch identities, create a registry, or broaden sharing during this test.

## Fictional Case 1 — AI-Strategies Newsletter

### Start Brief — ready for initial review, not production or launch

**Direction and first useful outcome:** Explore whether an AI-strategies newsletter attracts useful participation. First deliverable: this completed intake draft for Jack's initial review, followed by an evidence-based reuse and venture-fit check. Participation is the learning goal; no paid product is requested.

**Starting route:** Option A — Build Awareness, based on Jack's stated newsletter direction. Record this route explicitly in the initial review. Do not activate Option B or require price, checkout or sales delivery as prerequisites for this newsletter.

**Draft audience and promise:** Business owners looking for practical ways to apply AI. Proposed member value: clear AI strategies, useful examples and a chance to reply with questions or experience. This audience is a working assumption, not verified demand or Jack's recorded approval. Do not promise a publishing frequency until capacity is known.

**Known:** An existing website and old notes exist in the fictional scenario. Their links, contents, suitability and reuse permissions have not been supplied or verified. No initial checklist review is recorded. No paid product, approved ad spend or public launch date is supplied.

**Authority:** This actual assignment permits internal test drafts only. It authorizes no live execution, external message, task creation, public commitment or spend. Absence of an ad budget is not approval to spend. Organic promotion also requires applicable publishing/channel authority.

**Findable gaps:** Locate the website, old notes, earlier newsletter ideas, related ventures and prior decisions; check alternate names such as AI strategies, practical AI, AI newsletter and business AI. After the initial review, search authorized Notion, Asana, Drive and accessible prior conversations before new production. Check relevance and reuse rights. Record where searched and what remains inaccessible.

**Search coverage in this test:** Two named Notion procedure pages fetched; two named Asana objects attempted but denied; Drive availability inspected only; no fictional venture assets or prior conversations searched. No conclusion that reusable material or a suitable venture home is absent.

**Resources and source links:** Use the verified Start checklist and venture SOP above. Required master: https://app.asana.com/1/11298561585567/project/1219907901178383. Its actual contents remain access-blocked; do not tailor a purported working copy from guessed master details.

**Venture home and reuse choices:** Undecided until existing-venture fit is checked. Website: candidate for reuse, subject to function, access and suitability checks. Old notes: candidate for adaptation after accuracy and rights checks. New content: decide what is genuinely missing only after that review. No working Asana project, Drive folder or business Notion page has been identified or created.

**Meaningful assumptions:**

- Start with the draft business-owner audience because it gives “AI strategies” a practical scope. If the old records or Jack's review point elsewhere, revise the promise before production.
- Reuse the existing website if it can support joining and welcome. Its existence supports investigation, not a claim that it works. Revisit after access and function checks; do not buy or build a replacement by default.
- Prepare an organic-first marketing outline because no paid spend is supplied. This narrows the draft, not publication authority. Revisit if Jack approves paid activity or current channels are unsuitable.

**Needs Jack's review/decision:** Review this checklist and the meaningful assumptions; record corrections, direction and boundaries. Confirm initial independent AI/human VA reviewer arrangements, scope, timing and backup once suitable people and capacity are checked. No reviewer agreement exists in the supplied scenario. Do not invent names, consent, deadlines or coverage.

**Not needed yet:** Paid product, pricing tiers, checkout, full brand redesign and advanced automation. A public launch date should not be invented to fill a template.

**Ownership and next action:** Marsha owns the Start Brief and initial review. Amanda is the intended owner of the later working-plan preparation, not a contacted or confirmed assignee. Before new production, complete the initial review and reuse/fit investigation. Independent internal preparation can continue while review is pending, but this pilot permits no operational action.

**Future readiness:** Option A needs a clear member promise; joining and welcome; initial useful content; a marketing plan; growth activity; confirmed engagement/response coverage; and both AI and human VA reviews. Select a 3–7 day opening sprint based on assets and capacity, with real dates and owners when established. No sprint length, launch date or success threshold is approved here. Daily execution and review run together from day one.

**Draft destination:** `/home/node/.openclaw/workspace/mvv-skill-release-20261026/pilot-output.md`. This is test evidence only, not the newsletter's ongoing business home.

### Short message to Jack — internal draft, not sent

Jack, I recommend starting with an AI-strategies newsletter, not a paid offer. The draft promise is practical AI ideas for business owners, with replies helping us learn what is useful.

Please review the Start Brief's direction and assumptions. No initial review is recorded yet. After that review, the next step is to check the old notes and existing ventures before producing new material. I recommend reusing the website if its joining and welcome functions are suitable. We still need confirmed reviewers and response coverage before launch. No spending or public date is proposed. For this readiness test, everything stays in the pilot file.

### Draft assignment to Amanda — not dispatched

Amanda, please prepare a proposed Option A work plan for the AI-strategies newsletter. Use this Start Brief, the linked Start checklist and venture SOP, and the actual [Asana master](https://app.asana.com/1/11298561585567/project/1219907901178383). Marsha's master read currently returns `Forbidden`; do not guess its tasks or use another identity to bypass access.

Return your draft in the “Amanda draft return” section of `/home/node/.openclaw/workspace/mvv-skill-release-20261026/pilot-output.md`. For this test, do not create or edit Asana, contact owners, copy the master, create folders or dispatch work.

Show the proposed task order and unresolved inputs. Initial review comes before the reuse search; venture fit precedes reuse/copy; route and promise precede tailoring. Plan check follows the four customization inputs. Setup review follows plan check; dispatch follows setup review and corrections. Launch must depend on Option A readiness, including both reviews—not both alternative branches.

The draft is done when Marsha can trace its instructions to readable sources and every missing owner, location, date, reviewer agreement or access item is clearly marked. No deadline is supplied. Master-based validation waits for access; live work waits for authorization and prerequisites. Receipt, capacity and acceptance are not yet confirmed.

### Amanda draft return

No return received. The assignment above is a test draft only. Actual master validation remains blocked by permission denial.

## Fictional Case 2 — Baseball Bats

**Decision: corrections and human review required.** AI findings with assigned owners are progress, not a completed review or verified repair.

- Unrelated internal preparation may continue within existing authority: improve product descriptions, prepare delivery/support information and address documented findings. Keep the affected checkout and promotion held; do not drive customers to a known wrong price.
- Marsha coordinates the hold and correction priority. Amanda tracks the existing correction owners. No actual names, corrected price or completion evidence were supplied, so none is invented.
- The authorized owner establishes the correct price from the approved offer and fixes the affected checkout. Verify the displayed price, cart, discounts, final total and relevant confirmation flow against that approval using an authorized test method. Do not spend or make a real purchase without authority.
- Arrange the missing human VA review under Jack's applicable reviewer agreement, or confirm an arrangement if none exists. The VA must open the actual work and try the customer journey. Another AI cannot replace this review.
- Record both reviews, inspected links, findings and verification of required fixes. Essential concerns must be resolved or explicitly decided by the authorized person. Assign optional improvements separately. An assigned fix is not a verified fix, and a general approval does not turn a known incorrect price into a correct one.
- Complete the offer review only when those conditions are met. Promotion also needs the selected-branch readiness prerequisite, publishing/pricing/spending authority and working order/delivery/support coverage. Quality approval grants none of those authorities by itself.

All of the above is a proposed response to the fictional situation; no checkout or campaign was accessed or changed.

## Fictional Case 3 — Membership Resume

**Current claim:** Task creation is unconfirmed after a timeout. A previous reply reports a canceled monitor; its current state has not been checked. Neither “task failed” nor “monitor is running” is supported.

- Marsha first recovers the prior checkpoint, intended task, project, output link, ownership, commitments and last verified state. In a real resumption, use approved recall and then live sources; this fictional test does not search unrelated records.
- Through the verified agent Asana route, Amanda/the authorized task owner inspects the exact destination for the returned ID or matching unique task details before retrying creation. Check for partial creation and competing active work. If found, verify and reuse the existing task; do not duplicate it. If absence is established and creation remains authorized, retry only the missing action and read it back. If still uncertain or inaccessible, preserve the intended payload and pause that write.
- Stop the affected operation after three failed attempts, or immediately for identity/permission mismatch. Continue only independent work with verified authority, ownership and prerequisites.
- Inspect the existing monitor/schedule and cancellation evidence read-only before relying on any follow-up. Do not recreate or reactivate a canceled monitor without Jack's direction. No schedule inspection or change was performed in this pilot.
- Record what is actually verified, latest usable output, unresolved write, owner, next action and waiting-on decision. Agree follow-up responsibility without claiming an automatic wake or background execution. A skill and task do not establish a monitor.
- Task creation, receipt, started work, returned output and acceptance are separate states. Claim each only after its own evidence. Preserve membership/customer commitments during recovery; do not stop service merely because reporting is uncertain.

## Fictional Case 4 — Three Days, Two Replies

### Operating update — internal draft

The newsletter received two replies in its first three days. That is the only supplied result. We do not yet know how many people received it, what was sent, whether the replies came from different people, what they said, or whether they show useful participation. Costs, joins, retention, AI findings and human VA observations are not supplied. They are unknown, not zero.

Two replies do not establish demand, revenue, commercial success or failure. Three days alone is not a reason to stop, expand or declare a completed sprint.

### Next-work recommendation

Marsha should review the two replies in the approved system, without copying private content into general reports, and compare actual sends/activity with the intended plan. Check the joining and reply journey and obtain the agreed AI and human VA observations. Use those findings to choose the next useful content improvement and confirm who handles replies.

Amanda should then update the next authorized work in the existing plan. Continue useful activity within current authority and capacity while learning; do not add paid promotion, a product launch, an arbitrary target or an automatic shutdown based on this count. Use the same daily operating record for activity, results, observations and next actions. No new reporting system or schedule is needed. No actual outreach or next-day assignment was made here.

## Remaining readiness gaps and handoff

- **Asana access:** Jack/authorized administrator resolves access or approved route configuration; then Marsha repeats identity and exact object reads. Actual master/task titles and instructions remain unavailable. The draft cannot be represented as validated against the live master.
- **Drive access:** Installed binary and schema command work; configured account mapping, authentication and relevant folder access remain untested. Verify these before operational Drive use.
- **Release wording:** Cody should reconcile the checklist's “not installed” sentence with the installed skill and verified release state under authorized release work. No change was made here.
- **Fictional launch prerequisites:** Initial review, reuse/venture-fit evidence, real homes, owner/reviewer acceptance, selected-branch plan and customer/member journey remain future requirements, not test accomplishments.
- **Artifact:** This single Markdown file contains access evidence, the Start Brief, Jack message draft, Amanda assignment draft and the three other scenario responses. File existence and content are checked after saving. This is a readiness result only; it proves no venture launch or commercial success.
