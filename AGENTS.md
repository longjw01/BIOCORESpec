# Maintaining BIOCORESpec

Keep the design self-contained. Describe hardware and examples directly so readers never need another team project.

Keep robot code, device assignments, logs and commissioning records in the separate implementation project.

1. Read the [README](README.md) and affected documents. The [spec](2027-SystemCore-Foundation-v2.1.md) controls behavior, architecture, limits and hardware acceptance. [Guidelines](docs/coding-guidelines.md) govern code and teaching, [workflow](docs/implementation-workflow.md) governs progress and [checklist](docs/review-checklist.md) governs review. [Prompts](docs/agent-prompts.md) select a task. A shorter instruction never silently changes a requirement.
2. Trace changes by requirement ID. Surface conflicts with source, consequence and proposed resolution. Keep only the latest spec in the working tree. Replace the previous file when releasing a successor and preserve older releases in Git history. For an authorized behavior change create a versioned successor or explicit amendment with rationale, changed IDs, superseded text, acceptance tests and migration notes. Update entry points together.
3. Link instead of copying limits. Run `python3 tools/check_requirements.py` from this repository to catch stale IDs, including slash abbreviations. Check relative links, anchors, tables, diagram rendering and prompt scope. Have an independent reader walk the affected path from the README and use the review checklist for significant changes. Report untested scenarios.
4. For implementation work use the README transfer procedure. Never install this file as the robot project's root instructions. Respect existing project instructions. Software review never grants permission to deploy or move equipment.
