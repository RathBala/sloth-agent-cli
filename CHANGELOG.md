# Changelog

## Unreleased

- Show a notice when `assign --apply` returns a completed operation's saved receipt. Use a fresh `--operation-key` to deliberately apply the same file again, and reuse that key for retries.

## 0.35.1 - 2026-11-15

- Resume completed assignment operations by reading their saved results after submission. Repeating an unchanged command keeps its idempotency key and does not duplicate the write.

## 0.35.0

- Remove the investments command, holdings and trade data, and holdings sharing.
- Preserve existing investment accounts as manually updated totals, separate from savings.
- Keep their goal links and planned contributions, without assumed investment returns.
- Requires the matching investment-retirement backend release.

## 0.34.0 - 2026-10-25

- Add household goal create, convert, update and delete commands with saved split snapshots, personal caps, private funding and revision checks.
- Add sequential contribution routing using existing account schedules and goal priority, with actual forecast previews before applying.
- Accept valid two-decimal amounts such as 1232.63 through the canonical monetary validator.

## 0.33.1 - 2026-10-25

- Clarify that `ask-partner` returns an answer page for the recipient. Copy the returned message into WhatsApp; the command does not send it.
- Add sender instructions on stderr while preserving JSON-only command results on stdout.

## 0.33.0 - 2026-10-25

- Add private property and mortgage reads, current tracked net worth and saved-scenario monthly wealth forecasts.
- Add PDF/image extraction, editable document review, live validation previews and atomic save with conflict/retry protection.
- Add property and mortgage save/remove commands, including linked-mortgage removal consequences and command-specific help.

## 0.32.0 - 2026-10-10

- Add read-only `budget audit` for the current Balance audit comparison and
  paginated recorded checkpoints. Scope is required; `--period` filters history
  while Now always describes the current period. Missing amounts and source bank
  timestamps remain null. Requires the paired backend and Firestore indexes.

## 0.31.0 - 2026-10-04

- Add read-only `budget history` for available target metadata, period dates
  and paginated recorded before/after saves. Older history is not backfilled.
  Requires the matching backend deployment.
## 0.30.0 - 2026-10-02

- Add `budget reset to-assign` and `budget reset assigned` for personal and joint
  current-period budgets. Read-only previews show the affected balances; writes
  require the matching preview fingerprint and reject changed budget state.
  Plans, snapshots, transaction categories, bank balances, and reserves stay intact.
  Requires the paired Agent API deployment before use.

## 0.29.1 - 2026-09-22

- Use the canonical multi-account Goal API without temporary release negotiation.

## 0.29.0 - 2026-09-22

- Fund Goals automatically from several personal accounts using repeated `--account-ref` flags.
- Set fixed account shares with `--funding-input FILE`; target changes validate the matching split.
- Report current allocations and progress separately from forecast allocations using the shared server contract.

## 0.28.0

- Read budget-based Cashflow with `budget cashflow --scope personal|joint`, including account shortfalls, freshness and estimate limitations.
- Read temporary budgets with `goal-budgets` and filter their lifetime spending with `transactions --goal-budget-ref`.
- Assign personal or joint spending to a temporary budget using the existing assignment command.

## 0.27.1

- Finish the email-only Rules response contract and remove the temporary rollout reader.

## 0.27.0

- Describe Transaction Rules as email reminders and accept the email-only API response during the dashboard feed retirement.

## 0.26.0

- Assign Pay income to a personal or joint budget period through the existing assignment input.
- Preserve the selected period in transaction reads and expose funding consequences in assignment results.
- Support atomic source corrections, clearing, and account moves through the assignment API.

## 0.25.0

- Preview and apply Auto-fill, Manual-fill with category overrides, and Fund-ahead.
- Require the reviewed preview fingerprint for funding writes and reject stale previews.
- Share validated funding contracts with the server and test complete funding commands in the packed CLI.

## 0.24.0 - 2026-09-06

- Preserve optional normalized `counterpartyName` and `transactionReference`
  metadata in booked and pending transaction output while rejecting raw
  provider debtor, creditor, and remittance fields.
- Read the CLI version from `package.json`, so release preparation has one
  authoritative version field.

## 0.23.0 - 2026-08-30

- Allow connected accounts to set a private Sloth name with `--account-name`
  or restore the bank-provided label with `--use-provider-name`.
- Keep manual-account naming requirements and dry-run previews unchanged.

## 0.22.2 - 2026-08-30

- Accept and explain the safe `checkpoint_failed` transaction refresh reason
  while continuing to return cached booked transactions.

## 0.22.1 - 2026-08-30

- Accept and explain the safe transaction refresh reason `quota_exceeded` while
  continuing to return cached booked transactions.

## 0.22.0 - 2026-08-29

- Add read-only `partner status` output for the current settlement balance and
  paginated recorded partner payments.
- Add opt-in `transactions --include-pending` output from the latest complete
  observation in the command's normal refresh flow, with explicit availability
  and non-writable pending rows.
- Strictly validate both new response contracts and cover their nested help in
  packed-binary and release-preflight checks.
- Accept the existing completed-refresh `checkpointId` while continuing to
  reject it from non-completed refresh states.

## 0.21.1 - 2026-08-29

- Clarify in portfolio, current budget status, and transaction help that a
  completed eligible refresh updates the configured Budget balance audit.
- Explain that a same-day cached read reuses fresh bank data without adding
  another audit checkpoint.

## 0.21.0 - 2026-08-28

- Add `scenarios` commands to list, create, update, activate, and delete the
  month-anchored choices used by Goal forecasts.
- Preview every scenario change against Sloth's canonical planner with zero
  writes; `--apply` remains the explicit write boundary.
- Create the common No/Yes choice directly, support recurring and one-off
  account contributions, and return the recalculated Goal roadmap.

## 0.20.0 - 2026-08-27

- Add `portfolio` views for personal, partner-shared, and combined household
  savings and investments.
- Add account-level partner visibility updates for private, balance-only, and
  balance-and-holdings sharing.
- Keep portfolio results strict, machine-readable, and explicit about refresh
  status and excluded currencies.

## 0.19.0 - 2026-08-26

- Make every Goal use one explicit personal Goal-funding account and expose
  the calculated `forecastMonthKey`, effective priority, account details, and
  `forecastBasis` in Goal results.
- Make `goals create` preview against Sloth's active scenario on the server;
  preview performs no writes and `--apply` remains the write boundary.
- Add `--account-ref` and `--priority` to Goal creation, allow account
  reassignment during Goal updates, and rename account eligibility to
  `isGoalFundingAccount` / `--goal-funding-account`.
- Surface corrective API error codes without adding affordability judgments or
  desired-date comparisons to the CLI.

## 0.18.1 - 2026-08-25

- Require the deployed historical-activity response for `budget status` and
  remove the temporary validator for the retired current-only response.
- Report every PATH-resolved `sloth-agent` installation during release
  preflight, so Homebrew and Node-version-manager copies cannot silently drift.

## 0.18.0 - 2026-08-25

- Add optional `--period YYYY-MM` to `budget status` for current and historical
  Sloth budget periods.
- Replace signed spending-only status with clear money-in, money-out, and net
  activity for Income, Transfer, None, ordinary, custom, and uncategorized
  transactions.
- Accept the old current-status response temporarily during the coordinated
  backend rollout; historical responses use the new strict contract.
- Add a release preflight that compares local, packed, globally installed, and
  npm-registry versions and checks every nested help route.

## 0.17.0 - 2026-08-25

- Run applied transaction-assignment batches through resumable server
  operations while keeping the existing `assign --input ... --apply` command
  and terminal `succeeded`/`failed` JSON output unchanged.
- Retry transient submission and status requests with a deterministic
  request key, so re-running an interrupted command resumes the same operation.
- Strictly validate operation progress, expiry, counts, and ordered terminal
  item receipts before printing an assignment result.

## 0.16.0 - 2026-08-21

- Add receipt image extraction plus read, preview-by-default attach, and remove
  commands for reviewed receipt items.
- Keep receipt images and extraction drafts transient; only reviewed JSON is
  sent to the confirmed evidence endpoint.
- Keep reviewed receipt rows simple: `id`, `label`, and a signed amount, with
  discounts represented as negative rows.
- Match notification-rule writes to the Agent API by sending only the optional
  email choice while keeping in-app delivery server-owned and always enabled.
- Accept computed renewal reminder dates and nullable rule timestamps in rule
  responses, and accept a null extracted date when a PDF contains no usable
  renewal date.
- Send contract PDFs with the required filename and content fields, and align
  the local 6 MB limit with the API's encoded-content limit.

## 0.15.0 - 2026-08-21

- Add `rules` commands to list, read, preview, apply, and delete notification
  rules anchored to existing transaction references.
- Add optional one-time PDF renewal-date extraction. Preview mode keeps the
  file local; apply mode sends it for extraction and the service discards it
  without storing the contract.
- Keep recurring predictions and transaction creation outside the Rules
  contract.
- Remove the legacy transaction `--account-id` filter and stop exposing
  internal account and connection locator fields in transaction responses.
  Use the opaque `accountRef` returned by `sloth-agent accounts`.

## 0.14.1 - 2026-08-21

- Make every parent help page list its nested commands, and give
  `line-items --help` its own group page instead of generic top-level usage.

## 0.14.0 - 2026-08-20

- Add `transactions --account-ref REF` using the opaque reference returned by
  `sloth-agent accounts`, while retaining `--account-id` for compatibility.
- Require every transaction result to include its matching `accountRef`.

## 0.13.0 - 2026-08-19

- Let `assign` share or unshare an owned booked personal transaction, update
  its ratio and exclusive amounts in pence, and combine sharing with category
  assignment in one atomic item.
- Add `transactions --shared[=true|false]` and strict validation for persisted
  sharing results, including the resulting joint-budget contribution.
- Keep preview local and credential-free while printing the exact payload that
  apply mode will send.

## 0.12.0 - 2026-08-16

- Add read-only `budget status` for current-period assigned, spent, and
  available category amounts, including refresh and unallocated-activity
  signals for safer automated budget review.

## 0.11.0 - 2026-08-16

- Add preview-by-default `budget move` for atomically moving current assigned
  money between categories or To Assign without changing planned budgets.
- Accept human-readable currency amounts at the CLI boundary, send integer
  pence to the Agent API, and validate the returned affected balances.

## 0.10.0 - 2026-08-15

- Require every goal create to specify a positive target amount and Keep or
  Spend type, matching the breaking Agent Goals API v1 contract.
- Expose `goalType` and nullable `spentAt`, allow active goal type changes, and
  remove obsolete `isAchieved` and target-amount clearing assumptions.
- Add preview-by-default `goals mark-spent` and `goals restore` actions that
  send the canonical `isSpent` lifecycle update only with `--apply`.

## 0.9.1 - 2026-08-15

- Clarify how personal and joint category assignments appear in transaction
  results and how assignment scope affects uncategorised filters.
- Document complete category and line-item assignments, including the
  category-specific `Other` fallback when no more specific line item fits.
- Extend command-help and clean-installed package checks for the categorisation
  workflow.

## 0.9.0 - 2026-08-12

- Manage owned manual balance and manual transaction accounts through partial
  account updates, including metadata, ownership, balance-only settings, and
  goal-savings membership where supported.
- Preview or apply idempotent manual account archival while retaining the
  underlying account, transaction, import, balance, and categorisation records.
- Keep account writes local-only by default and require `--apply` before any
  authenticated PATCH or DELETE request is sent.

## 0.8.0 - 2026-08-12

- Read each goal's one-based priority and move one goal to a new position with
  automatic shifting of the intervening goals.

## 0.7.0 - 2026-08-09

- Read personal or joint budget periods with categories, line items, funding,
  and planned amounts.
- Preview or apply planned line-item updates that overwrite the selected period
  and all explicit future plans.

## 0.6.0 - 2026-08-08

- Expose goal-savings membership on account inventory rows and preview or apply
  owner-authorized changes through opaque account references.
- Read cache-only linked investment portfolios with provider-native holdings,
  quantities, valuations, currencies, and freshness metadata.
- Keep strict response validation, JSON-only stdout, command-specific help,
  and clean-install package coverage synchronized with Agent API v1.

## 0.5.0 - 2026-08-07

- Create and rename custom categories, with existing icon and category type
  validation and preview-only writes unless `--apply` is supplied.
- Create and rename personal or joint budget line items while preserving
  historical snapshots and future plan amounts.
- Filter transactions directly by `--line-item-id`, including paired
  `--category-id` matching for split assignments.
- Strictly validate category and line-item mutation responses and extend
  command-specific and packed-binary help coverage.

## 0.4.0 - 2026-08-01

- Document that new Sloth Money personal access tokens are view-only by
  default, and identify the CLI operations that require explicit write access.
- Add the read-only `sloth-agent accounts` command with strict runtime
  validation for opaque references, ownership, native balances, sources, and
  freshness metadata.
- Prepare 0.4.0 by removing the obsolete `joint-budget-settings` command. Shared
  personal transactions now enter the joint budget through their assignment.
- Verify each trusted npm release from a fresh temporary directory so the
  registry smoke test cannot resolve a repository-local CLI executable.

## 0.3.1 - 2026-07-31

- Coordinate transaction reads with the Sloth Budget daily refresh process.
- Wait up to 45 seconds for fresh persisted data, then return readable cached
  transactions with structured refresh status when work continues or fails.
- Validate the additive transaction refresh response contract.

## 0.3.0 - 2026-07-30

- Add command-specific help for every command and auth subcommand, including
  required inputs, option constraints, output, examples, and write safety.
- Explain that categories are parents and line items are scoped children, and
  that line-item labels may repeat across categories.
- Clarify local native credential storage and environment-only authentication
  for containers, CI, and other headless systems.
- Read and preview or apply the linked joint-budget shared-transaction setting.
- Filter transactions by personal or joint assignment scope.
- Categorise shared personal-account contributions against the joint catalogue
  with `assignmentScope: "joint"`.
- Validate the nested `jointBudgetContribution` response contract.
- Add goal listing, creation, partial updates, and deletion through the Agent
  API, with goal document ID validation and typed response validation.
- Keep goal writes in preview mode unless `--apply` is provided, including
  explicit amount and month clearing.
- Explain that active shared goal target amounts remain app-managed so balance
  allocations can be recalculated safely.

## 0.2.0 - 2026-07-23

- Add `auth login`, `auth status`, and `auth logout`.
- Store PATs in native OS credential storage, separated by API origin.
- Keep `SLOTH_AGENT_TOKEN` as the highest-precedence option for CI and
  headless systems.
- Validate imported PATs before saving and report live authentication status
  without exposing credentials.

## 0.1.0 - 2026-07-18

- Publish the first installable Sloth Agent CLI.
- Read categories and filtered transactions from the Agent API.
- Preview or apply transaction assignments.
- Create partner clarification links.
- Validate commands, payloads, API responses, and production URL safety.
