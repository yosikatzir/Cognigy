#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
from typing import Any
import json
import sys


DEMO_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(DEMO_DIR))

from upload_to_cognigy import (  # noqa: E402
    CognigyClient,
    Config,
    config_from_env,
    create_backup,
    create_endpoint,
    likely_webchat_url,
    unique_name,
    write_upload_result,
)


FLOW_BASE_NAME = "Hebrew Mock Banking Demo - Full Flow"
ENDPOINT_BASE_NAME = "Hebrew_Banking_Demo_Full_Flow"
FLOW_DESCRIPTION = "Built out Hebrew mock banking demo with visual flow nodes."


def say_payload(text: str) -> dict[str, Any]:
    return {
        "data": "",
        "linear": False,
        "loop": False,
        "text": [text],
        "type": "text",
        "_cognigy": {},
        "_data": {"_cognigy": {}},
    }


def say_config(text: str) -> dict[str, Any]:
    return {
        "say": say_payload(text),
        "handoverOutput": "userAndAgent",
        "preventTranscript": False,
        "generativeAI_rephraseOutputMode": "userInputs",
        "generativeAI_amountOfLastUserInputs": 5,
        "generativeAI_customInputs": "",
        "generativeAI_temperature": 0.2,
    }


def question_config(prompt: str, context_key: str, regex: str = "") -> dict[str, Any]:
    return {
        "type": "text",
        "say": say_payload(prompt),
        "validationMessage": "לא בטוח שהבנתי. ננסה שוב.",
        "repromptCondition": "",
        "repromptType": "text",
        "repromptSay": say_payload("לא בטוח שהבנתי. אפשר לענות שוב?"),
        "repromptLLMProvider": "default",
        "repromptLLMPrompt": "Guide the user back to the requested value and ask again.",
        "repromptLLMStream": False,
        "repromptLLMTurns": 3,
        "repromptLLMStreamStopTokens": [".", "!", "?", "\n"],
        "repromptFlowNode": "",
        "repromptParseIntents": True,
        "repromptParseKeyphrases": True,
        "repromptAbsorbContext": "",
        "validationRepeat": True,
        "skipRepromptOnIntent": False,
        "keyphraseTag": "",
        "usePositiveOnly": "",
        "regex": regex,
        "storeInContactProfile": "",
        "profileKey": "",
        "storeDetailedResults": "",
        "storeResultInContext": True,
        "contextKey": context_key,
        "skipIfResultInContext": False,
        "onlyAcceptEscalationIntents": "",
        "parseResultOnEntry": "",
        "datepickerExplanation": "",
        "additionalValidation": "",
        "resultLocation": "",
        "maxExecutionDiff": 1,
        "preventTranscript": False,
        "escalateAnswersAction": "none",
        "escalateAnswersThreshold": 3,
        "escalateAnswersGotoTarget": "",
        "escalateAnswersExecuteTarget": "",
        "escalateAnswersGotoExecutionMode": "continue",
        "escalateAnswersInjectedText": "",
        "escalateAnswersInjectedData": "{}",
        "escalateAnswersMessage": say_payload(""),
        "escalateAnswersRepromptPrevention": True,
        "escalateAnswersHandoverText": "",
        "escalateAnswersHandoverResolveBehavior": "continueEntrypoint",
        "escalateAnswersHandoverSendResolveEvent": False,
        "escalateAnswersAllowAgentInject": True,
        "escalateAnswersRepeatHandoverMessage": False,
        "escalateAnswersHandoverCancelIntent": "",
        "escalateAnswersHandoverQuickReply": "",
        "escalateAnswersHandoverLiveAgentInboxId": "",
        "escalateAnswersHandoverChatwootInboxId": "",
        "escalateAnswersHandoverSendTranscriptAsFirstMessage": False,
        "escalateAnswersHandoverSalesforcePrechatEntities": "[]",
        "escalateAnswersHandoverSalesforcePrechatDetails": "[]",
        "escalateAnswersHandoverGenesysLanguage": "",
        "escalateAnswersHandoverGenesysSkills": "",
        "escalateAnswersHandoverGenesysPriority": "",
        "escalateAnswersHandoverGenesysCustomAttributes": {},
        "escalateAnswersHandoverEightByEightChannelId": "",
        "escalateAnswersHandoverEightByEightQueueId": "",
        "escalateAnswersHandoverEightByEightJSONProps": {
            "name": None,
            "userId": None,
            "email": None,
            "phone": None,
            "company": None,
            "caseId": None,
            "language": None,
            "additionalProperties": [{"key": "Key name", "value": "Value from Cognigy"}],
        },
        "escalateAnswersHandoverAdditionalCategoryIds": [],
        "escalateAnswersOnce": True,
        "escalateAnswersSendOnQueueEvent": False,
        "escalateAnswersSendOnActiveEvent": False,
        "escalateIntentsAction": "none",
        "escalateIntentsValidIntents": "",
        "escalateIntentsThreshold": 0.8,
        "escalateIntentsGotoTarget": "",
        "escalateIntentsExecuteTarget": "",
        "escalateIntentsGotoExecutionMode": "continue",
        "escalateIntentsInjectedText": "",
        "escalateIntentsInjectedData": "{}",
        "escalateIntentsMessage": say_payload(""),
        "escalateIntentsHandoverText": "",
        "escalateIntentsRepeatHandoverMessage": False,
        "escalateIntentsHandoverCancelIntent": "",
        "escalateIntentsHandoverQuickReply": "",
        "escalateIntentsHandoverResolveBehavior": "continueEntrypoint",
        "escalateIntentsHandoverSendResolveEvent": False,
        "escalateIntentsSendOnQueueEvent": False,
        "escalateIntentsSendOnActiveEvent": False,
        "escalateIntentsAllowAgentInject": True,
        "escalateIntentsHandoverLiveAgentInboxId": "",
        "escalateIntentsAgentAssistInitMessage": "",
        "escalateIntentsHandoverChatwootInboxId": "",
        "escalateIntentHandoverSendTranscriptAsFirstMessage": False,
        "escalateIntentsHandoverSalesforcePrechatEntities": "[]",
        "escalateIntentsHandoverSalesforcePrechatDetails": "[]",
        "escalateIntentsHandoverGenesysLanguage": "",
        "escalateIntentsHandoverGenesysSkills": [],
        "escalateIntentsHandoverGenesysPriority": "",
        "escalateIntentsHandoverGenesysCustomAttributes": {},
        "escalateIntentsHandoverEightByEightChannelId": "",
        "escalateIntentsHandoverEightByEightQueueId": "",
        "escalateIntentsHandoverEightByEightJSONProps": {
            "name": None,
            "userId": None,
            "email": None,
            "phone": None,
            "company": None,
            "caseId": None,
            "language": None,
            "additionalProperties": [{"key": "Key name", "value": "Value from Cognigy"}],
        },
        "escalateIntentsHandoverAdditionalCategoryIds": [],
        "escalateIntentsRepromptPrevention": True,
        "reconfirmationBehaviour": "none",
        "reconfirmationQuestion": "I heard you say [ANSWER]. Is that correct?",
        "reconfirmationQuestionReprompt": "I'm not sure I got that right.",
        "llmEntityExtractLLMProviderReferenceId": "default",
    }


def if_config(left: str, right: str, operand: str = "eq") -> dict[str, Any]:
    return {"condition": {"type": "rule", "condition": "", "rule": {"left": left, "operand": operand, "right": right}}}


def code_config(source: str) -> dict[str, Any]:
    return {"code": source.strip(), "hasError": False, "transpiled": ""}


def goto_config(flow_reference: str, node_reference: str) -> dict[str, Any]:
    return {
        "flowNode": {"flow": flow_reference, "node": node_reference},
        "absorbContext": False,
        "executionMode": "continue",
        "injectedText": "",
        "injectedData": "{}",
        "parseIntents": False,
        "parseKeyphrases": False,
    }


def node_payload(node_type: str, label: str, config: dict[str, Any] | None = None) -> dict[str, Any]:
    return {
        "type": node_type,
        "extension": "@cognigy/basic-nodes",
        "label": label,
        "comment": "",
        "commentColor": "",
        "isEntryPoint": False,
        "isDisabled": False,
        "config": config or {},
        "mock": {"isEnabled": False, "code": ""},
    }


COMMON_JS = r"""
const bd = context.bankDemo || {};
const DATA = bd.data || {};
const PRODUCT_LABELS = { checking: "עובר ושב", savings: "חיסכון", mortgage: "משכנתא", investments: "השקעות", credit_card: "כרטיס אשראי", foreign_currency: "מט״ח" };
const HEBREW_FIRST_NAMES = { Alice: "אליס", Ben: "בן", Carla: "קרלה", David: "דוד", Emma: "אמה", Yosi: "יוסי" };
const HEBREW_FULL_NAMES = { "Alice Levi": "אליס לוי", "Ben Cohen": "בן כהן", "Carla Haddad": "קרלה חדאד", "David Mizrahi": "דוד מזרחי", "Emma Rabinovich": "אמה רבינוביץ׳", "Yosi Katzir": "יוסי קציר" };
const ACCOUNT_NAME_HEBREW = { "Alice Main": "אליס ראשי", Salary: "משכורת", "Growth Portfolio": "תיק צמיחה", "Home Loan": "הלוואת דיור", "Shared Mortgage": "משכנתא משותפת", Household: "משק בית", "Joint Portfolio": "תיק השקעות משותף", "FX Wallet": "ארנק מט״ח", "Reserve Savings": "חיסכון רזרבה", "Travel Rewards": "כרטיס נסיעות", Main: "ראשי" };
const DESC_HE = { "Salary deposit":"הפקדת משכורת", "Supermarket purchase":"קנייה בסופר", "Electric utility payment":"תשלום חשמל", "ATM cash withdrawal":"משיכת מזומן", "Incoming bank transfer":"העברה נכנסת", "Monthly savings contribution":"הפקדה חודשית לחיסכון", "Interest accrual":"ריבית שנצברה", "Cash deposit at branch":"הפקדת מזומן בסניף", "Transfer to checking":"העברה לעובר ושב", "Bonus interest credit":"ריבית בונוס", "Scheduled mortgage payment":"תשלום משכנתא מתוכנן", "Extra principal reduction":"תשלום נוסף לקרן", "Municipal tax escrow adjustment":"התאמת נאמנות מסים", "ETF purchase":"קניית ETF", "Dividend credit":"זיכוי דיבידנד", "Equity sale":"מכירת מניה", "Portfolio management fee":"דמי ניהול תיק", "Bond coupon credit":"זיכוי קופון אג״ח", "Retail purchase":"רכישה בכרטיס", "Restaurant charge":"חיוב במסעדה", "Fuel station charge":"תדלוק", "Card payment received":"תשלום לכרטיס התקבל", "Merchant refund":"זיכוי מבית עסק", "ILS to EUR conversion":"המרה משקל לאירו", "ILS to USD conversion":"המרה משקל לדולר", "Card purchase abroad":"רכישה בחו״ל", "Incoming foreign currency wire":"העברת מט״ח נכנסת", "Cash load to ILS wallet":"טעינת שקלים לארנק" };
const CP_HE = { Employer:"מעסיק", Shufersal:"שופרסל", IEC:"חברת החשמל", "Bank ATM":"כספומט הבנק", "Internal transfer":"העברה פנימית", "Checking account":"חשבון עובר ושב", "Bank interest":"ריבית הבנק", "Branch teller":"פקיד סניף", "Bank payment":"תשלום בנקאי" };
function text(v){ return v === undefined || v === null ? "" : String(v); }
function normalize(v){ return text(v).replace(/[\u200e\u200f]/g,"").replace(/[؟]/g,"?").replace(/[،]/g,",").replace(/\u05BE/g,"-").replace(/\s+/g," ").trim(); }
function normId(v){ const d = text(v).replace(/\D/g,""); if (!d) return ""; return d.length <= 9 ? d.padStart(9,"0") : (d.match(/\d{9}/)||[""])[0]; }
function strip(v){ return normId(v).replace(/^0+/,"") || "0"; }
function findCustomer(id){ const customers = DATA.customer_details || {}; const n = normId(id); if (customers[n]) return customers[n]; const s = strip(n); return Object.keys(customers).map(k => customers[k]).find(c => strip(c.customer_id) === s) || null; }
function firstName(c){ return HEBREW_FIRST_NAMES[text(c && c.first_name)] || text(c && c.first_name) || "לקוח"; }
function fullName(c){ return HEBREW_FULL_NAMES[text(c && c.full_name)] || text(c && c.full_name) || firstName(c); }
function productLabel(p){ return PRODUCT_LABELS[p] || p || "מוצר"; }
function getAccounts(customerId){ const rels = Object.values(DATA.associated_accounts || {}).filter(r => strip(r.customer_id) === strip(customerId) && text(r.relationship_status).toUpperCase() === "ACTIVE"); return rels.map(r => Object.assign({}, (DATA.account_registry || {})[String(r.account_id)] || {}, { relationship:r, account_nickname:r.account_nickname, accountId:String(r.account_id) })).filter(a => text(a.status).toLowerCase() === "active").sort((a,b) => Number(a.account_id)-Number(b.account_id)); }
function productRecord(accountId, productType){ const maps = { checking:DATA.checking_accounts, savings:DATA.savings_accounts, mortgage:DATA.mortgage_accounts, investments:DATA.investment_accounts, credit_card:DATA.credit_cards, foreign_currency:DATA.foreign_currency_accounts }; return (maps[productType] || {})[String(accountId)] || null; }
function productsFor(accountId){ const account = (DATA.account_registry || {})[String(accountId)] || {}; return (account.product_types || []).filter(p => productRecord(accountId, p)); }
function accountName(a){ return ACCOUNT_NAME_HEBREW[a.account_nickname] || ACCOUNT_NAME_HEBREW[a.account_label] || a.account_nickname || a.account_label || "חשבון"; }
function accountDisplay(a){ const last4 = text(a.account_number_masked).slice(-4); const owner = a.ownership_model === "JOINT" ? "משותף" : "אישי"; return `${accountName(a)} - ${owner}, ${(a.product_types||[]).map(productLabel).join(", ")}, מסתיים ב-${last4}`; }
function accountList(accounts){ return "מצאתי כמה חשבונות. באיזה חשבון תרצה להשתמש?\n" + accounts.map((a,i)=>`${i+1}. ${accountDisplay(a)}`).join("\n"); }
function resolveAccount(answer, accounts){ const t = normalize(answer).toLowerCase(); const n = t.match(/(?:^|\D)(\d{1,2})(?:\D|$)/); if (n && accounts[Number(n[1])-1]) return accounts[Number(n[1])-1]; return accounts.find(a => [a.account_nickname,a.account_label,a.account_id,text(a.account_number_masked).slice(-4)].map(x=>text(x).toLowerCase()).some(x => x && t.includes(x))) || null; }
function detectProducts(raw){ const t = normalize(raw).toLowerCase(); const out=[]; const add=p=>{ if(!out.includes(p)) out.push(p); }; if(/עו["׳״']?ש|עובר ושב|מהחשבון|חשבון הבנק/.test(t)) add("checking"); if(/חיסכון|חסכון|פיקדון|פקדון/.test(t)) add("savings"); if(/משכנתא|הלוואת דיור/.test(t)) add("mortgage"); if(/השקעות|תיק השקעות|ניירות ערך|aapl|msft|schd|eisl|vxus|bnd/.test(t)) add("investments"); if(/כרטיס אשראי|כרטיס|אשראי|מסגרת|נקודות/.test(t)) add("credit_card"); if(/מט["׳״']?ח|דולר|אירו|יורו|ארנק|usd|eur|gbp|מטבע/.test(t)) add("foreign_currency"); return out; }
function detectIntent(raw){ const t = normalize(raw).toLowerCase(); if(/שנה טלפון|עדכן טלפון|לעדכן.*טלפון|החלף מספר|מספר הטלפון/.test(t)) return {category:"service", action:"update_phone"}; if(/הגדל מסגרת|להגדיל.*מסגרת|הקטן מסגרת|שנה מסגרת|מסגרת אשראי|מסגרת הכרטיס/.test(t)) return {category:"service", action:"change_credit_limit"}; if(/שנה הפקדה חודשית|הפקדה חודשית|הוראת קבע.*חיסכון/.test(t)) return {category:"service", action:"change_savings_contribution"}; if(/פרטים אישיים|פרופיל|הפרטים שלי/.test(t)) return {category:"service", action:"show_profile"}; if(/לפתוח חשבון חדש|פתיחת חשבון|חשבון חדש/.test(t)) return {category:"unsupported"}; if(/תנועות|עסקאות|חיובים|זיכויים|קניות|פירוט|היסטוריה|פעולה|פעולות|חיוב|זיכוי|תשלום האחרון|תשלום אחרון/.test(t)) return {category:"transactions"}; if(/תעביר|העברה|להעביר|לשלם|שלם|תשלום|הפקדה|משיכה|לקנות דולר|לקנות אירו|לקנות יורו|המרה|למשכנתא|לכרטיס/.test(t) && !/תשלום הבא/.test(t)) return {category:"transfer"}; if(/יתרה|כמה כסף|מסגרת|אשראי פנוי|נקודות|תשלום הבא|משכנתא|תיק השקעות|מט["׳״']?ח|מטח|חיסכון|עובר ושב|שווי|כמה נשאר|מטבעות/.test(t)) return {category:"info"}; if(/עזרה|מה אפשר/.test(t)) return {category:"help"}; return {category:"unknown"}; }
function amount(raw){ const t = normalize(raw).replace(/,/g,""); let m = t.match(/₪\s*([0-9]+(?:\.[0-9]+)?)/) || t.match(/([0-9]+(?:\.[0-9]+)?)\s*(₪|שקל|שקלים|ש״ח|שח|ils|דולר|דולרים|usd|אירו|יורו|eur|gbp)?/i); if(!m) return null; let cur="ILS"; const u=text(m[2]).toLowerCase(); if(/דולר|usd/.test(u)) cur="USD"; if(/אירו|יורו|eur/.test(u)) cur="EUR"; if(/gbp/.test(u)) cur="GBP"; return {amount:Number(m[1]), currency:cur}; }
function money(n,c){ const s = Number(n||0).toLocaleString("he-IL",{minimumFractionDigits:2,maximumFractionDigits:2}); return c==="ILS" ? `₪${s}` : c==="USD" ? `$${s}` : c==="EUR" ? `€${s}` : `${s} ${c||"ILS"}`; }
function dateFmt(d){ const p=text(d).slice(0,10).split("-"); return p.length===3 ? `${p[2]}/${p[1]}/${p[0]}` : text(d); }
function deepLink(action, accountId, productType){ if(bd.channelType === "voice") return "אפשר לבצע את הפעולה גם באפליקציה, אבל אני אעזור לך כאן."; return `אפשר לבצע את הפעולה גם באפליקציה: https://mock.leumi.test/app/${action}?customerId=${bd.customerId}&accountId=${accountId||"all"}&product=${productType||"all"}\nקישור מובייל לדמו: leumi-demo://${action}?accountId=${accountId||"all"}&product=${productType||"all"}`; }
function allTransactions(){ const maps=[["checking",DATA.checking_transactions],["savings",DATA.savings_transactions],["mortgage",DATA.mortgage_transactions],["investments",DATA.investment_transactions],["credit_card",DATA.credit_card_transactions],["foreign_currency",DATA.foreign_currency_transactions]]; const out=[]; maps.forEach(([p,m])=>Object.values(m||{}).forEach(tx=>out.push(Object.assign({productType:p},tx)))); (bd.simulatedChanges||[]).forEach(c=>{ if(c.transaction) out.push(c.transaction); }); return out; }
function txAmount(tx){ return tx.amount ?? tx.billed_amount_ils ?? tx.net_amount ?? tx.gross_amount ?? tx.source_amount ?? tx.target_amount ?? 0; }
function txCurrency(tx){ return tx.currency || tx.source_currency || tx.target_currency || "ILS"; }
function txDesc(tx){ return DESC_HE[tx.description] || tx.description || tx.transaction_type || "פעולה"; }
function txParty(tx){ return tx.merchant_name || CP_HE[tx.counterparty_name] || tx.counterparty_name || tx.instrument_symbol || ""; }
function available(product, rec, cur){ if(!rec) return 0; if(product==="investments") return Number(rec.cash_position||0); if(product==="foreign_currency"){ const w=(rec.fx_wallets||[]).find(x=>x.currency===cur); return w ? Number(w.available_balance||0) : 0; } return Number(rec.available_balance ?? rec.current_balance ?? 0); }
function adjust(product, rec, delta, cur){ if(!rec) return; if(product==="checking" || product==="savings"){ rec.current_balance=Number((Number(rec.current_balance||0)+delta).toFixed(2)); rec.available_balance=Number((Number(rec.available_balance||0)+delta).toFixed(2)); if(rec.ledger_balance!==undefined) rec.ledger_balance=Number((Number(rec.ledger_balance||0)+delta).toFixed(2)); } if(product==="investments"){ rec.cash_position=Number((Number(rec.cash_position||0)+delta).toFixed(2)); rec.portfolio_value=Number((Number(rec.portfolio_value||0)+delta).toFixed(2)); } if(product==="mortgage"){ rec.outstanding_principal=Math.max(0,Number((Number(rec.outstanding_principal||0)-Math.abs(delta)).toFixed(2))); } if(product==="credit_card"){ rec.current_balance=Math.max(0,Number((Number(rec.current_balance||0)-Math.abs(delta)).toFixed(2))); rec.available_credit=Number((Number(rec.credit_limit||0)-Number(rec.current_balance||0)).toFixed(2)); } }
"""


def init_code() -> str:
    data = json.loads((DEMO_DIR / "mock-bank-data.json").read_text(encoding="utf-8"))
    return f"""
const DATA = {json.dumps(data, ensure_ascii=False, sort_keys=True)};
if (!context.bankDemo || !context.bankDemo.initialized) {{
  context.bankDemo = {{
    initialized: true,
    channelType: "text",
    customerId: null,
    customer: null,
    authenticated: false,
    authAttempts: 0,
    pendingInitialUtterance: null,
    selectedAccountId: null,
    selectedProductType: null,
    pendingAction: null,
    pendingTransfer: null,
    pendingConfirmation: null,
    lastTransactionResults: [],
    simulatedChanges: [],
    customerAccounts: [],
    route: "",
    actionRoute: "",
    say: "",
    data: DATA
  }};
}}
if (!context.bankDemo.data) context.bankDemo.data = DATA;
if (!context.bankDemo.simulatedChanges) context.bankDemo.simulatedChanges = [];
"""


NORMALIZE_CODE = r"""
function normalize(v){ return (v === undefined || v === null ? "" : String(v)).replace(/[\u200e\u200f]/g,"").replace(/[؟]/g,"?").replace(/[،]/g,",").replace(/\u05BE/g,"-").replace(/\s+/g," ").trim(); }
function getByPath(root, path){ try { return path.split(".").reduce((node,key)=>{ if(node === undefined || node === null) return undefined; const m=key.match(/^(.+)\[(\d+)\]$/); return m ? ((node[m[1]]||[])[Number(m[2])]) : node[key]; }, root); } catch(e){ return undefined; } }
function getUserUtterance(input){ const paths=["text","data.text","payload.text","payload.speech.alternatives[0].transcript","payload.speech.alternatives.transcript","payload.transcript","payload.speech.transcript","data.payload.text","data.payload.transcript","data.payload.speech.alternatives[0].transcript","data.payload.speech.alternatives.transcript","speech.alternatives[0].transcript","speech.alternatives.transcript","transcript"]; for(const p of paths){ const v=normalize(getByPath(input||{},p)); if(v) return v; } return ""; }
function detectChannel(input){ const hay=[input&&input.channel,input&&input.source,getByPath(input||{},"payload.channel"),getByPath(input||{},"payload.type")].map(x=>String(x||"").toLowerCase()).join(" "); if(getByPath(input||{},"payload.speech") || /voice|phone|telephony|audio|speech|call|ivr/.test(hay)) return "voice"; return "text"; }
const bd = context.bankDemo;
bd.utterance = getUserUtterance(input);
bd.channelType = detectChannel(input);
bd.resetRequested = /התחל מחדש|איפוס|לקוח אחר|change customer|reset/i.test(bd.utterance);
bd.say = "";
bd.route = "";
bd.actionRoute = "";
"""


RESET_CODE = r"""
const data = context.bankDemo && context.bankDemo.data;
context.bankDemo = { initialized:true, channelType:"text", customerId:null, customer:null, authenticated:false, authAttempts:0, pendingInitialUtterance:null, selectedAccountId:null, selectedProductType:null, pendingAction:null, pendingTransfer:null, pendingConfirmation:null, lastTransactionResults:[], simulatedChanges:[], customerAccounts:[], route:"", actionRoute:"", say:"איפסתי את השיחה. מה מספר תעודת הזהות שלך?", data:data };
"""


CAPTURE_INITIAL_CODE = COMMON_JS + r"""
const intent = detectIntent(bd.utterance);
if (["transactions","info","transfer","service","unsupported","help"].includes(intent.category)) bd.pendingInitialUtterance = bd.utterance;
"""


VALIDATE_CUSTOMER_CODE = COMMON_JS + r"""
const id = normId(context.customerIdInput || bd.utterance);
const customer = findCustomer(id);
if (!/^\d{9}$/.test(id) || !customer) {
  bd.customerFound = false;
  bd.say = "לא מצאתי לקוח עם מספר הזהות הזה. אפשר להקליד שוב מספר לקוח בן 9 ספרות?";
} else {
  bd.customerFound = true;
  bd.customerId = id;
  bd.customer = customer;
  bd.authAttempts = 0;
  context.customerIdInput = "";
}
"""


VERIFY_PASSKEY_CODE = COMMON_JS + r"""
const entered = text(context.enteredPasskey).trim();
context.enteredPasskey = "";
const customer = findCustomer(bd.customerId);
if (customer && entered === text(customer.personal_passkey).trim()) {
  bd.authenticated = true;
  bd.verified = true;
  bd.locked = false;
  bd.customer = customer;
  bd.customerAccounts = getAccounts(bd.customerId);
  if (bd.customerAccounts.length === 1) bd.selectedAccountId = String(bd.customerAccounts[0].account_id);
  bd.say = `שלום ${firstName(customer)}, זיהיתי אותך בהצלחה.`;
} else {
  bd.authAttempts = Number(bd.authAttempts || 0) + 1;
  bd.verified = false;
  bd.locked = bd.authAttempts >= 3;
  bd.say = bd.locked ? "לא הצלחנו לאמת אותך אחרי שלושה ניסיונות. מטעמי אבטחה נסיים את השיחה." : `הקוד לא תואם. אפשר לנסות שוב. נותרו ${3 - bd.authAttempts} ניסיונות.`;
}
"""


POST_AUTH_ROUTE_CODE = COMMON_JS + r"""
bd.needsAccountSelection = false;
bd.hasPendingAction = false;
if (!bd.verified) {
  bd.hasPendingAction = false;
} else if ((bd.customerAccounts || []).length > 1) {
  bd.needsAccountSelection = true;
  bd.say = bd.say + "\n" + accountList(bd.customerAccounts);
} else if (bd.pendingInitialUtterance) {
  bd.hasPendingAction = true;
} else {
  bd.say = bd.say + "\nאיך אפשר לעזור?";
}
"""


RESOLVE_ACCOUNT_CODE = COMMON_JS + r"""
const selected = resolveAccount(context.accountSelectionInput || bd.utterance, bd.customerAccounts || []);
context.accountSelectionInput = "";
if (!selected) {
  bd.accountSelectionOk = false;
  bd.say = accountList(bd.customerAccounts || []);
} else {
  bd.accountSelectionOk = true;
  bd.selectedAccountId = String(selected.account_id);
  bd.say = `בחרתי את ${accountDisplay(selected)}.`;
}
"""


ACTION_ROUTER_CODE = COMMON_JS + r"""
let utterance = bd.pendingInitialUtterance || bd.utterance || "";
if (bd.pendingTransfer && bd.transferClarificationAnswer) utterance = `${bd.pendingTransfer.rawText || ""} ${bd.transferClarificationAnswer}`;
bd.pendingInitialUtterance = null;
bd.transferClarificationAnswer = "";
bd.currentActionText = utterance;
const intent = detectIntent(utterance);
bd.intent = intent;
bd.actionRoute = intent.category;
if (bd.pendingConfirmation) bd.actionRoute = "confirmation";
if (intent.category === "unknown") bd.actionRoute = "fallback";
"""


TRANSACTION_HANDLER_CODE = COMMON_JS + r"""
const raw = bd.currentActionText || bd.utterance;
const t = normalize(raw).toLowerCase();
const accounts = getAccounts(bd.customerId);
const allowed = accounts.map(a=>String(a.account_id));
let products = detectProducts(raw);
let search = "";
if(/שופרסל|shufersal/i.test(raw)) search = "shufersal";
if(/בוקינג|booking/i.test(raw)) { search = "booking"; products = ["credit_card"]; }
if(/פז\b|paz/i.test(raw)) search = "paz";
if(/aapl/i.test(raw)) { search = "aapl"; products = ["investments"]; }
if(/כרטיס אשראי|כרטיס|אשראי/.test(t) && !products.includes("credit_card")) products.push("credit_card");
let minAmount = null; const am = amount(raw); if(/מעל|יותר מ|גדול מ/.test(t) && am) minAmount = am.amount;
let currency = null; if(/דולר|usd/.test(t)) currency = "USD"; if(/אירו|יורו|eur/.test(t)) currency = "EUR";
let date = null; let m = raw.match(/(\d{1,2})[/. -](\d{1,2})(?:[/. -](\d{2,4}))?/); if(m){ date = `${m[3] ? (m[3].length===2 ? "20"+m[3] : m[3]) : "2026"}-${m[2].padStart(2,"0")}-${m[1].padStart(2,"0")}`; }
if(/24\s+ב?מאי/.test(t)) date = "2026-05-24"; if(/היום/.test(t)) date = "2026-05-24"; if(/אתמול/.test(t)) date = "2026-05-23";
let results = allTransactions().filter(tx => allowed.includes(String(tx.account_id)));
if (products.length) results = results.filter(tx => products.includes(tx.productType));
if (search) results = results.filter(tx => [tx.description, tx.counterparty_name, tx.merchant_name, tx.merchant_category, tx.instrument_symbol, tx.transaction_type].map(x=>text(x).toLowerCase()).join(" ").includes(search));
if (minAmount !== null) results = results.filter(tx => Math.abs(txAmount(tx)) > minAmount);
if (currency) results = results.filter(tx => [tx.currency, tx.source_currency, tx.target_currency].filter(Boolean).includes(currency));
if (date) results = results.filter(tx => tx.value_date === date);
if(/חיוב|חיובים|קניות|משיכה/.test(t) && !/בוקינג|זיכוי/.test(t)) results = results.filter(tx => (tx.direction || (tx.productType === "mortgage" ? "debit" : "")) === "debit");
if(/זיכוי|זיכויים|החזר/.test(t)) results = results.filter(tx => tx.direction === "credit");
results = results.sort((a,b)=>text(b.booked_at||b.value_date).localeCompare(text(a.booked_at||a.value_date)));
if(/אחרון|האחרון|אחרונה/.test(t)) results = results.slice(0,1);
bd.lastTransactionResults = results;
const limit = bd.channelType === "voice" ? 3 : 5;
if (!results.length) {
  bd.say = `${deepLink("transactions", bd.selectedAccountId || "all", products[0] || "all")}\nלא מצאתי פעולות שמתאימות לחיפוש הזה. אפשר לנסות חיפוש רחב יותר.`;
} else {
  const rows = results.slice(0,limit).map((tx,i)=>{
    const dir = tx.productType === "mortgage" ? "תשלום" : tx.direction === "credit" ? "זיכוי" : "חיוב";
    const sum = tx.productType === "foreign_currency" ? `${money(tx.source_amount,tx.source_currency)} ל-${money(tx.target_amount,tx.target_currency)}` : money(txAmount(tx), txCurrency(tx));
    const party = txParty(tx); const ref = bd.channelType === "text" ? ` - אסמכתא ${tx.reference || tx.transaction_id || "ללא"}` : "";
    return bd.channelType === "voice" ? `${dateFmt(tx.value_date)}: ${dir} ב${productLabel(tx.productType)} בסך ${sum}${party ? ", " + party : ""}` : `${i+1}. ${dateFmt(tx.value_date)} - ${productLabel(tx.productType)} - ${dir} ${sum} - ${txDesc(tx)}${party ? ", " + party : ""}${ref}`;
  });
  const more = bd.channelType === "text" && results.length > limit ? "\nרוצה שאציג עוד פעולות?" : "";
  bd.say = `${deepLink("transactions", bd.selectedAccountId || "all", products[0] || "all")}\n${bd.channelType === "voice" ? "מצאתי את הפעולות האחרונות:" : results.length === 1 ? "מצאתי פעולה אחת:" : `מצאתי ${results.length} פעולות:`}\n${rows.join("\n")}${more}`;
}
"""


INFO_HANDLER_CODE = COMMON_JS + r"""
const raw = bd.currentActionText || bd.utterance;
const t = normalize(raw).toLowerCase();
let products = detectProducts(raw);
if(!products.length){ if(/נקודות|מסגרת|אשראי פנוי/.test(t)) products=["credit_card"]; else if(/שווי|תיק/.test(t)) products=["investments"]; else if(/מטבעות|ארנק|מט/.test(t)) products=["foreign_currency"]; else if(/משכנתא|כמה נשאר|תשלום הבא/.test(t)) products=["mortgage"]; }
const accounts = getAccounts(bd.customerId).filter(a => !bd.selectedAccountId || String(a.account_id) === String(bd.selectedAccountId));
const targets = [];
accounts.forEach(a => productsFor(a.account_id).forEach(p => { if(!products.length || products.includes(p)) targets.push({account:a, product:p, rec:productRecord(a.account_id,p)}); }));
function fmt(target){
  const r=target.rec, p=target.product;
  if(p==="checking") return `בעובר ושב היתרה הנוכחית היא ${money(r.current_balance,"ILS")}, והיתרה הזמינה היא ${money(r.available_balance,"ILS")}.\nיתרת ספרים: ${money(r.ledger_balance,"ILS")}\nמסגרת חריגה: ${money(r.overdraft_limit,"ILS")}\nדמי ניהול חודשיים: ${money(r.monthly_fee,"ILS")}\nכרטיס דביט מסתיים ב-${r.debit_card_last4}\nIBAN: ${r.iban}`;
  if(p==="savings") return `בחיסכון היתרה היא ${money(r.current_balance,"ILS")}, והריבית היא ${r.interest_rate}% בשנה.\nיתרה זמינה: ${money(r.available_balance,"ILS")}\nהפקדה חודשית: ${money(r.monthly_contribution,"ILS")}\nריבית שנצברה מתחילת השנה: ${money(r.accrued_interest_ytd,"ILS")}\nשם היעד: ${r.goal_name === "Family Buffer" ? "כרית ביטחון משפחתית" : r.goal_name}`;
  if(p==="mortgage") return `במשכנתא נותרו ${money(r.outstanding_principal,"ILS")}. התשלום הבא הוא ${money(r.monthly_payment,"ILS")} בתאריך ${dateFmt(r.next_payment_date)}.\nקרן מקורית: ${money(r.original_principal,"ILS")}\nריבית: ${r.interest_rate}%\nסטטוס פיגור: ${r.delinquency_status}`;
  if(p==="investments") return `שווי תיק ההשקעות הוא ${money(r.portfolio_value,"ILS")}, מתוכו מזומן ${money(r.cash_position,"ILS")}.\nרמת סיכון: ${r.risk_level}\nיועץ: ${r.advisor_name}\nאחזקות: ${(r.holdings||[]).map(h=>`${h.symbol}: ${money(h.market_value,"ILS")}`).join("; ")}`;
  if(p==="credit_card") return `בכרטיס האשראי היתרה לחיוב היא ${money(r.current_balance,"ILS")}, והאשראי הפנוי הוא ${money(r.available_credit,"ILS")}.\nמסגרת אשראי: ${money(r.credit_limit,"ILS")}\nמינימום לתשלום: ${money(r.minimum_payment_due,"ILS")}\nמועד תשלום: ${dateFmt(r.payment_due_date)}\nנקודות: ${Number(r.rewards_points||0).toLocaleString("he-IL")}\nמספר מוסתר: ${r.card_number_masked}`;
  if(p==="foreign_currency") return `בארנק המט״ח יש ${(r.fx_wallets||[]).map(w=>`${w.currency}: ${money(w.available_balance,w.currency)}`).join(", ")}.\nכרטיס מקושר מסתיים ב-${r.linked_card_last4}\nIBAN: ${r.iban}`;
  return "";
}
if(!targets.length) bd.say = "לא מצאתי מוצר מתאים לחשבון שלך.";
else bd.say = `${deepLink("info", targets[0].account.account_id, targets.length===1 ? targets[0].product : "all")}\n${targets.map(fmt).join("\n\n")}`;
"""


TRANSFER_PREPARE_CODE = COMMON_JS + r"""
const raw = [bd.pendingTransfer && bd.pendingTransfer.rawText, bd.currentActionText || bd.utterance].filter(Boolean).join(" ");
const t = normalize(raw).toLowerCase();
let tr = bd.pendingTransfer || { rawText: raw };
tr.rawText = raw;
const am = amount(raw); if (am) { tr.amount = am.amount; tr.currency = am.currency; }
if(/מהעו["׳״']?ש|מעובר ושב|מהחשבון/.test(t)) tr.sourceProductType = "checking";
if(/מהחיסכון|מחיסכון/.test(t)) tr.sourceProductType = "savings";
if(/מההשקעות|מתיק/.test(t)) tr.sourceProductType = "investments";
if(/לחיסכון|לחסכון/.test(t)) tr.destinationProductType = "savings";
if(/לעו["׳״']?ש|לעובר ושב/.test(t)) tr.destinationProductType = "checking";
if(/להשקעות|לתיק/.test(t)) tr.destinationProductType = "investments";
if(/למשכנתא|משכנתא/.test(t) && /לשלם|שלם|תשלום/.test(t)) tr.destinationProductType = "mortgage";
if(/לכרטיס|כרטיס האשראי/.test(t) && /לשלם|שלם|תשלום/.test(t)) tr.destinationProductType = "credit_card";
if(/לקנות דולר|דולר|usd/.test(t) && /לקנות|תקנה|קנה/.test(t)) { tr.sourceProductType = tr.sourceProductType || "checking"; tr.destinationProductType = "foreign_currency"; tr.targetCurrency = "USD"; }
if(/לקנות אירו|לקנות יורו|אירו|יורו|eur/.test(t) && /לקנות|תקנה|קנה/.test(t)) { tr.sourceProductType = tr.sourceProductType || "checking"; tr.destinationProductType = "foreign_currency"; tr.targetCurrency = "EUR"; }
if(/תמשוך|משיכה/.test(t) && /חיסכון|חסכון/.test(t)) { tr.sourceProductType = "savings"; tr.destinationProductType = tr.destinationProductType || "checking"; }
if(!tr.amount){ bd.pendingTransfer = tr; bd.actionRoute = "transfer_clarify"; bd.say = "איזה סכום תרצה להעביר?"; }
else if(!tr.sourceProductType && ["mortgage","credit_card"].includes(tr.destinationProductType)){
  const choices=[]; ["checking","savings"].forEach(p => getAccounts(bd.customerId).forEach(a => { if(productsFor(a.account_id).includes(p)) choices.push({product:p, account:a}); }));
  if(choices.length===1){ tr.sourceProductType=choices[0].product; tr.sourceAccountId=String(choices[0].account.account_id); }
  else { bd.sourceChoices=choices; bd.pendingTransfer=tr; bd.actionRoute="transfer_source"; bd.say = "מאיזה חשבון תרצה לשלם? אפשר לבחור מספר מהרשימה:\n" + choices.map((c,i)=>`${i+1}. ${productLabel(c.product)} - ${accountDisplay(c.account)}`).join("\n"); }
}
if(!bd.actionRoute){
  if(!tr.sourceProductType){ bd.pendingTransfer = tr; bd.actionRoute = "transfer_clarify"; bd.say = "מאיזה מוצר תרצה להעביר את הכסף?"; }
  else if(!tr.destinationProductType){ bd.pendingTransfer = tr; bd.actionRoute = "transfer_clarify"; bd.say = "לאן תרצה להעביר את הכסף?"; }
}
if(!bd.actionRoute){
  const sourceAcc = tr.sourceAccountId ? getAccounts(bd.customerId).find(a=>String(a.account_id)===String(tr.sourceAccountId)) : getAccounts(bd.customerId).find(a=>productsFor(a.account_id).includes(tr.sourceProductType));
  const destAcc = getAccounts(bd.customerId).find(a=>productsFor(a.account_id).includes(tr.destinationProductType));
  if(!sourceAcc || !destAcc){ bd.actionRoute="say"; bd.say = "לא מצאתי מקור או יעד מתאימים בחשבונות שלך."; }
  else {
    const srcRec=productRecord(sourceAcc.account_id,tr.sourceProductType), dstRec=productRecord(destAcc.account_id,tr.destinationProductType);
    const balance=available(tr.sourceProductType,srcRec,tr.currency||"ILS");
    if(["checking","savings","investments"].includes(tr.sourceProductType) && balance < tr.amount){ bd.actionRoute="say"; bd.say = `אין מספיק יתרה זמינה. היתרה הזמינה היא ${money(balance,tr.currency||"ILS")}.`; }
    else {
      bd.pendingTransfer = tr;
      bd.pendingConfirmation = { type:"transfer", source:{accountId:String(sourceAcc.account_id), productType:tr.sourceProductType}, destination:{accountId:String(destAcc.account_id), productType:tr.destinationProductType}, amount:tr.amount, currency:tr.currency||"ILS" };
      bd.actionRoute = "confirm";
      bd.say = `${deepLink("transfer", sourceAcc.account_id, tr.sourceProductType)}\nלאשר פעולה מדומה בסך ${money(tr.amount,tr.currency||"ILS")} מ${productLabel(tr.sourceProductType)} בחשבון ${sourceAcc.account_id} אל ${productLabel(tr.destinationProductType)} בחשבון ${destAcc.account_id}?\nכתוב כן לאישור או לא לביטול.`;
    }
  }
}
"""


TRANSFER_SOURCE_CODE = COMMON_JS + r"""
const choices = bd.sourceChoices || [];
const ans = normalize(context.transferSourceAnswer || bd.utterance).toLowerCase();
context.transferSourceAnswer = "";
let choice = null;
const m = ans.match(/(?:^|\D)(\d{1,2})(?:\D|$)/);
if(m) choice = choices[Number(m[1])-1];
if(!choice) choice = choices.find(c => ans.includes(productLabel(c.product).toLowerCase()) || ans.includes(accountName(c.account).toLowerCase()));
if(!choice){ bd.actionRoute="transfer_source"; bd.say = "לא הצלחתי לזהות את חשבון המקור. אפשר לבחור מספר מהרשימה?\n" + choices.map((c,i)=>`${i+1}. ${productLabel(c.product)} - ${accountDisplay(c.account)}`).join("\n"); }
else { bd.pendingTransfer.sourceProductType = choice.product; bd.pendingTransfer.sourceAccountId = String(choice.account.account_id); bd.actionRoute = "transfer"; bd.currentActionText = ""; }
"""


CONFIRMATION_HANDLER_CODE = COMMON_JS + r"""
const ans = normalize(context.confirmationAnswer || bd.utterance);
context.confirmationAnswer = "";
if(!/^(כן|מאשר|מאשרת|אישור|תאשר|בסדר|אוקיי|ok|yes)/i.test(ans)){
  bd.say = "ביטלתי את הפעולה. איך אפשר לעזור?";
  bd.pendingConfirmation = null;
  bd.pendingTransfer = null;
} else {
  const c = bd.pendingConfirmation;
  const ref = `DEMO-${Date.now()}`;
  if(c && c.type === "transfer"){
    const srcRec=productRecord(c.source.accountId,c.source.productType), dstRec=productRecord(c.destination.accountId,c.destination.productType);
    adjust(c.source.productType, srcRec, -Math.abs(c.amount), c.currency);
    adjust(c.destination.productType, dstRec, Math.abs(c.amount), c.currency);
    const transaction = { productType:c.source.productType, account_id:Number(c.source.accountId), transaction_id:ref, booked_at:"2026-05-24T12:00:00Z", value_date:"2026-05-24", transaction_type:"demo_transfer", direction:"debit", currency:c.currency, amount:c.amount, channel:"COGNIGY_DEMO", description:`Demo transfer to ${productLabel(c.destination.productType)}`, counterparty_name:productLabel(c.destination.productType), related_account_id:Number(c.destination.accountId), status:"BOOKED", reference:ref };
    bd.simulatedChanges.push({type:"money_movement", reference:ref, source:c.source, destination:c.destination, amount:c.amount, currency:c.currency, transaction});
    bd.say = `הפעולה בוצעה בדמו בלבד. לא בוצעה שום פעולה בנקאית אמיתית.\n${money(c.amount,c.currency)} הועברו מ${productLabel(c.source.productType)} בחשבון ${c.source.accountId} אל ${productLabel(c.destination.productType)} בחשבון ${c.destination.accountId}.\nמספר אישור: ${ref}.`;
  } else if(c && c.type === "phone"){
    const customer=findCustomer(bd.customerId); customer.phone_number=c.phone; bd.customer=customer; bd.simulatedChanges.push({type:"phone_update", phone_number:c.phone});
    bd.say = `מספר הטלפון עודכן בדמו ל-${c.phone}. העדכון נשמר רק בשיחה הנוכחית.`;
  } else if(c && c.type === "savings"){
    const acc=getAccounts(bd.customerId).find(a=>productsFor(a.account_id).includes("savings")); const sav=acc && productRecord(acc.account_id,"savings"); if(sav) sav.monthly_contribution=c.amount;
    bd.simulatedChanges.push({type:"savings_contribution_change", reference:ref, amount:c.amount});
    bd.say = `ההפקדה החודשית לחיסכון עודכנה בדמו ל-${money(c.amount,"ILS")}. מספר אישור: ${ref}.`;
  } else {
    bd.say = "אין פעולה שממתינה לאישור.";
  }
  bd.pendingConfirmation = null;
  bd.pendingTransfer = null;
}
"""


SERVICE_ROUTER_CODE = COMMON_JS + r"""
const raw = bd.currentActionText || bd.utterance;
const intent = detectIntent(raw);
bd.serviceRoute = "say";
if(intent.action === "show_profile"){
  const c=findCustomer(bd.customerId);
  bd.say = `${deepLink("profile","all","customer")}\nשם: ${fullName(c)}\nאימייל: ${c.email}\nטלפון: ${c.phone_number}\nשפה מועדפת: ${c.preferred_language}\nלקוח מאז: ${dateFmt(c.customer_since)}\nסגמנט: ${c.segment}\nסטטוס KYC: ${c.kyc_status}`;
} else if(intent.action === "update_phone"){
  const phone = (raw.match(/05[\d\s-]{8,12}/)||[""])[0].replace(/\D/g,"");
  if(!phone){ bd.serviceRoute="ask_phone"; bd.say = `${deepLink("update-phone","all","customer")}\nמה מספר הטלפון החדש?`; }
  else { bd.pendingConfirmation={type:"phone", phone}; bd.serviceRoute="confirm"; bd.say=`לאשר עדכון מספר טלפון ל-${phone}? כתוב כן לאישור או לא לביטול.`; }
} else if(intent.action === "change_credit_limit"){
  const am=amount(raw);
  if(!am){ bd.serviceRoute="ask_limit"; bd.say = `${deepLink("credit-limit","all","credit_card")}\nמה מסגרת האשראי החדשה שתרצה לבקש?`; }
  else {
    const acc=getAccounts(bd.customerId).find(a=>productsFor(a.account_id).includes("credit_card"));
    if(!acc) bd.say = "לא מצאתי אצלך כרטיס אשראי פעיל בדמו הזה.";
    else { const card=productRecord(acc.account_id,"credit_card"); const current=Number(card.credit_limit||0); const ref=`DEMO-${Date.now()}`; if(am.amount <= current*1.2){ card.credit_limit=am.amount; card.available_credit=Number((am.amount-Number(card.current_balance||0)).toFixed(2)); bd.say=`${deepLink("credit-limit",acc.account_id,"credit_card")}\nהבקשה אושרה בדמו. מסגרת הכרטיס עודכנה ל-${money(am.amount,"ILS")}. מספר אישור: ${ref}.`; } else { bd.say=`${deepLink("credit-limit",acc.account_id,"credit_card")}\nהבקשה גבוהה ביותר מ-20% מהמסגרת הנוכחית ולכן הועברה לבדיקה ידנית בדמו. מספר פנייה: ${ref}.`; } }
  }
} else if(intent.action === "change_savings_contribution"){
  const am=amount(raw);
  if(!am){ bd.serviceRoute="ask_savings"; bd.say = `${deepLink("savings-contribution","all","savings")}\nמה סכום ההפקדה החודשית החדש?`; }
  else { bd.pendingConfirmation={type:"savings", amount:am.amount}; bd.serviceRoute="confirm"; bd.say=`לאשר עדכון הפקדה חודשית לחיסכון ל-${money(am.amount,"ILS")}? כתוב כן לאישור או לא לביטול.`; }
} else {
  bd.say = "בדמו הזה אפשר לבדוק יתרות ופרטי מוצרים, לחפש עסקאות, לבצע העברות ותשלומים מדומים, לעדכן טלפון, לשנות מסגרת כרטיס ולעדכן הפקדה חודשית לחיסכון.";
}
"""


SERVICE_ANSWER_CODE = COMMON_JS + r"""
const ans = context.serviceAnswer || "";
context.serviceAnswer = "";
bd.currentActionText = `${bd.currentActionText || ""} ${ans}`;
"""


FALLBACK_CODE = r"""
context.bankDemo.say = "בדמו הזה אפשר לבדוק יתרות ופרטי מוצרים, לחפש עסקאות, לבצע העברות ותשלומים מדומים, לעדכן טלפון, לשנות מסגרת כרטיס ולעדכן הפקדה חודשית לחיסכון.";
"""


class FullFlowBuilder:
    def __init__(self, client: CognigyClient, config: Config) -> None:
        self.client = client
        self.config = config

    def create_flow(self, name: str) -> dict[str, Any]:
        return self.client.post(
            "/v2.0/flows",
            json={
                "name": name,
                "description": FLOW_DESCRIPTION,
                "context": {},
                "attachedFlows": [],
                "attachedLexicons": [],
                "img": "",
                "projectId": self.config.project_id,
            },
        )

    def add_node(self, flow_id: str, target_id: str, mode: str, node_type: str, label: str, config: dict[str, Any] | None = None) -> dict[str, Any]:
        payload = node_payload(node_type, label, config)
        payload["target"] = target_id
        payload["mode"] = mode
        return self.client.post(f"/v2.0/flows/{flow_id}/chart/nodes", json=payload)

    def children(self, flow_id: str, if_node_id: str) -> dict[str, dict[str, Any]]:
        chart = self.client.get(f"/v2.0/flows/{flow_id}/chart")
        rel = next(r for r in chart["relations"] if r["node"] == if_node_id)
        nodes = [self.client.get(f"/v2.0/flows/{flow_id}/chart/nodes/{cid}") for cid in rel["children"]]
        return {n["type"]: n for n in nodes}

    def build(self) -> dict[str, Any]:
        flow_name = unique_name(self.client, self.config, "/v2.0/flows", FLOW_BASE_NAME)
        flow = self.create_flow(flow_name)
        flow_id = flow["_id"]
        flow_ref = flow["referenceId"]
        start = next(n for n in self.client.get_all(f"/v2.0/flows/{flow_id}/chart/nodes") if n["type"] == "start")

        init = self.add_node(flow_id, start["_id"], "append", "code", "Initialize Mock Data", code_config(init_code()))
        normalize = self.add_node(flow_id, init["_id"], "append", "code", "Normalize Input", code_config(NORMALIZE_CODE))
        reset_if = self.add_node(flow_id, normalize["_id"], "append", "if", "If Reset Requested", if_config("{{ context.bankDemo.resetRequested }}", "true"))
        reset_children = self.children(flow_id, reset_if["_id"])
        reset_code = self.add_node(flow_id, reset_children["then"]["_id"], "append", "code", "Reset Handler", code_config(RESET_CODE))
        self.add_node(flow_id, reset_code["_id"], "append", "say", "Reset Message", say_config("{{ context.bankDemo.say }}"))

        auth_if = self.add_node(flow_id, reset_children["else"]["_id"], "append", "if", "If Already Authenticated", if_config("{{ context.bankDemo.authenticated }}", "true"))
        auth_children = self.children(flow_id, auth_if["_id"])

        action_router = self.add_node(flow_id, auth_children["then"]["_id"], "append", "code", "Action Router", code_config(ACTION_ROUTER_CODE))
        self._build_action_dispatch(flow_id, flow_ref, action_router)

        capture = self.add_node(flow_id, auth_children["else"]["_id"], "append", "code", "Capture Initial Request", code_config(CAPTURE_INITIAL_CODE))
        ask_id = self.add_node(flow_id, capture["_id"], "append", "question", "Ask Customer ID", question_config("כדי לעזור בפעולות בנקאיות צריך קודם לזהות אותך. מה מספר תעודת הזהות שלך?", "customerIdInput", "^\\d{9}$"))
        validate_id = self.add_node(flow_id, ask_id["_id"], "append", "code", "Validate Customer ID", code_config(VALIDATE_CUSTOMER_CODE))
        found_if = self.add_node(flow_id, validate_id["_id"], "append", "if", "If Customer Found", if_config("{{ context.bankDemo.customerFound }}", "true"))
        found_children = self.children(flow_id, found_if["_id"])
        say_not_found = self.add_node(flow_id, found_children["else"]["_id"], "append", "say", "Customer Not Found", say_config("{{ context.bankDemo.say }}"))
        self.add_node(flow_id, say_not_found["_id"], "append", "goTo", "Retry Customer ID", goto_config(flow_ref, ask_id["referenceId"]))

        ask_passkey = self.add_node(flow_id, found_children["then"]["_id"], "append", "question", "Ask Personal Passkey", question_config("תודה. עכשיו צריך לאמת אותך. מה הקוד האישי שלך?", "enteredPasskey"))
        verify = self.add_node(flow_id, ask_passkey["_id"], "append", "code", "Verify Passkey", code_config(VERIFY_PASSKEY_CODE))
        verified_if = self.add_node(flow_id, verify["_id"], "append", "if", "If Verified", if_config("{{ context.bankDemo.verified }}", "true"))
        verified_children = self.children(flow_id, verified_if["_id"])

        failed_if = self.add_node(flow_id, verified_children["else"]["_id"], "append", "if", "If Locked", if_config("{{ context.bankDemo.locked }}", "true"))
        failed_children = self.children(flow_id, failed_if["_id"])
        self.add_node(flow_id, failed_children["then"]["_id"], "append", "say", "Verification Locked", say_config("{{ context.bankDemo.say }}"))
        wrong_say = self.add_node(flow_id, failed_children["else"]["_id"], "append", "say", "Wrong Passkey", say_config("{{ context.bankDemo.say }}"))
        self.add_node(flow_id, wrong_say["_id"], "append", "goTo", "Retry Passkey", goto_config(flow_ref, ask_passkey["referenceId"]))

        post_auth = self.add_node(flow_id, verified_children["then"]["_id"], "append", "code", "Load Accounts And Decide Next Step", code_config(POST_AUTH_ROUTE_CODE))
        greeting = self.add_node(flow_id, post_auth["_id"], "append", "say", "Greeting And Next Prompt", say_config("{{ context.bankDemo.say }}"))
        account_needed_if = self.add_node(flow_id, greeting["_id"], "append", "if", "If Account Selection Needed", if_config("{{ context.bankDemo.needsAccountSelection }}", "true"))
        acct_children = self.children(flow_id, account_needed_if["_id"])
        ask_acct = self.add_node(flow_id, acct_children["then"]["_id"], "append", "question", "Account Selection", question_config("{{ context.bankDemo.say }}", "accountSelectionInput"))
        resolve_acct = self.add_node(flow_id, ask_acct["_id"], "append", "code", "Resolve Account Selection", code_config(RESOLVE_ACCOUNT_CODE))
        acct_ok_if = self.add_node(flow_id, resolve_acct["_id"], "append", "if", "If Account Selection Valid", if_config("{{ context.bankDemo.accountSelectionOk }}", "true"))
        acct_ok_children = self.children(flow_id, acct_ok_if["_id"])
        bad_acct_say = self.add_node(flow_id, acct_ok_children["else"]["_id"], "append", "say", "Account Selection Retry Message", say_config("{{ context.bankDemo.say }}"))
        self.add_node(flow_id, bad_acct_say["_id"], "append", "goTo", "Retry Account Selection", goto_config(flow_ref, ask_acct["referenceId"]))
        self.add_node(flow_id, acct_ok_children["then"]["_id"], "append", "goTo", "Go To Action Router After Account", goto_config(flow_ref, action_router["referenceId"]))

        pending_if = self.add_node(flow_id, acct_children["else"]["_id"], "append", "if", "If Pending Initial Action", if_config("{{ context.bankDemo.hasPendingAction }}", "true"))
        pending_children = self.children(flow_id, pending_if["_id"])
        self.add_node(flow_id, pending_children["then"]["_id"], "append", "goTo", "Go To Action Router After Auth", goto_config(flow_ref, action_router["referenceId"]))
        # Else branch is intentionally left after the greeting Say: it already asks "איך אפשר לעזור?"
        return flow

    def _build_action_dispatch(self, flow_id: str, flow_ref: str, action_router: dict[str, Any]) -> None:
        tx_if = self.add_node(flow_id, action_router["_id"], "append", "if", "If Transaction Search", if_config("{{ context.bankDemo.actionRoute }}", "transactions"))
        tx_children = self.children(flow_id, tx_if["_id"])
        tx_code = self.add_node(flow_id, tx_children["then"]["_id"], "append", "code", "Transaction Search Handler", code_config(TRANSACTION_HANDLER_CODE))
        self.add_node(flow_id, tx_code["_id"], "append", "say", "Transaction Results", say_config("{{ context.bankDemo.say }}"))

        info_if = self.add_node(flow_id, tx_children["else"]["_id"], "append", "if", "If Static Info", if_config("{{ context.bankDemo.actionRoute }}", "info"))
        info_children = self.children(flow_id, info_if["_id"])
        info_code = self.add_node(flow_id, info_children["then"]["_id"], "append", "code", "Static Product Info Handler", code_config(INFO_HANDLER_CODE))
        self.add_node(flow_id, info_code["_id"], "append", "say", "Static Info Result", say_config("{{ context.bankDemo.say }}"))

        transfer_if = self.add_node(flow_id, info_children["else"]["_id"], "append", "if", "If Money Movement", if_config("{{ context.bankDemo.actionRoute }}", "transfer"))
        transfer_children = self.children(flow_id, transfer_if["_id"])
        transfer_code = self.add_node(flow_id, transfer_children["then"]["_id"], "append", "code", "Transfer Payment Handler", code_config(TRANSFER_PREPARE_CODE))
        self._build_transfer_dispatch(flow_id, flow_ref, transfer_code)

        service_if = self.add_node(flow_id, transfer_children["else"]["_id"], "append", "if", "If Service Action", if_config("{{ context.bankDemo.actionRoute }}", "service"))
        service_children = self.children(flow_id, service_if["_id"])
        service_code = self.add_node(flow_id, service_children["then"]["_id"], "append", "code", "Service Action Handler", code_config(SERVICE_ROUTER_CODE))
        self._build_service_dispatch(flow_id, flow_ref, service_code)

        confirm_if = self.add_node(flow_id, service_children["else"]["_id"], "append", "if", "If Confirmation", if_config("{{ context.bankDemo.actionRoute }}", "confirmation"))
        confirm_children = self.children(flow_id, confirm_if["_id"])
        confirm_q = self.add_node(flow_id, confirm_children["then"]["_id"], "append", "question", "Confirmation Question", question_config("{{ context.bankDemo.say }}", "confirmationAnswer"))
        confirm_code = self.add_node(flow_id, confirm_q["_id"], "append", "code", "Confirmation Handler", code_config(CONFIRMATION_HANDLER_CODE))
        self.add_node(flow_id, confirm_code["_id"], "append", "say", "Confirmation Result", say_config("{{ context.bankDemo.say }}"))

        fallback_code = self.add_node(flow_id, confirm_children["else"]["_id"], "append", "code", "Fallback Help Handler", code_config(FALLBACK_CODE))
        self.add_node(flow_id, fallback_code["_id"], "append", "say", "Fallback Help", say_config("{{ context.bankDemo.say }}"))

    def _build_transfer_dispatch(self, flow_id: str, flow_ref: str, transfer_code: dict[str, Any]) -> None:
        clarify_if = self.add_node(flow_id, transfer_code["_id"], "append", "if", "If Transfer Clarification Needed", if_config("{{ context.bankDemo.actionRoute }}", "transfer_clarify"))
        clarify_children = self.children(flow_id, clarify_if["_id"])
        clarify_q = self.add_node(flow_id, clarify_children["then"]["_id"], "append", "question", "Transfer Clarification Question", question_config("{{ context.bankDemo.say }}", "transferClarificationAnswer"))
        self.add_node(flow_id, clarify_q["_id"], "append", "goTo", "Retry Transfer After Clarification", goto_config(flow_ref, transfer_code["referenceId"]))

        source_if = self.add_node(flow_id, clarify_children["else"]["_id"], "append", "if", "If Transfer Source Selection Needed", if_config("{{ context.bankDemo.actionRoute }}", "transfer_source"))
        source_children = self.children(flow_id, source_if["_id"])
        source_q = self.add_node(flow_id, source_children["then"]["_id"], "append", "question", "Transfer Source Question", question_config("{{ context.bankDemo.say }}", "transferSourceAnswer"))
        source_code = self.add_node(flow_id, source_q["_id"], "append", "code", "Resolve Transfer Source", code_config(TRANSFER_SOURCE_CODE))
        self.add_node(flow_id, source_code["_id"], "append", "goTo", "Retry Transfer After Source", goto_config(flow_ref, transfer_code["referenceId"]))

        confirm_if = self.add_node(flow_id, source_children["else"]["_id"], "append", "if", "If Transfer Confirmation Ready", if_config("{{ context.bankDemo.actionRoute }}", "confirm"))
        confirm_children = self.children(flow_id, confirm_if["_id"])
        confirm_q = self.add_node(flow_id, confirm_children["then"]["_id"], "append", "question", "Money Movement Confirmation", question_config("{{ context.bankDemo.say }}", "confirmationAnswer"))
        confirm_code = self.add_node(flow_id, confirm_q["_id"], "append", "code", "Execute Simulated Money Movement", code_config(CONFIRMATION_HANDLER_CODE))
        self.add_node(flow_id, confirm_code["_id"], "append", "say", "Money Movement Result", say_config("{{ context.bankDemo.say }}"))
        self.add_node(flow_id, confirm_children["else"]["_id"], "append", "say", "Transfer Message", say_config("{{ context.bankDemo.say }}"))

    def _build_service_dispatch(self, flow_id: str, flow_ref: str, service_code: dict[str, Any]) -> None:
        ask_phone_if = self.add_node(flow_id, service_code["_id"], "append", "if", "If Ask Phone", if_config("{{ context.bankDemo.serviceRoute }}", "ask_phone"))
        phone_children = self.children(flow_id, ask_phone_if["_id"])
        phone_q = self.add_node(flow_id, phone_children["then"]["_id"], "append", "question", "Ask New Phone", question_config("{{ context.bankDemo.say }}", "serviceAnswer"))
        phone_merge = self.add_node(flow_id, phone_q["_id"], "append", "code", "Merge Phone Answer", code_config(SERVICE_ANSWER_CODE))
        self.add_node(flow_id, phone_merge["_id"], "append", "goTo", "Retry Service With Phone", goto_config(flow_ref, service_code["referenceId"]))

        ask_limit_if = self.add_node(flow_id, phone_children["else"]["_id"], "append", "if", "If Ask Credit Limit", if_config("{{ context.bankDemo.serviceRoute }}", "ask_limit"))
        limit_children = self.children(flow_id, ask_limit_if["_id"])
        limit_q = self.add_node(flow_id, limit_children["then"]["_id"], "append", "question", "Ask Credit Limit", question_config("{{ context.bankDemo.say }}", "serviceAnswer"))
        limit_merge = self.add_node(flow_id, limit_q["_id"], "append", "code", "Merge Credit Limit Answer", code_config(SERVICE_ANSWER_CODE))
        self.add_node(flow_id, limit_merge["_id"], "append", "goTo", "Retry Service With Credit Limit", goto_config(flow_ref, service_code["referenceId"]))

        ask_sav_if = self.add_node(flow_id, limit_children["else"]["_id"], "append", "if", "If Ask Savings Contribution", if_config("{{ context.bankDemo.serviceRoute }}", "ask_savings"))
        sav_children = self.children(flow_id, ask_sav_if["_id"])
        sav_q = self.add_node(flow_id, sav_children["then"]["_id"], "append", "question", "Ask Savings Contribution", question_config("{{ context.bankDemo.say }}", "serviceAnswer"))
        sav_merge = self.add_node(flow_id, sav_q["_id"], "append", "code", "Merge Savings Answer", code_config(SERVICE_ANSWER_CODE))
        self.add_node(flow_id, sav_merge["_id"], "append", "goTo", "Retry Service With Savings Amount", goto_config(flow_ref, service_code["referenceId"]))

        confirm_if = self.add_node(flow_id, sav_children["else"]["_id"], "append", "if", "If Service Confirmation", if_config("{{ context.bankDemo.serviceRoute }}", "confirm"))
        confirm_children = self.children(flow_id, confirm_if["_id"])
        confirm_q = self.add_node(flow_id, confirm_children["then"]["_id"], "append", "question", "Service Confirmation", question_config("{{ context.bankDemo.say }}", "confirmationAnswer"))
        confirm_code = self.add_node(flow_id, confirm_q["_id"], "append", "code", "Execute Service Confirmation", code_config(CONFIRMATION_HANDLER_CODE))
        self.add_node(flow_id, confirm_code["_id"], "append", "say", "Service Confirmation Result", say_config("{{ context.bankDemo.say }}"))
        self.add_node(flow_id, confirm_children["else"]["_id"], "append", "say", "Service Result", say_config("{{ context.bankDemo.say }}"))


def main() -> None:
    config = config_from_env()
    client = CognigyClient(config)
    backup = create_backup(client, config, "hebrew-banking-full-flow-upload")
    flow = FullFlowBuilder(client, config).build()
    endpoint_name = unique_name(client, config, "/v2.0/endpoints", ENDPOINT_BASE_NAME)
    endpoint = create_endpoint(client, config, flow, endpoint_name)
    webchat_url = likely_webchat_url(config, endpoint)
    result = {
        "backup": backup,
        "flow": {"name": flow["name"], "_id": flow["_id"], "referenceId": flow["referenceId"]},
        "endpoint": {"name": endpoint["name"], "_id": endpoint["_id"], "URLToken": endpoint.get("URLToken"), "flowId": endpoint.get("flowId")},
        "webchatUrl": webchat_url,
        "note": "Built-out visual Flow with separate Code, If, Say, Question, Go To, and handler nodes.",
    }
    path = DEMO_DIR / "full-flow-upload-result.json"
    path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"Saved full flow upload result to {path}")


if __name__ == "__main__":
    main()
