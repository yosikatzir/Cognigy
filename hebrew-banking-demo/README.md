# Hebrew Cognigy Banking Demo

This directory contains a complete self-contained Cognigy.AI demo for a Hebrew-speaking mock banking agent. It was generated from `/Users/yosikatzir/Downloads/locals.tf` and does not call any real banking API.

## Files

- `cognigy-code-node.js` - full JavaScript-compatible Cognigy Code node implementation with embedded mock data.
- `mock-bank-data.json` - the evaluated mock-bank dataset used by the Code node.
- `FLOW_DESIGN.md` - the recommended Cognigy flow and node layout.
- `cognigy-flow-blueprint.json` - import/build blueprint for the visual flow.
- `run-demo-tests.js` - local smoke-test runner for the main demo conversations.
- `upload_to_cognigy.py` - direct Cognigy uploader for this demo.
- `upload_full_flow_to_cognigy.py` - uploader that builds the demo as a visual Cognigy Flow with separate routing, auth, handler, question, confirmation, and fallback nodes.
- `full-flow-upload-result.json` - latest uploaded full visual Flow and endpoint details.
- `upload-result.json` - legacy single-runtime-node upload details.

## Uploaded Test Endpoint

- Flow: `Hebrew Mock Banking Demo - Full Flow`
- Flow ID: `6a1327fbcebee1630c5901cf`
- Flow reference ID: `8d901a0e-7fd3-42ab-b47e-6cbd9ea0babc`
- Endpoint: `Hebrew_Banking_Demo_Full_Flow`
- Endpoint ID: `6a1328242f0df5e8e1df820c`
- Webchat URL: `https://webchat-trial.cognigy.ai/v3/0530b33a042064ac7da4094a2ba9eeb72f95342c59395276f19d4b290a756e1c`
- Uploaded chart: `118` nodes across Code, If, Then, Else, Say, Question, Go To, Start, and End node types.
- Backup before full-flow upload: `snapshots/pre-upload-hebrew-banking-full-flow-upload-20260524T163143Z.zip`
- Legacy single-node endpoint: `https://webchat-trial.cognigy.ai/v3/beed967f9d477e8ee0c7d72a916b3c4446f85d50f4b569d5581121473c393fd7`

## Import / Build In Cognigy

The uploaded test endpoint already points to the built-out Flow. To rebuild it:

1. Ensure the `.env` file contains the Cognigy API base URL, API key, organization ID, and project ID.
2. Run `python3 hebrew-banking-demo/upload_full_flow_to_cognigy.py`.
3. The uploader creates a backup snapshot, creates a new Flow, adds the full visual node graph, creates a Webchat endpoint, and writes `full-flow-upload-result.json`.
4. In Cognigy, open `Hebrew Mock Banking Demo - Full Flow` to inspect the visual Flow. The main branches are explicit Cognigy nodes, not one monolithic runtime node.
5. Connect additional text or voice endpoints to the same Flow as needed. Voice responses avoid long URLs and summarize transaction lists.

## Test Customers

- `036255388` - Yosi Katzir - passkey `1234`
- `200000008` - Alice Levi - passkey `ALICE-4821`
- `200000016` - Ben Cohen - passkey `BEN-7719`
- `200000024` - Carla Haddad - passkey `CARLA-6195`
- `200000032` - David Mizrahi - passkey `DAVID-3084`
- `200000040` - Emma Rabinovich - passkey `EMMA-9442`

## Supported Hebrew Utterances

- `מה היתרה שלי?`
- `כמה כסף פנוי יש לי?`
- `תראה לי עסקאות עם שופרסל`
- `היה לי חיוב מבוקינג?`
- `תראה חיובים מעל 500 שקל`
- `היו לי עסקאות ב-24/05/2026?`
- `איזה עסקאות היו בכרטיס אשראי?`
- `תראה לי פעולות במט״ח בדולר`
- `היו לי עסקאות על AAPL?`
- `מה היה התשלום האחרון למשכנתא?`
- `תעביר 500 שקל מהעו״ש לחיסכון`
- `אני רוצה לשלם 2000 שקל למשכנתא`
- `שלם את כרטיס האשראי מהעו״ש`
- `תעביר 1000 שקל להשקעות`
- `תקנה לי 100 דולר מהעו״ש`
- `תמשוך 300 שקל מהחיסכון לעו״ש`
- `אני רוצה לעדכן את מספר הטלפון שלי`
- `אני רוצה להגדיל את מסגרת האשראי`
- `שנה הפקדה חודשית לחיסכון`
- `פרטים אישיים`
- `התחל מחדש`

## Demo Conversations

### Demo 1: Basic Balance

1. Customer: `מה היתרה שלי?`
2. Bot asks for ID.
3. Customer: `036255388`
4. Bot asks for passkey.
5. Customer: `1234`
6. Bot greets Yosi and returns checking and savings balances for account `410210`, including fake app links for text.

### Demo 2: Transaction Search

Use customer `036255388` and passkey `1234`, then ask `תראה לי עסקאות עם שופרסל`. The bot searches checking transactions and lists matching Shufersal activity.

### Demo 3: Credit Card Charge Search

Use customer `200000016` and passkey `BEN-7719`, then ask `היה לי חיוב מבוקינג?`. The bot searches Ben's credit-card transactions and returns Booking.com refund/charge activity.

### Demo 4: Transfer Checking To Savings

Use customer `036255388`, passkey `1234`, then ask `תעביר 500 שקל מהעו״ש לחיסכון`. The bot validates funds, asks for confirmation, and creates a `DEMO-{timestamp}` reference after `כן`.

### Demo 5: Mortgage Payment

Use customer `200000032`, passkey `DAVID-3084`, then ask `אני רוצה לשלם 2000 שקל למשכנתא`. The bot resolves David's mortgage and asks for source if needed, then confirms and simulates payment.

### Demo 6: Multi-Account Customer

Use customer `200000016`. After verification, Ben has two personal accounts, so the bot asks which account to use.

### Demo 7: Joint-Account Customer

Use customer `200000032`. The bot shows David's shared mortgage, joint household checking, joint investments, joint FX wallet, and personal savings.

### Demo 8: Change Phone Number

Ask `אני רוצה לעדכן את מספר הטלפון שלי`, authenticate, provide a number like `0501234567`, then confirm with `כן`.

### Demo 9: Credit Limit Change

Use customer `200000016`, ask `אני רוצה להגדיל את מסגרת האשראי`, provide a requested limit. Up to 20% above the current limit is approved; higher requests go to demo manual review.

### Demo 10: Unsupported Request

Ask `אני רוצה לפתוח חשבון חדש`. The bot explains the supported demo capabilities.

## Assumptions

- The Terraform file uses generated locals for transactions; these were evaluated with Terraform in a temporary directory and embedded as static JSON.
- Leading-zero customer IDs are normalized to 9 digits. The map key `036255388` is preserved even though Terraform numeric fields evaluate to `36255388`.
- Demo date parsing is anchored to `2026-05-24` because the transaction seed data is in May 2026.
- Voice detection is heuristic and checks speech/transcript/channel fields common in Cognigy endpoints.
- App links use `mock.leumi.test` and `leumi-demo://` only. They do not call real systems.
- Session-only changes are stored in Cognigy context and reset when the conversation is reset or context is cleared.

## Local Smoke Test

Run:

```bash
node hebrew-banking-demo/run-demo-tests.js
```

The test runner simulates the main demo conversations through the exported runtime without using Cognigy.
