# Cognigy Flow Design: Hebrew Mock Banking Demo

This flow is intentionally built from scratch and is self-contained. The uploaded Cognigy implementation is a visual multi-node Flow, with separate Code, If, Say, Question, Go To, and handler nodes for the main customer journey.

## Uploaded Full Flow

- Flow: `Hebrew Mock Banking Demo - Full Flow`
- Flow ID: `6a1327fbcebee1630c5901cf`
- Endpoint: `Hebrew_Banking_Demo_Full_Flow`
- Webchat URL: `https://webchat-trial.cognigy.ai/v3/0530b33a042064ac7da4094a2ba9eeb72f95342c59395276f19d4b290a756e1c`
- Chart size: `118` nodes.

## Runtime Contract

- Full-flow uploader: `upload_full_flow_to_cognigy.py`
- Mock data source: `mock-bank-data.json`, generated from `/Users/yosikatzir/Downloads/locals.tf`
- All mock-bank data is embedded into the Cognigy Flow initialization Code node.
- No external APIs are called.
- All session changes are stored under `context.bankDemo`.

## Visual Node Layout

1. Start
2. Code Node: `Initialize Mock Data`
3. Code Node: `Normalize Input`
4. If Node: `If Reset Requested`
5. Code/Say Nodes: `Reset Handler`, `Reset Message`
6. If Node: `If Already Authenticated`
7. Code Node: `Capture Initial Request`
8. Question Node: `Ask Customer ID`
9. Code/If Nodes: `Validate Customer ID`, `If Customer Found`
10. Question Node: `Ask Personal Passkey`
11. Code/If Nodes: `Verify Passkey`, `If Verified`, `If Locked`
12. Code/Say Nodes: `Load Accounts And Decide Next Step`, `Greeting And Next Prompt`
13. Question/Code/If Nodes: `Account Selection`, `Resolve Account Selection`, `If Account Selection Valid`
14. Code Node: `Action Router`
15. Code/Say Nodes: `Transaction Search Handler`, `Transaction Results`
16. Code/Say Nodes: `Static Product Info Handler`, `Static Info Result`
17. Code/Question/If Nodes: `Transfer Payment Handler`, clarification, source selection, confirmation, and simulated execution
18. Code/Question/If Nodes: `Service Action Handler`, phone, card-limit, savings-contribution, profile, confirmation
19. Code/Say Nodes: `Fallback Help Handler`, `Fallback Help`

## Logical Flow Branches

- Initialize mock data: `initializeMockData(context)`
- Normalize input: `getUserUtterance(input)`, `normalizeHebrewText(text)`, `detectChannel(input)`
- Capture initial request: stores `context.bankDemo.pendingInitialUtterance`
- Ask for customer ID: `stage = wait_customer_id`
- Validate customer ID: `findCustomer(customerId)`
- Ask for passkey: `stage = wait_passkey`
- Verify passkey: `verifyPasskey(customerId, passkey)` with 3 attempts
- Load customer accounts: `getCustomerAccounts(customerId)`
- Resolve pending action: `beginAuthenticatedAction(context, utterance)`
- Account selection: `resolveAccountSelection(...)`
- Product selection: embedded in product/action handlers
- Action router: `detectIntent(text)`
- Transaction handler: `searchTransactions(...)`, `formatTransactionList(...)`
- Static info handler: `getStaticProductInfo(...)`, `formatProductInfo(...)`
- Transfer/payment handler: `parseTransferIntent(...)`, `validateTransfer(...)`, `simulateTransfer(...)`
- Service handler: `updatePhoneNumber(...)`, `changeCreditLimit(...)`, `changeSavingsContribution(...)`
- Confirmation handler: `handleConfirmation(...)`
- Fallback/help handler: `showHelp()`
- Reset handler: phrases `התחל מחדש`, `איפוס`, `לקוח אחר`, `change customer`

## Cognigy Build Steps

1. Run `python3 hebrew-banking-demo/upload_full_flow_to_cognigy.py`.
2. The script creates a Cognigy snapshot backup before uploading.
3. It creates the Flow, then appends each node into the visual chart using Cognigy chart APIs.
4. It creates a Webchat endpoint wired to the new Flow reference ID.
5. It writes the resulting Flow and endpoint metadata to `full-flow-upload-result.json`.
6. Use the generated Webchat URL for text testing and connect voice/telephony endpoints to the same Flow for voice testing.

## Security Notes

- The passkey is used only for comparison and is never printed in runtime messages or links.
- Deep links include only customer ID, account ID and product type.
- All money movement and service changes are session-only demo mutations under `context.bankDemo.data` and `context.bankDemo.simulatedChanges`.
