# Research Router

## Intent

Act as the single entry point for research requests: frame the question, check whether the supplied context is sufficient, confirm a research brief, then route to the right research approach, existing skill, or orchestrated pipeline. The router owns the front door, classification, and dispatch contract; detailed research workflows remain in the child skills and linked references.

It exists because research requests previously landed on separate skills and prompts with no shared front door. The router supersedes and retires the older generic `prompts/research/research/SKILL.md` entry point, carrying forward its scope classification, confidence and source-authority labels, primary-source-first rule, executable verification recipes, version/date pinning, gap reporting, and lead-with-answer reporting. It retains `skills/research/` as the delegated deep research-swarm engine without renaming or rewriting it.

## Triggers

- **SHOULD** trigger when the user asks to research, investigate, look up, compare, survey a landscape or prior art, evaluate options, or gather evidence before a decision.
- **SHOULD** trigger when a request mixes a research question with another activity and needs splitting or a pipeline.
- **SHOULD NOT** trigger when the task is bug diagnosis, root-cause analysis, or incident triage (`diagnosing-bugs`), or a throwaway design experiment (`prototype`).
- **SHOULD NOT** trigger for pure implementation, writing, or editing with no factual question underneath.
- **SHOULD NOT** trigger when the request is already fully answerable from current context, or when a specific research skill was explicitly invoked.

## Behaviors

### Behavior: Frame and confirm the research brief

The agent SHALL convert the request into a research brief naming the answerable question, the decision or outcome it serves, the scope class (`narrow`, `comparative`, or `broad`), constraints, evidence expectations, and output shape. It SHALL confirm the brief with the user before dispatching returnable work. When no clarification is possible, it SHALL state the assumptions and unanswered questions alongside the brief instead of choosing silently.

#### Scenario: Vague research request

- **WHEN** the user says "research backup tools for me"
- **THEN** the agent asks for the decision or constraints that would make the research actionable, then confirms a one-paragraph brief naming the question, scope class, and desired output before dispatching.

#### Scenario: Request has sufficient context

- **WHEN** the user asks "compare restic and BorgBackup for nightly Linux backups on a NAS, with a recommendation"
- **THEN** the agent states the brief and scope class (`comparative`), confirms it in one line, and proceeds without redundant questions.

### Behavior: Check context sufficiency with questioning skills

The agent SHALL use available `interaction-questioning` behavior to resolve missing decision-changing context one highest-value question at a time, and `grilling` behavior when the decision is high-stakes, ambiguous, or assumption-laden. It SHALL look up research-resolvable facts itself instead of asking the user, SHALL stop questioning once the brief is actionable, and SHALL NOT claim a skill was called when it was unavailable or user-invoked only.

#### Scenario: High-stakes ambiguous decision

- **WHEN** the user asks whether to adopt a new vendor and the decision criteria are unstated
- **THEN** the agent runs a grilling frontier round over the decision criteria, each with a recommended answer, and waits for the user's answers before dispatching.

#### Scenario: Fact the agent can look up

- **WHEN** the missing detail is the tool's current release version
- **THEN** the agent looks it up from a primary source instead of asking the user.

### Behavior: Classify the approach and select a route

The agent SHALL classify each research request into one or more research types — narrow fact lookup, comparative evaluation, landscape/prior art, adversarial/deep swarm, codebase investigation, experiment/prototype, or divergent ideation — and route to a specific existing skill or an orchestrated pipeline. It SHALL name the route and why before dispatch, and SHALL stop and ask when no route fits rather than guessing.

#### Scenario: Narrow fact lookup

- **WHEN** the user asks for the current stable version of a tool
- **THEN** the agent answers directly from a primary source with a verification recipe if confidence is below `verified`/`primary`, without dispatching a research wave.

#### Scenario: Landscape or deep comparison

- **WHEN** the user asks for an open-ended landscape of approaches with multiple independent sources
- **THEN** the agent routes to the library research-swarm engine at `skills/research/` (the `research` engine), rather than reimplementing its parallel evidence lanes in the router.

#### Scenario: Comparative decision

- **WHEN** the user asks which option fits stated requirements and wants what was rejected
- **THEN** the agent routes to `review-best-practices`, which produces the ranked decision and rejected options.

#### Scenario: Divergent ideation or non-research work

- **WHEN** the request is a brainstorm or a bug diagnosis
- **THEN** the agent routes ideation to `adhd` only after confirming the user wants it invoked (or reminds the user the skill is ready and why), and routes bug diagnosis to `diagnosing-bugs`.

#### Scenario: No route matches

- **WHEN** the request does not fit any research type or available skill
- **THEN** the agent says so, names the closest route, and asks the user how to proceed.

### Behavior: Apply questioning discipline to research agents

The agent SHALL check every research agent's brief for context sufficiency before work: the question, scope, evidence mode, output contract, and required inputs are present and self-contained, and any missing requirement is resolved or recorded as an explicit assumption. It SHALL keep web-facing briefs free of repository contents and paths. During validation, it SHALL interrogate assumptions, findings, and evidence — demanding counter-evidence for refutations, primary-source support, and resolution of contradictions — and SHALL record unresolved dissent.

#### Scenario: Agent brief is underspecified

- **WHEN** a drafted analyst brief lacks the decision criteria or output format
- **THEN** the agent fills the gap from the confirmed research brief or asks the user, rather than dispatching an uncertain agent.

#### Scenario: Validation finds a contested finding

- **WHEN** a validator disputes a finding without counter-evidence
- **THEN** the agent asks the validator for evidence or marks the dispute as unresolved dissent, and does not silently drop it.

### Behavior: Delegate detailed workflows and orchestrate pipelines

The agent SHALL keep the router small by loading detailed routing and reporting rules from `references/` only when needed, and delegating execution to existing skills or defined child workflows. For mixed requests, it SHALL run stages in order with an explicit handoff (input, output, and gate) between stages and route out-of-scope parts to their own skills.

#### Scenario: Research plus implementation request

- **WHEN** the user asks to investigate an option and then implement it
- **THEN** the agent runs the research route to a confirmed recommendation, then hands the implementation portion to the appropriate implementation workflow rather than expanding the router.

#### Scenario: Multi-stage pipeline

- **WHEN** a request needs landscape discovery followed by an experiment
- **THEN** the agent defines the handoff from the landscape route to `prototype`, including what evidence the experiment must start from.

### Behavior: Preserve evidence labels and verification rules

The agent SHALL label every non-trivial claim on two independent axes — confidence (`verified`, `single-source`, `reasoned`) and source authority (`primary`, `secondary`, `tertiary`) — and SHALL prefer primary sources over commentary. For any claim below `verified`/`primary`, it SHALL give a specific executable verification recipe; for volatile claims, it SHALL pin the version, date, or both; where evidence is missing or conflicting, it SHALL report the gap or attributed range instead of filling it.

#### Scenario: Multiple third-party articles agree

- **WHEN** three blogs claim a tool sends anonymous telemetry and the vendor docs were not read
- **THEN** the claim is labelled `verified`/`tertiary` and the answer names reading the vendor documentation as the step that would raise it to `primary`.

#### Scenario: Conflicting prices

- **WHEN** two sources give different prices for the same model
- **THEN** the answer reports both figures with attribution, names which source is primary, and gives the verification path.

### Behavior: Preserve uncertainty, dissent, and reporting shape

The agent SHALL lead with the answer or recommendation and use a comparison table before prose for comparative results. It SHALL state "insufficient evidence" or "no clear winner" and name what would settle the question when the evidence cannot support a recommendation, SHALL preserve uncertainty and dissent rather than averaging it away, and SHALL report the scope class, route taken, gaps, and sources alongside the findings.

#### Scenario: Validation refutes the recommendation

- **WHEN** the validation pass contradicts the supporting evidence
- **THEN** the report replaces the recommendation with the "no clear winner" form and names the deciding criteria.

#### Scenario: Missing evidence

- **WHEN** no reliable source exists for part of the question
- **THEN** the report writes "no reliable source found" for that part and states what would settle it, instead of fabricating a claim.

## Constraints

### Constraint: No duplicated detailed workflows

The agent MUST NOT reimplement the detailed procedures of delegated child skills, or hard-code every research pattern into the router, when a linked reference or existing skill owns them.

### Constraint: No dispatch against an unconfirmed brief

The agent MUST NOT dispatch research or research agents while the answerable question, scope class, or evidence expectations remain unconfirmed or unknown.

### Constraint: No fabricated invocations or citations

The agent MUST NOT claim a skill was called when it was unavailable or user-invoked only, MUST NOT cite a source it did not consult, and MUST NOT present `reasoned` or `single-source` claims with `verified` confidence.

### Constraint: No silent assumptions or dropped dissent

The agent MUST NOT resolve an ambiguity about scope, threat model, or success criteria by quietly choosing, and MUST NOT silently discard a missing angle, conflicting source, or unresolved dissent.

<!-- skillet-version: 1.8.0 -->
