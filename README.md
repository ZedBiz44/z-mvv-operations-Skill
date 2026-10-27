# Z Minimum Viable Venture Operations

This repository holds ZedBiz's `z-mvv-operations` skill for Marsha. It turns Jack's direction into coordinated venture work using the existing MVV process. `SKILL.md` is the authoritative runtime instruction; Notion owns the human operating procedure.

## When to use

Use for starting, resuming, coordinating or improving a ZedBiz venture, community/list or product/service offer. It supports awareness-first and offer-first work, independent review, clear assignments and ongoing operations.

## Do not use

Do not use this skill to authorize a new launch, budget, customer commitment, system change or recurring monitor. A request to review stays a review. Standalone specialist production belongs to the appropriate specialist skill.

## Operating sources

- [Venture SOP](https://app.notion.com/p/405a3e33d58181cea2f4f7f840f71f87)
- [Start checklist](https://app.notion.com/p/405a3e33d58181429944fe770aae4a38)
- [Skill requirements](https://app.notion.com/p/405a3e33d5818138a9f1e1cc04344a5d)
- [Asana master](https://app.asana.com/1/11298561585567/project/1219907901178383)
- [Communication standard](https://github.com/ZedBiz44/z-agent-communication-Skill)

## Validate and package

Use the current installed Z AI Skill Developer validator, not a guessed local validator:

```sh
python3 /home/node/.openclaw/workspace/skills/z-ai-skill-developer/scripts/validate_skill.py --repository .
python3 scripts/build_package.py
python3 /home/node/.openclaw/workspace/skills/z-ai-skill-developer/scripts/validate_skill.py dist/z-mvv-operations
python3 /app/skills/skill-creator/scripts/quick_validate.py dist/z-mvv-operations
```

The paths above were inspected on Marsha; verify the current target paths before reuse. The build script includes only the runtime files named in `package-resources.txt` and refuses untracked runtime inputs. Commit runtime source before building a release package. Read `docs/release.md` for source, checks, target and rollback evidence.

## Installation and safety

Operational scope: coordinate authorized internal records and specialist handoffs on Marsha only. Keep secrets and private customer data out of this repository. Approval to install the skill is not approval to publish an offer or spend money. Wider installation needs Jack's approval.

Install the validated `dist/z-mvv-operations` folder into Marsha's verified workspace skill root, preserving an existing copy if present. Check discovery with an explicit agent owner and use a fresh session for behavior testing. Preserve unrelated skills, core files, schedules and active work.

The skill depends on the installed `z-agent-communication` standard and existing approved business-system routes. It creates no tools or background schedule. Use the existing venture SOP instead of copying it into this repository.

Operating SOP: https://app.notion.com/p/406a3e33d58181a680d3d274b6d1bc2a

Release: installed on Marsha; scenario and source-access checks passed. Ready for venture intake; selected-venture file setup and write permissions must still be verified. See [release evidence](docs/release.md).
