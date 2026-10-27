# Initial Marsha release

Date: 2026-10-26 | Maintainer: Cody | State: Validation and pilot pending

## Scope and authority

Jack directed completion of the Notion SOP and GitHub skill using ZedBiz's skill creation and agent communication standards, after asking to prepare Marsha to run a venture. The target is Marsha only. No venture has been selected for public launch. No fleet rollout, new monitor, spending, external campaign, customer commitment or core-file change is included.

## Risk and sources

Operational: the skill coordinates approved internal records and work. It does not contain scripts that publish, spend, process customer datasets or change infrastructure. Those actions retain their assignment-specific authority and specialist procedures. Relevant controls are clear boundaries, identity checks, uncertain-write readback, scoped retries, real review completion and recovery notes. The only script builds an allowlisted local package from committed source.

Reviewed the current GitHub Z AI Skill Developer, Z Agent Communication and Z SOP Framework instructions, their applicable references, and Marsha's live OpenClaw Skill Creator. The existing Notion MVV procedure and Asana master supply the business workflow.

## Target inspected

VPS1 hostname srv1404026; container marsha; node user. OpenClaw reported 2026.10.6. Skill root in container: `/home/node/.openclaw/workspace/skills`. Native creator: `/app/skills/skill-creator`. Explicit skills CLI owner: `main`. The communication skill is eligible and model-visible. Registry runtime fields are historical context, not installation evidence.

## Intended checks

- Repository, clean package and current OpenClaw validator.
- Runtime files match the GitHub source commit and package hashes.
- Fresh-session discovery and realistic awareness/offer/resume boundary behavior.
- Read-only access to the supplied Notion and Asana sources from Marsha's own approved routes.
- No forced paid offer on route A, no early commercial verdict, no false review completion, no duplicate action after an uncertain write.
- Rollback removes only the new skill from discovery or restores the preserved previous version, followed by discovery verification.

## Rollback

Before installation, verify the exact destination and preserve any existing version outside the discovery root. For this new skill, retain the validated package in the source checkout. To roll back, move only `skills/z-mvv-operations` into the recorded release evidence directory outside `skills`, then confirm it is absent from `openclaw skills info z-mvv-operations --agent main --json`. To recover, restore the validated package and verify hashes and discovery again. Do not remove unrelated files or restart active work.

## Results

Pending execution. Source commit, checks and actual pilot results will be added before completion is claimed. Business launch readiness still requires the selected venture's Start Brief, authority, owners and reviews.
