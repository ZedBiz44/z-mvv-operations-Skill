# MVV access repair — 2026-10-26
## Authorization and pre-change record
Jack's scoped access-repair authorization was relayed by Cody in this assignment. No repeat approval required. Amanda uses the approved PAT-backed asana MCP only.
Identity verified: Amanda zbiz, amanda@zedworks.com, 1213974002925107; workspace 11298561585567.
Project: 1219907901178383. Review task: 1219908002780759.
Before: public_to_workspace; team 1200297728785990 (Zz-Asana-Templates); owner Jack 2276866052028; returned members list Jack only. Project start/due null, archived false. Review task unassigned, due null, incomplete.
Amanda can functionally GET both exact objects already. Marsha 1214051396458813, marsha@agents.zbiz.ca verified in workspace; own-account Forbidden is supplied evidence, not reproduced by Amanda.
Membership/access-level named read returned {"error":"No matching route for request"}. This is a route capability failure, not proof of denied permission or cause.
## Participants and planned change
Current project PEOPLE, detailed SOP 405a3e33d58181cea2f4f7f840f71f87, operating SOP 406a3e33d58181a680d3d274b6d1bc2a, and duties 403a3e33d58180deb292c9df821f5a76 were read through approved connectors.
Ongoing roles: Marsha coordinates operations/priorities; Amanda maintains Asana. Jack is already owner/member. Specialists and reviewers are conditional venture selections, not current named participants. No live venture or agreed human reviewer exists. Add only Amanda and Marsha.
Intended access: ordinary project member/editor, not admin; use named add_project_members with exact user GIDs. No team/org membership or privacy changes.
Impact: these two participants become explicit project members with access to project tasks. No task execution, content edits, dates, assignments, completion, duplication, spending, schedules or external messages.
Rollback: named remove_project_members on this exact project with only newly added user GIDs 1213974002925107 and 1214051396458813, after checking current state; preserve Jack and all preexisting members. Not executed.
## Verification plan
Read project member list and exact review task back. Check unchanged project/task content and task IDs/status. Detailed membership role route is unavailable; do not overclaim roles. Cody repeats Marsha own-account identity and exact reads separately.

## Result and read-back
Scoped membership repair succeeded through asana_add_project_members with data.members = ["1213974002925107","1214051396458813"]. No other mutations were made.
Independent asana_get_project read-back returned:
- Jack Zenert 2276866052028 — before member/owner; after member/owner, unchanged.
- Amanda zbiz 1213974002925107 — before absent from explicit member list; after explicit member.
- Marsha Zagent 1214051396458813 — before absent from explicit member list; after explicit member.
- default_access_level: editor; minimum_access_level_for_customization: editor; minimum_access_level_for_sharing: editor.
- privacy_setting public_to_workspace, team 1200297728785990 and owner Jack unchanged.
No admin grant was requested. Individual membership access_level was NOT independently returned: named membership route failed as recorded above. Default editor is project-level evidence, not an individual-role read-back.
The add-members response also listed the two newly added users as project followers (normal membership-side effect); exact review-task followers remained Jack only.

## Preservation checks
Exact parsed before/after comparison passed for all originally requested project fields except the intended member list change. Project notes were identical.
Exact review-task JSON comparison passed: same content, unassigned, null due date, incomplete.
Exact project-task-list comparison passed: 23 main tasks, same IDs, order, notes and returned status/date/assignee fields; all unassigned, undated and incomplete. No pagination continuation was returned. No task/subtask structure mutation was called.
Project read-back: completed false, archived false, start_on null, due_on null.
No venture was activated or selected; no reviewer chosen; no team or organization access broadened.

## Functional verification and remaining gap
Amanda's own approved PAT can read both project 1219907901178383 and review task 1219908002780759, before and after repair. This proves Amanda's exact-object read access; no task-edit probe was made because the master must remain untouched.
Marsha's verified exact identity is now an explicit project member. Her own-account functional read verification is pending Cody's separate repeat of identity plus both exact reads. Amanda did not borrow Marsha's identity and cannot certify that test.
Jack remains owner/member. No other current named ongoing participant is documented; specialists and AI/human reviewers require venture-specific selection. Their access is not claimed.
Individual role inspection is limited by exact absent/broken capability: asana_get_project_memberships returns "No matching route for request". Approved remedy: Cody/authorized technical maintainer repairs the named membership-read route in Amanda's existing asana MCP, or checks individual role through an authorized owner connection. No guessed API endpoint or identity bypass was attempted.
If Marsha's exact reads still fail, preserve this membership receipt and have Cody investigate her own approved connector/object authorization. Membership success alone does not establish the original cause.
Drive/Notion operating access and future venture-specific participants are outside this Asana repair; no broader readiness claim is made.

## Rollback and handoff
Rollback remains available, not executed: use asana_remove_project_members on project 1219907901178383, data.members containing only Amanda 1213974002925107 and Marsha 1214051396458813, then read back. Confirm no subsequent reliance before rollback. Preserve Jack, privacy, team, content and tasks. Review project followers separately if exact follower-state restoration is required; do not remove any preexisting task follower.
Next owner: Cody — repeat Marsha own-account identity and both exact reads; record functional outcome and investigate only if still denied.
Receipt destination: /home/node/.openclaw/workspace/mvv-access-20261026/result.md. No Discord or other external messages sent.



