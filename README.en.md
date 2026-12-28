# Meta-Prompt

**Goal-Driven Agent Collaboration**  
*Clarify the intended result, agree on key decisions, and verify the deliverable.*

[![Version 3.0.0](https://img.shields.io/badge/version-3.0.0-blue)](https://github.com/75032511/Meta-Prompt/releases/tag/v3.0.0)
[![MIT License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Lite and Pro](https://img.shields.io/badge/editions-Lite%20%7C%20Pro-6554C0)](v3.0.0/README.md)

[简体中文](README.md) | **English**

[Installation and rollback (ZH)](v3.0.0/README.md) · [Release notes (ZH)](https://github.com/75032511/Meta-Prompt/releases/tag/v3.0.0) · [Previous version 2.5.0](v2.5/README.md)

**Direct downloads**  
[Lite](https://github.com/75032511/Meta-Prompt/releases/download/v3.0.0/Meta-Prompt-3.0.0-Lite.zip) · [Pro](https://github.com/75032511/Meta-Prompt/releases/download/v3.0.0/Meta-Prompt-3.0.0-Pro.zip) · [Full, both editions](https://github.com/75032511/Meta-Prompt/releases/download/v3.0.0/Meta-Prompt-3.0.0-Full.zip) · [SHA-256 checksums](https://github.com/75032511/Meta-Prompt/releases/download/v3.0.0/SHA256SUMS.txt)

---

## 1. Introduction

Meta-Prompt is a Chinese-language Agent Skill for collaborating from the first request through final verification. Start with your goal and any materials you already have. The assistant checks available evidence and asks about gaps that could change the plan or deliverable.

Version 3.0.0 provides two independently installable editions, **Lite** and **Pro**. Start with Lite for everyday, learning, office, and development tasks. Select Pro for work that involves complex constraints, state recovery, or explicit per-task approval. Full packages both skill directories.

## 2. Motivation

| Pain point | How 3.0.0 handles it |
| --- | --- |
| The source material is clear but the delivered format is hard to use | Confirm the use case and the requirements that affect delivery |
| Decisions are spread across turns, and accepting an option requires restating the request | Group independent questions when appropriate. When there is a grounded recommendation, present a numbered card and let the user reply `按推荐` (go with the recommendation) |
| A clarification choice is settled while execution still needs approval | Pro presents the current plan and waits for separate, explicit approval |
| Old requests can be replayed after a restore | Check that the restored instance receives a fresh generation, rejects stale requests, and preserves the original state when validation fails |
| A document, table, or code sample looks complete until someone opens or runs it | Check the final artifact in proportion to risk and report what remains unverified |

## 3. Lite / Pro Editions

| Capability | Lite | Pro |
| --- | --- | --- |
| Invocation | Implicit invocation is enabled. You can also use `$meta-prompt-lite` | Use `$meta-prompt-pro` or explicitly agree to upgrade from Lite |
| Typical work | Well-defined everyday tasks or requests with a few decisive gaps | Constrained scheduling, engineering verification, data recovery, or work with strict approval needs |
| Planning and approval | Proceeds directly on clear, authorized, low-risk work. Submits a plan for major trade-offs or high-risk actions | Presents a plan for each task and waits for explicit approval of that plan |
| Verification | Uses the smallest check that resolves the relevant risk | Uses references and local tools as needed to verify evidence, limits, and recovery behavior |

## 4. Workflow Example

> **You:** Turn these group-presentation requirements into a peer review form. The teacher will tally the results after class.
>
> ❓ **Q1 · Format** Would you prefer a one-page printed checklist or an editable spreadsheet? The format affects how reviewers fill it in and how the teacher collates responses.  
> ➡️ **Recommendation** Use an editable spreadsheet for easier collation. Reply `按推荐` to accept it.
>
> **You:** 按推荐

Lite can prepare and verify the form once the use case, content, and permissions are clear. Pro first presents the preparation and verification plan, then waits for approval.

## 5. Quick Start & Verification

Extract the selected installer. For a Codex project, place the complete skill directory under `.agents/skills/` and invoke it by name. If you already have a skill with the same name, follow the [migration instructions (ZH)](v3.0.0/README.md).

Version 3.0.0 passed **36 local tests**. Its packages also passed independent extraction, rebuild, and SHA-256 verification. The model pilots covered Lite recovery across instances and Pro's clarification card followed by a separate approval request. See the [release notes (ZH)](https://github.com/75032511/Meta-Prompt/releases/tag/v3.0.0) for test scope.



<details>
<summary>Expand the original 2.5.0 overview</summary>

# Meta-Prompt

**Goal-Driven Adaptive Agent Framework**  
*Turn rough natural-language intent into clarified decisions, stress-tested plans, and verified outcomes.*

> Let AI understand your intent instead of making you learn how to command AI.

**Less Prompting, More Intelligence.**

[![Version](https://img.shields.io/badge/version-2.5.0-blue)](v2.5/RELEASE_NOTES.md)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Editions](https://img.shields.io/badge/editions-Lite%20%7C%20Pro-6554C0)](v2.5/dist)

[简体中文](README.md) | **English**

[Quick Start (ZH)](v2.5/INTRODUCTION.md) · [Installation (ZH)](v2.5/docs/installation.md) · [Workflow (ZH)](v2.5/docs/workflow.md) · [Architecture (ZH)](v2.5/docs/architecture.md) · [Test Report (ZH)](v2.5/docs/test-report.md)

**Direct Downloads**: [Lite](v2.5/dist/Meta-Prompt-Lite.zip?raw=true) · [Pro](v2.5/dist/Meta-Prompt-Pro.zip?raw=true) · [Full (Both Editions + Docs)](v2.5/dist/Meta-Prompt-Full.zip?raw=true)

Use **Lite** as your daily default (the sole implicit auto-trigger entry). Step up to **Pro** for high-rework, multi-system, or irreversible work. *Full* simply bundles both standalone skills, optional minimal routing snippets, and Chinese documentation—it is not a third runtime mode.

*(Note: The packaged skill rules, prompts, and detailed docs inside `v2.5/` are currently written in Chinese. They work cleanly with multilingual frontier models across Codex, Claude Code, and other Agent Skills hosts.)*

![Meta-Prompt 2.5.0 Zero-Hint Comparison](assets/hero-comparison-en.png)

---

## 1. Introduction

Meta-Prompt is a general-purpose collaboration **Agent Skill** that shifts traditional prompt-engineering overhead—requirement elicitation, role framing, thinking strategy, output design, planning, capability orchestration, and quality verification—from the user onto the AI itself.

It is not a static prompt template, not a single-domain playbook, and not a bloated ceremony forced onto every trivial task.

You start in plain natural language—even with a half-formed idea. Meta-Prompt directs the agent to silently verify any facts available in existing files or tools first, organize unresolved decisions into a **decision-tree frontier**, ask 1–3 independent high-leverage questions per round with explicit trade-offs and default recommendations, and then execute, counterexample-verify, and deliver within approved boundaries.

Version **2.5.0** ships a dual-edition **Lite / Pro** architecture:

- **Lite**: Daily default and the **only** implicit auto-trigger entry. Answers simple requests directly; resolves non-trivial gaps via compact frontier cards (1–3 questions/round with `➡️ Recommended`); explicitly composes with domain-specific skills (PPTX, DOCX, coding, browser, etc.) instead of replacing them.
- **Pro**: Heavyweight mode for multi-system coupling, high rework cost, or irreversible decisions. Implicit auto-triggering is **disabled** (`allow_implicit_invocation: false`)—enter only via explicit invocation or by accepting an upgrade offered by Lite. Enforces **three hard gates**: 6 closed core branches, a mandatory devil's-advocate **stress-test round**, and **≥ 6 substantive independent decisions**, followed by strict plan approval.
- **User-Controlled Upgrade**: When Lite detects high coupling or irreversible risk, it names one concrete risk and asks `"Upgrade to Pro, or continue with Lite?"` Once declined, it respects your choice without nagging.

---

## 2. Motivation

Traditional prompt engineering expects users to answer specialist questions upfront:

- Which expert persona should the model adopt?
- Which reasoning framework applies?
- What hidden constraints, edge cases, and kill criteria matter?
- Which tools or domain skills should be invoked?
- What delivery format and style fit the audience?
- How do you verify the deliverable actually works instead of just *looking* plausible?

In practice, users often lack that exact specialist knowledge—and even experienced builders waste time re-typing the same scaffolding. Meanwhile, giant monolithic system prompts dilute model attention, and naive sequential questioning (1 question at a time for 8–10 turns) creates painful friction.

Meta-Prompt 2.5.0 targets each failure mode directly:

| Pain Point | How Meta-Prompt 2.5.0 Handles It |
| --- | --- |
| Users don't know how to write structured prompts | Start in natural language; let the AI surface real intent and gaps |
| AI follows instructions literally but misses the real goal | Separates goals, requested means, and unverified assumptions; flags conflicts upfront |
| AI dumps 12 unordered questions in one wall of text | **Bounded decision-tree frontier**: 1–3 independent ready questions/round; dependent follow-ups wait |
| One-question-at-a-time feels painfully slow | Unified `❓ Qn` + `➡️ Recommended` card format enabling one-line replies (`"go with recommended"`) |
| AI asks users for facts it could look up itself | **Facts belong to AI, decisions belong to humans** (silent inspection or read-only subagents first) |
| AI guesses early on ambiguous tasks to appear fast | Non-trivial tasks never skip key decisions; Pro enforces 3 hard gates including a **stress-test round** |
| Lite and Pro fight over implicit auto-triggering | Pro sets `allow_implicit_invocation: false`; Lite is the sole auto entry and composes with domain skills |
| Saying "looks good" during clarification triggers premature execution | Clarification quick-confirm **never** substitutes for explicit approval of the submitted plan |
| Polished output fails in practice or fakes verification | Maps criteria to observed evidence, requires **counterexample checks** in Pro, and reports untested items |

---

## 3. Core Philosophy

1. **Intent Over Literal Instructions**: Users own desired outcomes and value trade-offs; AI owns execution paths within authorized bounds. When a requested method contradicts the stated goal, AI flags the conflict and suggests an alternative before proceeding.
2. **High Questioning Standards, Low Interaction Friction**: Spending 1–2 minutes locking down key decisions pays for itself many times over compared to rework. Decision-tree frontier batching plus default recommendations preserves strict depth while cutting round-trips sharply.
3. **Facts Belong to AI, Decisions Belong to Humans**: Never burn a question slot on facts that can be verified from context, local files, documentation, or read-only tools/subagents.
4. **Autonomy Inside Explicit Boundaries**: AI chooses low-risk reversible implementation details autonomously, while never treating version selection, format choice, `"got it"`, or silence as execution authorization.
5. **Match Process Weight to Task Risk**: Trivial requests finish immediately; everyday multi-step tasks stay in Lite; high-stakes, coupled, or irreversible tasks step into Pro.

---

## 4. Lite vs Pro Editions

Lite and Pro are not "weak" vs "smart"—they represent two calibrated collaboration depths.

| Dimension | Lite (Default) | Pro (Deep / High-Stakes) |
| --- | --- | --- |
| Invocation | **Sole implicit auto-trigger** (`allow_implicit_invocation: true`) or explicit | **Explicit / upgrade only** (`allow_implicit_invocation: false`) |
| Best For | Everyday multi-step work, single-goal plans, low/moderate rework cost | Multi-party/multi-system coupling, high rework, irreversible decisions |
| Questioning Engine | Bounded frontier batching (1–3 independent Qs/round + `➡️ Recommended`) | Bounded frontier batching (2–3 independent Qs/round + `➡️ Recommended`) |
| Clarification Gate | No guessing on non-trivial gaps; typically 1–2 rounds (2–4 decisions) | **3 hard gates**: 6 core branches + **mandatory stress-test round** + **≥ 6 decisions** |
| Output Design | Merges meaningful output choices right into the frontier | Delivery subtree (`medium → format → style`), 2–4 options + sample + 1 recommendation |
| Prompt Export | Export-only when requested | Explicit 4 routes: direct, export-only, export + execute, revise |
| Execution Approval | Low-risk authorized tasks run directly; high-risk/cost/external wait for plan | **Always** submits full plan (incl. fallback & checks) and waits for explicit approval |
| Scope Changes | Re-evaluates risk and confirms or offers Pro upgrade | Material changes **reset stress-test status**, requiring re-test & fresh plan approval |
| Verification | Checks key facts, counts, format, or main path | Full evidence mapping + **mandatory counterexample / edge-case check** |
| Memory | Session-only by default | 4-layer memory (temp / project / user / lessons), **separately authorized** |
| Footprint | Single `SKILL.md` (zero extra reads) | Entry + **3 merged stage modules** (loaded on demand) |

---

## 5. Key Features

### 01. Structured Intent Intake & Conflict Detection
Separates **user requirements**, **verified facts**, and **open assumptions**. Spots contradictions early (e.g., presenting 40 slides in 5 minutes leaves 7.5 seconds per slide) and asks which constraint yields instead of silently compressing quality.

### 02. Single-Entry Routing & User-Controlled Upgrade
- `meta-prompt-lite` uses a three-part description (**positive intent signals + negative exclusions + combinable with domain skills**) so trivial tasks aren't interrupted.
- `meta-prompt-pro` disables implicit invocation so Lite and Pro never compete.
- Lite suggests upgrading only on genuine coupling, high rework, or irreversible risk—never merely because a task is long. Declining once stops repeated prompts unless scope or risk materially changes.

### 03. Decision-Tree Frontier Batching & Recommendation Cards
Pending decisions are ordered by dependency. Each round asks **only the 1–3 independent decisions whose prerequisites are already settled**—downstream dependent questions wait for the next turn:

```markdown
❓ **Q1 - Audience & Scenario**: Is this for passengers checking before boarding, or support agents handling complaints?
- A. First-time passengers (highlight the "Downloaded" badge and offline path)
- B. Support agents (highlight status distinctions and troubleshooting steps)

➡️ Recommended: A — the most common confusion at launch is whether "Downloading" works offline.

---

❓ **Q2 - Deliverable Form**: One concise in-app/chat reminder, or a short reference guide?

➡️ Recommended: A concise reminder under 50 words (low risk, ready to use).

> Reply "agree / recommended" to accept all defaults, or override specific items (e.g., "Q1 B, rest recommended").
```

If a user prefers slower pacing, saying `"one question at a time"` switches cleanly to single-question mode without lowering quality standards.

### 04. Facts First, Questions Second
Before asking anything, the agent inspects provided context, files, and environment (delegating to a read-only subagent when supported). "Fake questions" whose answers wouldn't change the deliverable are dropped.

### 05. Pro's Three Hard Gates (Anti-Laziness Guarantees)
Before drafting an execution plan, Pro must pass all three gates:
1. **Gate 1 — 6 Core Branches Closed**: Goal & Action, Trade-off Priority, Kill Criteria (unacceptable outcomes), Hard Constraints & External Dependencies, Delivery & Maintenance Specs, and Empirically Verifiable Acceptance Criteria.
2. **Gate 2 — Mandatory Stress-Test Round**: Even after the 6 branches appear settled, Pro **must** run 1 devil's-advocate frontier round challenging hidden premises, worst-case rollback/fallback plans, and hidden maintenance costs. New branches uncovered here loop back into the frontier.
3. **Gate 3 — ≥ 6 Independent Substantive Decisions**: Counted per independent decision (3 independent decisions in one frontier round count as 3, and decisions answered in Lite carry over). Must include at least 1 kill-criteria/fallback decision and 1 stress-test round.

### 06. Layered Delivery Subtree
Checks `medium → format → style` in dependency order. Already-specified layers are skipped automatically (mentioning `"Word report"` skips straight to style; mentioning `"PDF"` asks only for style). Verifies actual tool capability before recommending a format.

### 07. Portable Prompt Export & Four Routes
| Route | Delivery After Explicit Plan Confirmation |
| --- | --- |
| Direct execute | Build the approved deliverable with verification evidence |
| Export prompt only | Output a self-contained, scrubbed prompt reusable in any other AI tool—**never executes the task** |
| Export + execute | Deliver both the portable prompt and the completed, verified output |
| Revise | Return to the highest-impact open decision or stress-test item before planning |

### 08. Domain-Skill Composition
Meta-Prompt orchestrates alignment and verification while delegating specialized execution to domain skills (Word/PPT/Excel/PDF, coding/TDD/code-review, browser, design) available in the host.

### 09. Strict Plan Confirmation Guardrails
Pro's plan includes scope, kill criteria, delivery spec, steps/dependencies, risk fallback/rollback, external side effects/permissions, and verification checks—then stops and asks `"Do you confirm this plan?"`. Replies like `"got it"`, `"seen"`, picking a format, or an earlier `"recommended"` during clarification **never** authorize execution (including full drafts in chat).

### 10. Context Inheritance & Re-Stress-Test on Material Changes
Switching between Lite and Pro carries over goals, constraints, settled decisions/counts, evidence, and authorization boundaries. Material changes to goals, kill criteria, hard constraints, delivery specs, routes, or permissions invalidate the previous plan **and reset stress-test status**, requiring a targeted re-test and fresh plan approval.

### 11. Risk-First Verification & Mandatory Counterexample Check
Every acceptance criterion and kill criterion maps to observed evidence, plus **at least one targeted counterexample or edge-case check** in Pro (e.g., duplicate record flipping a metric, empty input / retry behavior in code, missing disclaimer on first screen of a doc, implicit permission leak in an exported prompt). Unverified items are labeled explicitly—never disguised as tested.

### 12. Four-Layer Memory with Separate Authorization
Splits memory into **temporary / project / user / lessons**. Plan confirmation **never** grants long-term memory permission. Persisting preferences requires separate approval specifying minimal content, destination, and scope—no secrets, credentials, or hidden files, and one approval never authorizes batch writes.

### 13. Three Merged Stage Modules
Pro consolidates the previous 6 small reference files into 3 high-density lifecycle modules (`01-clarify-delivery.md`, `02-prompt-execution.md`, `03-verify-memory.md`), keeping progressive disclosure while cutting multi-turn file-read overhead in half.

### 14. Full User Control & Clean Escape Hatch
Invoke Lite or Pro explicitly at any time, or say `"skip Meta-Prompt this time"` to exit cleanly (host permissions and safety requirements always remain active).

---

## 6. Workflow

```mermaid
flowchart TD
    A["User expresses intent in natural language"] --> B{"Explicit version?"}
    B -->|Lite| D["Lite frontier clarification (1-3 Qs/round)"]
    B -->|Pro| F["Pro decision-tree frontier"]
    B -->|None| C{"Task nature"}
    C -->|Trivial single-step| S["Answer directly"]
    C -->|General multi-step / vague| D
    C -->|Coupled / high-rework / irreversible| G["Explain risk & offer upgrade"]
    D --> E{"High coupling or risk?"}
    E -->|Yes| G
    E -->|No| L{"High risk or major trade-off?"}
    G -->|Decline, stay in Lite| L
    G -->|Accept, inherit context| F
    F --> G1["Gate 1: 6 core branches + delivery subtree closed"]
    G1 --> G2["Gate 2: Mandatory stress-test round"]
    G2 --> G3{"Gate 3: >= 6 decisions & frontier clear?"}
    G3 -->|No| F
    G3 -->|Yes| J{"Prompt route"}
    J -->|Revise| F
    J -->|Direct / Export+Execute| K["Full plan (incl. fallback & checks)"]
    J -->|Export only| KP["Export-only plan"]
    L -->|Yes| K
    L -->|Low-risk & authorized| M["Execute (compose domain skills)"]
    K --> N{"Explicit approval of current plan?"}
    KP --> N
    N -->|No / ack only| O["Wait (read-only checks only)"]
    N -->|Approved| M
    S --> P["Brief sanity check"]
    M --> Q{"Evidence + counterexample check"}
    Q -->|Failed| R["Fix & re-test affected items"]
    R --> M
    Q -->|Passed| T["Deliver evidence & unverified items"]
```

---

## 7. Comparison vs Traditional Prompts

| Dimension | Traditional Prompts | Meta-Prompt 2.5.0 |
| --- | --- | --- |
| Input | Detailed upfront persona, steps, format & rules | Natural language; key choices resolved via frontier cards |
| Fact Checking | User pastes all background upfront | AI inspects available context/files first; asks only decisions |
| Clarification | Either guesses wildly or dumps 15 questions | Bounded frontier (1–3 independent Qs/round) + defaults |
| Risk Review | Depends on user remembering edge cases | Built-in **mandatory Pro stress-test** & kill criteria |
| Output Design | User picks medium/format upfront | Dependency-ordered delivery subtree with concrete previews |
| Approval Hygiene | Easy to blur "sounds good" with "go execute" | Clarification quick-confirm strictly separated from plan approval |
| Verification | User manually catches flaws and iterates | Criteria-to-evidence mapping + counterexample check |

---

## 8. Advantages

- **Strict depth without sluggishness**: Raised Pro gates paired with frontier batching and recommended defaults keep rounds tight.
- **Guards against common agent failure modes**: Blocks premature guessing, sycophancy, `"got it"` false approvals, export-only overreach, and fake verification.
- **Clean auto-trigger hygiene**: Lite as sole auto entry, negative exclusion boundaries, domain-skill composition, and Pro set to `allow_implicit_invocation: false`.
- **Portable & dependency-free at runtime**: Pure Markdown `SKILL.md` specification with deterministic Python build/validation scripts.
- **Transparent engineering checks**: Public offline state-machine validator (`trace.py`), 51 preset traces, and 12 implicit auto-trigger probes.

---

## 9. Use Cases & Realistic Examples

| Audience | Typical Tasks |
| --- | --- |
| AI Beginners | Turn rough ideas into concrete results with guided recommendations |
| Students & Researchers | Literature synthesis, comparison memos, competition decks |
| Software Developers | Debugging, feature specs, architecture refactors, risky migrations |
| Product & Design | Requirement alignment, trade-off memos, deliverable design |
| Workplace / Ops | Stakeholder updates, feedback synthesis, high-polish docs/PPTs |
| Multi-Agent Users | Consistent collaboration protocol & portable prompt export |

### Example 1: Casual Vague Request (Routes to Lite)
> *"I have a messy pile of reading notes lately and want to tidy them up."*  
Lite detects missing goal, tool, and intended use, asks 1 frontier round (2–3 Qs with `➡️ Recommended`), and delivers once confirmed.

### Example 2: Plain Phrasing Hiding Heavy Coupling (Offers Pro Upgrade)
> *"We want to merge loyalty points between our legacy store and the newly acquired store, launching on the 1st of next month."*  
Even without keywords like "risk" or "rollback", Lite flags account merging, point conversion conflicts, historical liability, and cutover failure—asking `"Upgrade to Pro, or continue with Lite?"`.

### Example 3: Domain-Skill Composition
> *"I need to give a 30-minute sharing session to new hires next week on using AI at work."*  
Lite aligns audience background and format first instead of generating a generic 20-slide deck blindly, then hands off to available PPT/document skills.

### Example 4: Internal-to-Public Confidentiality Gate
> *"Smooth out this retrospective note—I'm posting it to our public blog in a bit."*  
Flags confidential metrics/client names and asks for redaction boundaries before editing.

### Example 5: Export-Only Portable Prompt
> *"`$meta-prompt-pro` Help me clarify this idea, then export a standalone prompt for another agent—do not execute the task."*  
Delivers only a clean, host-independent prompt after the export plan is confirmed.

---

## 10. Downloads & Installation

| Package | Contents | Link |
| --- | --- | --- |
| Meta-Prompt Lite | Standalone Lite skill (sole implicit auto entry) | [Download Lite ZIP](v2.5/dist/Meta-Prompt-Lite.zip?raw=true) |
| Meta-Prompt Pro | Standalone Pro skill + 3 merged stage modules | [Download Pro ZIP](v2.5/dist/Meta-Prompt-Pro.zip?raw=true) |
| Meta-Prompt Full | Both skills, optional minimal routing & Chinese docs | [Download Full ZIP](v2.5/dist/Meta-Prompt-Full.zip?raw=true) |

[SHA-256 Checksums](v2.5/dist/SHA256SUMS.txt) · [2.5.0 Release Notes (ZH)](v2.5/RELEASE_NOTES.md)

### Manual Installation
1. Download and unzip the edition you want.
2. Copy the **full skill directory** into your host's skills folder (Pro requires its `references/` subfolder).
3. **Upgrading from 2.0.0**: delete the old `meta-prompt-pro/references/` directory first so legacy 6-module files don't remain alongside the new 3 modules.
4. Start a new chat session so the host reloads `SKILL.md` and `openai.yaml`.

| Host | Project Directory | Global Directory | Explicit Invocation |
| --- | --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` (Win: `%USERPROFILE%\.agents\skills\`) | `$meta-prompt-lite` / `$meta-prompt-pro` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `/meta-prompt-lite` / `/meta-prompt-pro` |
| Other Agent Skills Hosts | Per host spec | Per host spec | Per host convention |

### Optional: 4-Line Minimal Always-On Router
Because `description`-only auto-triggering varies across models, power users can merge [AGENTS.md.example](v2.5/config/AGENTS.md.example) or [CLAUDE.md.example](v2.5/config/CLAUDE.md.example) into their instruction file for higher recall while still deferring to specialized domain skills.

---

## 11. Usage Shortcuts

- **Natural start**: Describe what you want in plain language; trivial requests finish right away.
- **Fast frontier replies**:
  - `"agree"` / `"recommended"` — accepts all recommended defaults in the current frontier round (**does not** approve execution plans).
  - `"Q1 B, rest recommended"` — overrides one branch and accepts the rest.
  - `"one question at a time"` — slows down to single-question turns without relaxing quality gates.
- **Upgrade / Escape**: Reply `"upgrade to Pro"` / `"continue with Lite"`, call `$meta-prompt-pro` / `/meta-prompt-pro` explicitly, or say `"skip Meta-Prompt this time"`.

---

## 12. Architecture

```text
v2.5/
├── core/                 # Shared protocol (shared.md) & minimal router (router.md)
├── lite/                 # Lite entry & openai.yaml (implicit: true)
├── pro/                  # Pro entry, openai.yaml (implicit: false) & 3 stage modules
├── config/               # Generated AGENTS.md / CLAUDE.md routing examples
├── dist/                 # Standalone built skills, reproducible ZIPs & SHA256SUMS.txt
├── docs/                 # Architecture, installation, workflow, compatibility & test report
├── scripts/build.py      # Deterministic builder (cleans stale dist outputs)
└── tests/                # Schema validator, 51 offline traces & live.py (incl. 12 implicit probes)
```

Merged Pro lifecycle modules:

| Module | Loaded When | Responsibility |
| --- | --- | --- |
| `01-clarify-delivery.md` | Clarifying, stress-testing & delivery design | Frontier protocol, 6 branches, mandatory stress-test, ≥ 6 decisions, delivery subtree |
| `02-prompt-execution.md` | Choosing route, planning & recovery | Portable prompt template, 4 routes, full plan & fallback, re-stress-test on change |
| `03-verify-memory.md` | Verification & memory requests | Risk-first checks, counterexample test, evidence table, 4-layer memory consent |

---

## 13. Evaluation & Current Status

We strictly separate offline structural/state-machine checks from live model behavior:

| Check | 2.5.0 Status & Boundary |
| --- | --- |
| Skill Schema & Trigger Policy | **Passed**: `meta-prompt-lite` (157-char description, 1,903-char entry, `implicit=True`); `meta-prompt-pro` (105-char description, 1,880-char entry, `implicit=False`, 3-module reference closure) |
| Packages & Docs | **Passed**: All 3 ZIPs verified for inventory, CRC, SHA-256, extracted bytes, and deterministic rebuild; 15 Markdown docs & 19 local links validated with zero private path leaks |
| Offline State Machine (`trace.py`) | **51 / 51 Passed** (`blocked: 31`, `delivered: 10`, `waiting: 5`, `active: 2`, `upgrade: 2`, `choice: 1`) covering open-frontier blocks, < 6 decision blocks, missing stress-test blocks, and post-change re-stress-test |
| Live Codex CLI Probes (`live.py`) | **Pending authenticated rerun**: Updated for 3 modules plus `frontier-batch`, `frontier-dep`, `quick-yes`, `pro-stress-test`, and 12 unprefixed implicit auto-trigger probes (with `mock-pptx` coexistence); non-interactive `codex exec` exited with code `1` locally, so no 2.5.0 live pass rate is claimed yet |
| Claude Code / Other Hosts | Directories and routing examples provided; multi-turn live runs pending |

### Build & Validate Locally
```sh
cd v2.5
python -m pip install -r tests/requirements.txt
python scripts/build.py
python tests/validate.py
```

---

## 14. FAQ

**Q1: What changed most between 2.0.0 and 2.5.0?**  
Higher quality standards *and* smoother pacing: decision-tree frontier batching with `➡️ Recommended` cards, Pro's three hard gates (including mandatory stress-test), 6→3 merged Pro modules, and Pro implicit triggering disabled.

**Q2: Will simple questions trigger frontier cards?**  
No. Translations, grammar fixes, quick formulas, and explicit single-step requests finish directly.

**Q3: What if 2–3 questions per round feels like too much?**  
Reply `"one question at a time"` to switch to single-question mode immediately while keeping full quality gates.

**Q4: Does replying "recommended" during clarification start execution?**  
No. It only accepts the current frontier decisions. When plan confirmation is required (always in Pro), execution still waits for explicit approval of the submitted plan.

**Q5: If I already asked for Word or PPT, will it ask again?**  
No. Known medium/format layers are skipped; only meaningful unresolved choices (like style) appear.

**Q6: Why doesn't it always auto-trigger?**  
Skill `description` matching varies across models. Check for conflicting old skills or merge the 4-line minimal router from `config/` for higher recall, or invoke explicitly on critical work.

**Q7: Does it work alongside specialized skills (PPTX, Excel, TDD, Browser)?**  
Yes. Lite handles intent alignment and delivery specs, then hands execution off to specialized skills.

**Q8: Can I export just a prompt without running the task?**  
Yes. Choose `"export prompt only"` in Pro; after confirming the export plan, only a standalone portable prompt is delivered.

**Q9: Does Meta-Prompt eliminate hallucinations?**  
No. Fact checks, stress-testing, and counterexample verification reduce avoidable mistakes and silent assumptions, but human review remains essential for high-stakes decisions.

**Q10: Does it increase token usage?**  
Lite cuts wasted rounds via frontier batching; Pro spends extra upfront turns on stress-testing to prevent larger downstream rework. Merging 6→3 modules also reduces Pro's repeated file-read overhead.

**Q11: Will Pro automatically save my personal preferences?**  
No. Long-term memory always requires separate explicit authorization specifying content, destination, and scope.

**Q12: How do I disable it for one turn or roll back?**  
Say `"skip Meta-Prompt this time"`. When upgrading from 2.0.0, remove the old `meta-prompt-pro/references/` folder before copying 2.5.0.

---

## 15. Limitations & Compatibility

- Does not supply models, API credits, or replace host permissions, sandboxes, and approval controls.
- Skills are soft behavioral guidance, not hard programmatic gates across all hosts.
- Host support varies for `openai.yaml` (`allow_implicit_invocation`), relative file reads, read-only subagents, and persistent memory.
- While 51/51 offline traces pass, live multi-turn behavior and implicit auto-trigger recall/precision still require ongoing host-specific benchmarking.

---

## 16. Roadmap

- [x] Dual-edition Lite / Pro architecture with shared core and deterministic build.
- [x] Bounded decision-tree frontier batching with `❓ Qn` / `➡️ Recommended` cards.
- [x] Pro three hard gates (6 branches + mandatory stress-test + ≥ 6 independent decisions).
- [x] Pro 6→3 module consolidation and implicit auto-trigger cleanup.
- [x] 51 offline state-machine traces and 12 unprefixed implicit-trigger probes.
- [ ] Run and publish live 2.5.0 dialogue & 12 implicit-probe results on Codex and Claude Code.
- [ ] Tune Lite's `description` against real-world conversational blind-test misses.
- [ ] Build multi-turn end-to-end A/B benchmarks measuring rework rate, turns, and token cost.

---

## 17. Acknowledgments, Legacy & Contributing

- **Acknowledgments**: The decision-tree dependency ordering, frontier batching, and default-recommendation card pattern in 2.5.0 were inspired by the `grill-me` (`grilling`) design-tree interview workflow, rewritten and integrated with Meta-Prompt's strict quality gates, delivery subtree, stress-testing, and counterexample verification.
- **Legacy Archive**: The earlier 22-chapter monolithic V2.1 master prompt is archived in [legacy/v2.1-master/README.md](legacy/v2.1-master/README.md) for historical reference (do not install alongside 2.5.0).
- **Feedback**: Open a [GitHub Issue](https://github.com/75032511/Meta-Prompt/issues) with your host, model, invocation mode, expected behavior, and observed output (please remove API keys, accounts, and private files first).

[Changelog (ZH)](v2.5/CHANGELOG.md) · [Agent Skills Spec](https://agentskills.io/specification) · [Codex Skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code Skills](https://code.claude.com/docs/en/skills)

Released under the [MIT License](LICENSE).

---

## 18. Vision

The real payoff of prompt engineering isn't turning everyone into a prompt-syntax expert—it's making human-AI collaboration accurate, low-friction, and backed by verified outcomes.

Leave intent, trade-offs, and key approvals to humans. Shift elicitation, stress-testing, output design, and verification onto AI.

**Less Prompting, More Intelligence.**

</details>
