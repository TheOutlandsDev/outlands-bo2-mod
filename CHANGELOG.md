# Changelog

## Unreleased — documentation and release-source update

- Document the BO2 K3s daily restart at 4:30 a.m. Eastern, including the
  idle-player check, verified maintenance snapshot, and Docker rollback if
  recovery fails. The timer schedule is verified. Production client join
  and scheduled K3s restart validation are pending.
- Bound optional Ollama runtime memory by disabling the llama-server prompt
  cache and allowing no swap beyond its RAM limit in both hosting templates.
  Document fallback behavior, memory observation and client acceptance gates.
- Add a bounded read-only network observer with aggregate transport, socket
  and native-log evidence. Preserve missing/reset counters and incomplete
  windows explicitly; exclude player identities, addresses, credentials and chat.
- Add an account career dashboard for the AN-94 challenge, unavailable/stale
  states and current-session pairing guidance. Prevent late refreshes from
  restoring private data after sign-out; camo equipping remains unavailable.
  Include a loopback-only synthetic browser fixture and portable DOM/data tests.
- Add private read-only challenge delivery health, durable queue/delivery ages,
  blocked-log recovery status and optional live-audit checks. Preserve unknown
  historical ages when migrating existing outboxes; never expose identities.
- Add an opt-in account-owned challenge preview with a transactional outbox,
  retained-log recovery and replay-safe account receipts. Rewards require a
  fresh browser-confirmed native session and an explicitly authorized server;
  delayed events retain their original account owner. Exercise container HTTP,
  privacy and restart persistence with synthetic principals in Linux CI.
- Add a read-only aggregate live audit that treats excluded DLC and historical
  lifecycle flags separately from current health, and uses recent chat activity
  rather than requiring an old startup marker in a bounded log tail.
- Add an isolated native challenge-event preview and a separate private worker.
  Verify native callback registration and bot exclusion independently from
  synthetic human eligibility, replay, identity and persistence checks. It is
  not enabled on live servers and does not install or equip a camo.
- Prepare original namespaced Lua/LUI menu source with executable stub-based
  focus/back/cleanup checks. Client loading, HavokScript and rendered menus
  remain unverified; no stock menu or fastfile is replaced.

- Extend the default recent-map exclusion from five to ten matches while
  retaining the weighted no-replacement deck. Document the private-catalog
  update needed on existing hosts.
- Record a private compiled-DLC candidate with all 16 multiplayer map packages
  and the native/client acceptance gates. No commercial game files enter source.
- Set stock BO2 menu integration as the player-facing target for Outlands
  equipment, camos, challenges and career views, with client acceptance gates.
- Gate DLC rotation on a private, hash-bound acceptance record backed by
  isolated native observations for every enabled mode. Missing or changed
  packages fail closed; the existing 15-map base rotation remains eligible.
- Add a source-only Outlands Dusk camo challenge-rule preview for the stock AN-94.
  Synthetic backend tests cover eligibility, deduplication and private durable
  progress; the later isolated adapter and menu-source previews remain gated,
  with no camo asset or live award included.
- Record the one-weapon, one-camo, one-challenge Armory expansion as a design
  draft with separate backend and client acceptance gates.
- Document the current DLC map asset gap and the checks needed before a map
  enters rotation. No DLC assets are distributed in the source release.
- Explain why container recreation and a native restart check are required to
  keep vanilla match limits after host restarts.

## 0.1.3 — Stable gameplay baseline

- Restore native BO2 time and score settings for all eight supported modes and
  add anonymous per-map readbacks. Wrappers take effect on the next map load.
- Document a reproducible hosting profile with native Hard combat, cooperative
  8v8 filling, rivals, valid class variety, squads, contracts and bounded chat.
  Keep humanization and both positioning experiments disabled by default.
- Add update, validation and rollback procedures; retain source-only packaging,
  private-state exclusion and the existing Windows local-play tutorial.
- Keep optional accounts, native HUDs and Armory previews behind their separate
  enablement and acceptance gates. Native player saves are not transferred.

### Included systems and experimental controls

- Add opt-in disposable native AI quality measurements and strict evidence checks for combat, objective-zone presence and navigation tuning.

- Add optional bot-only native primary diversity, bounded class exploration and
  avoidance of repeated weapon/attachment setups. Keep the native unlocked pool,
  attachment compatibility and Pick-10 allocation; independently compare full
  requested and carried variants after real respawns.

- Introduce a modular Outlands AI Director candidate with strict portable
  relaxed/mixed/competitive presets and a generated native catalog. Add opt-in
  owner-notified care-package retrieval and later-in-life charged supply-marker
  deployment. Keep native earning, interaction and reward rules. Increase bounded
  contextual dialogue opportunities and add grounded lobby/class conversation.
  These are development candidates pending isolated and player acceptance.

- Preserve native safe-owned Headquarters patrol for attackers, instead of
  keeping them at the radio. Prototype opt-in native combat tiers, bounded
  accepted-target aim filtering and short arrived guard holds. Keep native
  target/fire/navigation authority and human saves unchanged; add independent
  native receipts and separate baseline/candidate verification. Client feel
  remains a playtest gate.

- Add an opt-in observed-roster rival planner with stable fictional preferences,
  bounded seeded match tendencies, native class-pool weighting, one active
  standout specialty per eligible team and role-aware squad commitments.
  Apply valid native class choices within each spawn window, independently
  verify carried primaries on first lives and respawns, and retain bounded
  inventory diagnostics. Add native/portable decision replay and movement metrics.
  Separately gate a reachable defensive-position experiment on three maps with
  teammate spacing and expiring personal danger. Native names, combat, aim,
  pathfinding and human progression remain engine-owned; client feel is pending.

- Confirm native account mailbox consumption before sending another response.
  Retry the same one-use code with bounded age/attempts, cancel stale work on
  reconnect or map initialization, and retain native session/display guards.
  Add two-owner loopback transport tests and native dropped-packet/ACK recovery
  under concurrent Armory/career fixture traffic without logging pairing codes.

- Add encountered-ground-streak support: retain native Guardian/sentry danger
  marking, give one eligible bot per team a next-spawn EMP tactical replacement,
  and bound response timing and team throw cooldowns. Use owned real tactical
  input and native grenade confirmation, preserving unlocks, throw physics,
  equipment limits and damage. Add isolated equipment/projectile/input checks;
  real Guardian combat and lane movement remain player acceptance gates.

- Exercise the account worker's real log follower, HTTP ingress and private UDP
  mailbox together with synthetic profiles. Verify start-at-EOF, worker restart,
  absolute XP updates, one-use browser pairing, reconnect confirmation and
  two-account isolation without using live identities or game saves.
- Accept Google's optional authorization-response `iss` field only when it
  exactly matches the fixed Google issuer. Retain state, browser binding, PKCE,
  signed-token and nonce checks; reject wrong, empty or duplicate issuer fields
  before token exchange. Add callback and replay regressions.
- Fix offline account bootstrap on runtime-owned mode-700 volumes without
  adding FOWNER capability. Add a disposable configure/enroll/start/restart
  container assay to Linux CI, including overwrite refusal, private permissions,
  anonymous API refusal and fixture cleanup.
- Add a disabled-by-default personal account preview: Google authorization-code
  login with official signature verification, private browser sessions, one-use
  native linking, server-scoped read-only stat snapshots and a responsive account
  screen. Add synthetic isolation/replay/expiry/transaction tests and pinned auth
  dependencies. Real OAuth/HTTPS and player pairing remain enablement gates; no
  native save transfer or progress merge is implemented.
- Add the optional full-screen Tailscale browser portal for live aggregate match
  counts/scores, team contracts, persistent fictional AI careers and command
  guides. Isolate its offline exporter from the read-only web container; bind
  only the existing tailnet address, refuse writes, filter private player data
  and expire stale native telemetry. Add responsive mouse/touch navigation,
  fullscreen/clipboard fallbacks and backend HTTP/privacy tests.
- Fill the native Career/Contracts and Armory screens with an opaque background
  while preserving safe-area content and native fonts.
- Give the Career/Contracts and Armory HUDs an owned gameplay-input mode with
  visible action prompts, existing keyboard/controller game actions, a Melee
  exit, release-to-arm and bounded navigation repeats. Freeze gameplay while
  open, keep the player vulnerable, and restore only menu-owned control state
  on close/damage/lifecycle cleanup. Add native frozen-button/ownership assays.
- Repair Outlands command parsing for native two-byte chat prefixes across
  Career, Contracts, Operations and Armory. Normalize case/spacing and hidden
  forms, give private readiness feedback and identity-free command results, and
  use hidden `say` commands in optional key CFGs. Keep human chat/model privacy
  checks strict. Require nineteen real native all/team chat events in UI backend
  acceptance. Document direct `connect` as the canonical joining method with
  deployment details kept private; real human input/rendering remains a client gate.

- Add a 31-map multiplayer catalog and weighted installed-map decks, independent
  mode weights, recent-map protection and private restart history. Hand off the
  next native rotation through a map-scoped mailbox; retain static fallback and
  exclude unavailable DLC. Preserve private operator weights. Add an isolated
  native map-load, normal match-end and restart assay.
- Allow configurable native idle matches and bounded bot conversation with or
  without humans. Verify production filling, worker transport and native speech
  ACKs rather than direct speech fixtures. Preserve human-reply priority, context
  validation, turn limits, native stats and all shared rate limits.

- Add an opt-in native Armory base-class editor with earned item/CAC checks,
  localized native labels and complete compound-perk effects. Connect single-slot
  persistence through a separate model-independent worker thread and fixed local
  mailbox. Claim before native spawning, grant in the native custom-loadout hook,
  verify actual equipment, retain an active class across lives and cancel stale
  or superseded requests. Preserve native class DDL, unlocks, XP and streaks.
  Keep advanced attachments/wildcards/equipment in stock CAC and real client
  input/progression acceptance separate from synthetic and native bot checks.

- Add the single-slot Armory backend with trusted unlock observations, a bounded
  Pick-10 subset, attachment combinations, wildcard/slot checks, private atomic
  revisioned saves and an at-most-once next-spawn claim queue. Revalidate unlocks
  at claim time and preserve the previous slot on rejected or failed saves.
  Add portable rule tests and a disposable native class-reference spawn probe.
  The broader attachment/wildcard schema remains a backend library; the native
  editor below exposes only its separately tested base-class subset.

- Add an opt-in native Career/Contracts HUD using acknowledged personal careers
  and fresh current-team task counters. Share the guarded focus queue with chat,
  hide unavailable values, use numeric HUD counters, and bound overlay lifetime
  and cleanup. Supply optional F6-F9 bindings without executing them on install.
  Add disposable native presenter/allocation/cleanup probes; real Windows/Linux
  rendering and input remain separate client acceptance gates.

- Add one offline validation command with private logs, a source-bound summary,
  timeout/failure handling and explicit pending UI/client gates. Configure both
  CI platforms to retain sanitized summaries and define graphical menu/loadout
  acceptance before those features are implemented.

- Add optional persistent Outlands milestone careers, three contribution tracks,
  a first Broken Signal commendation and focus/view chat commands. Keep native
  human progression separate and protect private state with salted identities,
  atomic writes and observation replay checks.
- Extend chat with numbered two-to-four-line exchanges, verified contract-completion
  opportunities and natural acknowledgements without repeated task nouns. Retain
  human priority, shared budgets, state expiry and bot-only native speech.
- Feature Signal Four as recurring bot characters while preserving native class
  roles and objective squads. Add synthetic persistence/dialogue tests and isolated
  native milestone-helper/bot-exclusion checks. Real-client acceptance remains
  separate from backend evidence.


- Double ambient conversation frequency with a shared six-line-per-minute cap,
  shorter answer delay and per-bot cooldown. General replies and fallbacks react
  to the previous message and fresh own-scoreboard context; human input keeps
  priority and task grounding remains independent. Own-scoreboard context now
  expires after sixty seconds without a fresh native sample.

- Slightly stagger bot response to UAVs and other air support: a bounded initial
  delay and stable per-target 80 percent participation, preserving native ignore,
  launcher, lock-on and damage rules. Add tuning and stock-selection overrides.

- Keep human joins together up to team capacity through native team menus.
  Balance teams using bot-only removals and native refill, including mid-match
  departures and full uneven lobbies; reserve spectator slots and retain FFA.
- Add isolated native departure/refill, imbalance repair and off/resume checks,
  plus count-only party capacity checks. Actual human joins remain a separate
  client acceptance step; no fake human presence is used by verification.

- Ground occasional squad/order, objective and contract banter in each selected
  bot's current native task, with short model replies and matching fallbacks.
- Keep second turns on the same team, reject changed or expired task context,
  preserve shared chat limits and add an independent task-context off switch.
- Verify typed native snapshots, zero-human refusal and the speech primitive
  separately; benchmark local model output without posting it to a game.

- Add optional coordinated native-bot objective squads and rotating team match
  contracts, with independent off switches and preserved host configuration.
- Track contract goals from real native counters, awarding match-local Outlands
  commendations without changing human XP, unlocks or saved progression.
- Extend isolated native verification with squad goal acknowledgements,
  contract completion, off-switch, unsupported-mode and restart checks.

- Add private, roster-only persistent bot careers with idempotent native-score
  snapshots, guarded cosmetic restores and independent chat/career switches.
- Enrich all fictional bot personalities with stable traits, fresh own-scoreboard
  context and bot-only familiarity confirmed by native speech acknowledgements.
- Add an isolated native-bot verification runner with match, round-restart,
  worker-restart and server-process-restart checks; no human fixture is fabricated.
- Add metadata-only owned-content inventory, DLC/mode boundaries and strict source
  rotation preflight; no commercial assets are distributed.

- Add explicit Windows `--no-password` setup and reusable join-CFG generation.
  Protected invites still require a nonempty password; conflicting modes and
  command injection are rejected. The existing launcher accepts the deliberately
  empty-password CFG without changing a player's saved identity or stats.
- Provide a reusable Windows guide covering explicit runtime paths, full-storage
  backup/hash verification, preflight, joining and progression acceptance.
- Replace dated workstation/session notes and personal progression values with
  a project acceptance matrix and repeatable methodology.
- Extend the source privacy audit to reject Windows user paths, default PC names
  and private tailnet DNS names. Keep profile storage, backups and runtime logs
  outside Git and the explicit release allowlist.

- Add 48 fictional gamertags and matching individual chat personalities.
- Add weighted bot display levels and random cosmetic prestiges, stable across
  respawns and guarded by native display limits; human progression is unchanged.
- Select coherent native class pools for rusher, assault, objective, support and
  marksman roles, with a bounded marksman count and native anti-air fallback.
- Vary native low-priority patrol timing per role while retaining the stock
  pathfinding, objective, combat and recovery brain.
- Add bounded two-line public bot conversations, human-reply priority,
  independent dialogue switches and shared cooldown/minute limits.
- Document the architecture, validation procedure and public-source boundaries
  without personal session records or private deployment details.
- Correct backup guidance to preserve the complete client storage directory,
  including native progression under storage/demonware.

These are working-source changes. The v0.1.2 tag and distributed archives remain
unchanged. New native display, movement and conversation behavior needs a human
playtest in addition to the automated and isolated engine checks.

## 0.1.2 — Development preview

- Document Windows setup/preflight, full profile backups and direct LAN joining.

This update expands native bot sessions and keeps filling active after transient
spawn failures.

- Native difficulty is now Hard, with 16 player slots and a target of 16 total
  humans plus bots, allowing 8v8 in team modes.
- The controller polls throughout the match to refill vacant connection slots.
  After three failed native adds it retries in batches with 10-, 20- and then
  at most 30-second cooldowns. Two-second polling continues during cooldown,
  and human-count or target changes reset the retry sequence. Dead players
  retain their slots and use native respawning.
- Rotation covers the 15 multiplayer maps installed for the host baseline:
  14 base maps plus Nuketown 2025. Clients need their owned files for each
  selected map; separately released DLC maps are not included.
- Eight modes have individual wrappers that reset native defaults before
  applying their settings: Team Deathmatch, Free-for-All, Kill Confirmed,
  Capture the Flag, Demolition, Domination, Headquarters and Hardpoint.
- Time and score targets are doubled from the previous baseline:

| Mode | Time limit (minutes) | Score limit |
| --- | ---: | ---: |
| Team Deathmatch (`tdm`) | 20 | 200 |
| Free-for-All (`dm`) | 20 | 60 |
| Kill Confirmed (`conf`) | 20 | 150 |
| Capture the Flag (`ctf`) | 10 | 6 |
| Demolition (`dem`) | 5 | 4 |
| Domination (`dom`) | 10 | 200 |
| Headquarters (`hq`) | 30 | 500 |
| Hardpoint (`koth`) | 20 | 500 |

Native timer and round rules remain in force. CTF overtime and Demolition
bomb/round rules can end rounds independently of these score caps. Native
movement, combat, loadout validity and earned human progression remain under
the game; this update adds no human XP or unlock writes, persistent bot learning
or bot careers. Use the [validation guide](docs/VALIDATION.md) to test the chosen
rotation and runtime.

## 0.1.1 — Development preview

This update adds automated source checks and release packaging.

- Linux regression checks cover client setup, host state, release packaging,
  chat boundaries/configuration and Bash syntax.
- Windows Server 2022 runs Windows PowerShell 5.1 parsing and synthetic client
  setup dry-run/check tests, without launching BO2.
- Packaging waits for both jobs and produces a deterministic allowlisted source
  ZIP plus `SHA256SUMS`; CI artifacts are retained for 14 days.
- A version-matching `v*` tag, or manual dispatch on an existing matching tag,
  reuses the checks before publishing a new development prerelease.
- Manual release dispatch on `main` runs all checks before creating the matching
  tag at the tested commit and publishing with GitHub's built-in token. A tag
  creation conflict fails without moving the existing tag. Existing releases
  are not overwritten and previews are not marked as latest.
- [Release instructions](docs/RELEASING.md) document versioning, checks, package
  boundaries and the remaining gameplay acceptance work.

## 0.1.0 — Initial source baseline

- Private Plutonium T6 LAN multiplayer over Tailscale, with a contained Wine
  dedicated host and optional Dockhand management.
- Native bot filling, fictional aliases, cosmetic levels, native randomized
  loadouts and optional local Ollama chat.
- Linux and Windows client setup/launch helpers, stable LAN names and private
  schema-version-1 invites.
- Source-only distribution: owned BO2 files, official runtime, model weights,
  credentials, private state and player saves remain separate.

See the [validation guide](docs/VALIDATION.md) for platform and runtime checks.
