# Cognigy Repository Toolkit

This repository exports Cognigy project assets into dedicated folders and provides upload scripts that always create a Cognigy Snapshot backup before changing anything remotely.

## Folder layout

- `project_metadata/` project-level metadata.
- `ai_agents/` AI Agent JSON exports.
- `ai_agent_jobs/` AI Agent job and tool definitions exported per AI Agent.
- `flows/` Flow JSON exports.
- `flow_charts/` raw Flow chart exports.
- `intents/` exported Intents grouped by Flow.
- `example_sentences/` exported example sentences grouped by Flow and Intent.
- `endpoints/` Endpoint JSON exports.
- `lexicons/` Lexicon JSON exports plus entries.
- `packages/` per-resource Cognigy package ZIP exports for AI Agents, Flows, Endpoints, and Lexicons.
- `snapshots/` automatic backups downloaded before every upload.

## Setup

1. Create a virtual environment if you want one:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Fill in [`.env`](/Users/yosikatzir/devtop/dev/cognigy/.env) with your Cognigy URL, API key, and Project ID.

## Download everything

```bash
python3 scripts/download_all.py
```

If you only want JSON and do not want package ZIP exports:

```bash
python3 scripts/download_all.py --skip-packages
```

## Create a backup snapshot only

```bash
python3 scripts/backup_snapshot.py --label before-manual-change
```

## Restore a snapshot from `snapshots/`

This is destructive: Cognigy restores the uploaded Snapshot over the current project resources.

If you have the downloaded snapshot ZIP:

```bash
python3 scripts/restore_snapshot.py snapshots/<snapshot-file>.zip
```

If you want to point at the sibling metadata JSON instead:

```bash
python3 scripts/restore_snapshot.py snapshots/<snapshot-file>.json
```

By default the script creates and downloads a fresh pre-restore backup first. If you explicitly want to skip that:

```bash
python3 scripts/restore_snapshot.py snapshots/<snapshot-file>.zip --skip-backup
```

## Upload resources

All upload commands create and download a Snapshot into `snapshots/` first.

Upload a JSON resource:

```bash
python3 scripts/upload_resource_json.py ai_agent ai_agents/<file>.json
python3 scripts/upload_resource_json.py flow flows/<file>.json
python3 scripts/upload_resource_json.py endpoint endpoints/<file>.json
python3 scripts/upload_resource_json.py lexicon lexicons/<file>.json
```

Upload a single Intent file:

```bash
python3 scripts/upload_intent_file.py intents/<flow>/<file>.json
```

Upload example sentences for an Intent:

```bash
python3 scripts/upload_example_sentences.py example_sentences/<flow>/<file>.json
```

Import Intents from CSV:

```bash
python3 scripts/upload_intents_csv.py <flow-id> ./intents.csv --locale-id <locale-id>
```

Upload a Cognigy package ZIP:

```bash
python3 scripts/upload_package.py packages/flows/<file>.zip
```

To upload the package without calling the merge endpoint:

```bash
python3 scripts/upload_package.py packages/flows/<file>.zip --no-merge
```

## Create the banking demo Flow and bot

```bash
python3 scripts/create_banking_call_center_demo.py
```

This creates or updates the AI Agent named `Leumi Banking Call Center Bot` and creates a new Flow based on the deterministic banking call-center requirements.

## Create the fake API banking Flow and bot

```bash
python3 scripts/create_fake_api_banking_flow.py
```

This creates a new Flow and AI Agent for the fake banking API integration. The script takes a Cognigy Snapshot backup first, then builds a Flow that:

- looks up customers from the fake banking API using the provided customer ID
- verifies multi-account customers before account selection
- isolates a single account before servicing
- restricts servicing to products that exist on the selected account
- verifies single-account customers only when they first request a product action or information
- preserves the customer’s first request so the AI Agent can continue from it after identification or verification
- supports locale-style preferred languages such as `he-IL`, `en-US`, `ar-IL`, and `ru-RU`
- supports product transaction-history requests based on the latest 20 transactions per product
- adds customer-profile service actions such as phone-number updates alongside banking actions such as transfers and credit-limit changes
- supports owned-account money movement such as checking-to-savings, savings-to-checking, and one owned account to another
- supports deterministic demo mortgage advance payments funded from owned checking or savings products
- adds richer product operations such as checking account details, savings plan details, mortgage payment breakdowns, investment performance summaries, credit-card rewards details, and FX wire capability lookups

The script uses these default fake API values unless you override them in [`.env.example`](/Users/yosikatzir/devtop/dev/cognigy/.env.example) or [`.env`](/Users/yosikatzir/devtop/dev/cognigy/.env):

- `FAKE_BANKING_API_BASE_URL=https://wrbat1bp9b.execute-api.us-east-1.amazonaws.com/prod`
- `FAKE_BANKING_API_KEY=<your key>`
- `COGNIGY_EXPORT_PACKAGES_AFTER_BUILD=false`

By default the builder refreshes local JSON exports after it creates the Flow and AI Agent, but it skips package ZIP downloads because those can take much longer. Set `COGNIGY_EXPORT_PACKAGES_AFTER_BUILD=true` if you also want ZIP packages immediately after the build.

## Create the simplified fake API banking Flow and bot

```bash
python3 scripts/create_simple_fake_api_banking_flow.py
```

This creates a simpler Hebrew-first version of the fake API banking flow. The simplified flow:

- asks for the 9-digit customer ID in Hebrew when it is missing
- verifies that the customer exists in the fake API
- verifies the customer deterministically against the personal passkey
- lets authenticated customers with multiple accounts choose the active account
- hands off to a single lightweight AI job after one account is isolated
- uses one general information tool for balances, summaries, available products, and recent transactions on the active account

This script is intentionally read-only after authentication. It does not include the larger action tree from `create_fake_api_banking_flow.py`.

## Create the AI-first simplified fake API banking Flow and bot

```bash
python3 scripts/create_ai_first_simple_fake_api_banking_flow.py
```

This creates a separate AI-first variant of the simplified fake API banking flow. The AI-first flow:

- starts with an intake AI agent in Hebrew
- lets the agent understand and store the requested banking service first
- then verifies the customer deterministically with customer ID and passkey
- asks the customer to choose an account if more than one account is linked
- resumes the original request automatically after one account is isolated
- uses a lightweight authenticated AI service layer plus one general information tool for the active account

## Create the minimal-retrieval fake API banking Flow and bot

```bash
python3 scripts/create_minimal_retrieval_fake_api_banking_flow.py
```

This creates another AI-first variant that minimizes the data kept in context at each step. The minimal-retrieval flow:

- starts with an intake AI agent and defaults to Hebrew before the customer is identified
- retrieves only a minimal customer profile first: name, preferred language, phone number, email, and passkey
- switches the agent to the customer's preferred language immediately after the customer profile is resolved
- retrieves only account identifiers after the passkey is confirmed
- asks the customer to choose an account only when more than one account exists
- retrieves only the owned product list after a single account is isolated
- fetches product-specific data only when the customer asks for a service on a product they own
- keeps the original request so the service AI can resume it after verification and account isolation

## Create the tool-driven identity fake API banking Flow and bot

```bash
python3 scripts/create_tool_driven_identity_fake_api_banking_flow.py
```

This creates another AI-first variant where identity and isolation are exposed as tools instead of being hard-routed in the Flow. The tool-driven identity flow:

- uses one main AI job for the conversation
- exposes customer lookup, passkey confirmation, and account isolation as separate AI-callable tools
- keeps the initial customer profile minimal and switches to the customer's preferred language once the profile is resolved
- lets the AI decide when to call the identity tools and when to ask the customer for missing data
- loads account numbers only after passkey verification
- loads the owned product list only after one account is isolated
- keeps exact product summaries and transactions behind a separate minimal account-service tool

## Create the barebones verification fake API Flow and bot

```bash
python3 scripts/create_barebones_verification_fake_api_banking_flow.py
```

This creates a stripped-down verification-only flow. The barebones flow:

- uses one AI job only
- exposes exactly two tools: customer lookup and passkey confirmation
- lets the AI ask for and validate a 9-digit customer ID before it calls the lookup tool
- makes the AI ask for the passkey only after the customer profile is found
- confirms the passkey against the value returned from the API
- stops at successful verification and tells the customer that we can continue

## Notes

- Package exports are the safest way to move full Flow structures because Cognigy Packages include Flow dependencies such as Nodes and Intents.
- AI Agent jobs are exported into `ai_agent_jobs/`, but Cognigy’s public API currently documents a read endpoint for jobs and not a separate write endpoint. Restore them through the corresponding AI Agent package in `packages/ai_agents/`.
- Raw `flow_charts/` JSON is exported for inspection and versioning, but the full-fidelity restore path for charts is the package workflow.
- Package merges can still require Cognigy-side conflict handling depending on the target environment and existing resources.
