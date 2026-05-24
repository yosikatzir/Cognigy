#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import json
import os
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from cognigy_repo.backup import create_snapshot_backup
from cognigy_repo.client import CognigyClient
from cognigy_repo.config import Config, load_env_file
from cognigy_repo.exporter import Exporter


load_env_file()

FLOW_BASE_NAME = "Banking - Fake API Banking Service Flow - Simple AI"
FLOW_DESCRIPTION = (
    "A simplified fake banking API flow with deterministic customer ID and passkey "
    "verification, deterministic account isolation, and a lightweight AI layer for "
    "read-only product information."
)
AI_AGENT_NAME = "Fake API Banking Info Bot"
BACKUP_LABEL = "before-simple-fake-api-banking-flow-create"

FAKE_BANKING_API_BASE_URL = os.getenv(
    "FAKE_BANKING_API_BASE_URL",
    "https://wrbat1bp9b.execute-api.us-east-1.amazonaws.com/prod",
).rstrip("/")
FAKE_BANKING_API_KEY = os.getenv(
    "FAKE_BANKING_API_KEY",
    "5rjWqy4852swRF9eDP0soJhdPkHtmI24gOYgLlIx",
)
EXPORT_PACKAGES_AFTER_BUILD = os.getenv(
    "COGNIGY_EXPORT_PACKAGES_AFTER_BUILD",
    "false",
).strip().lower() in {"1", "true", "yes", "on"}

PRODUCT_LABELS_HE = {
    "checking": "חשבון עו״ש",
    "savings": "חיסכון",
    "mortgage": "משכנתא",
    "investments": "השקעות",
    "credit_card": "כרטיס אשראי",
    "foreign_currency": "מטבע חוץ",
}

TEXTS = {
    "ask_customer_id": "שלום, כדי להתחיל אני צריך את מספר הלקוח שלך בן 9 הספרות.",
    "customer_not_found": "לא מצאתי לקוח עם מספר הלקוח הזה. נא לנסות שוב עם מספר לקוח בן 9 ספרות.",
    "ask_passkey": "מצאתי את פרטי הלקוח. נא להזין עכשיו את הקוד האישי שלך.",
    "verification_failed": "הקוד האישי לא תואם לרישומים שלנו. נא לנסות שוב.",
    "account_selection_retry": "לא הצלחתי לזהות באיזה חשבון מדובר. אפשר לענות עם מזהה חשבון בן 6 ספרות או עם שם המוצר. החשבונות הזמינים הם: {accounts}.",
    "product_not_available": "אני יכול למסור מידע רק על המוצרים שיש בחשבון הפעיל. המוצרים הזמינים הם: {products}.",
    "clarify_product": "בחשבון הפעיל יש כמה מוצרים. נא לציין על איזה מוצר תרצה לקבל מידע: {products}.",
}

AI_AGENT_RESOURCE_PAYLOAD = {
    "name": AI_AGENT_NAME,
    "image": "default-avatar:6",
    "imageOptimizedFormat": True,
    "knowledgeReferenceId": None,
    "description": "A lightweight Hebrew banking bot for authenticated account information.",
    "speakingStyle": {
        "formality": "formal",
        "completeness": "concise",
    },
    "voiceConfigs": {
        "ttsVoice": "",
        "ttsLanguage": "",
        "ttsVendor": "none",
        "ttsModel": "",
        "ttsLabel": "",
        "ttsDisableCache": False,
    },
    "enableVoiceConfigs": False,
    "enableAutoLanguageDetection": False,
    "safetySettings": {
        "avoidHarmfulContent": True,
        "avoidUngroundedContent": True,
        "avoidCopyrightInfringements": True,
        "preventJailbreakAndManipulation": True,
    },
    "contactProfilesOption": "completeProfile",
    "contactProfilesSelected": [],
    "instructions": (
        "You are a Hebrew digital banking assistant.\n"
        "Always respond in Hebrew.\n"
        "The Flow already handles customer identification, passkey verification, and account selection deterministically.\n"
        "Only provide information for the active account and only for products on that account.\n"
        "If a product is not on the active account, politely refuse and list the available products.\n"
        "Use the customer's first name when available.\n"
        "Keep answers concise and practical."
    ),
}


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
        "generativeAI_temperature": 0.5,
    }


def if_config(left: str, right: str, operand: str = "eq") -> dict[str, Any]:
    return {
        "condition": {
            "type": "rule",
            "condition": "",
            "rule": {
                "left": left,
                "operand": operand,
                "right": right,
            },
        }
    }


def code_config(source: str) -> dict[str, Any]:
    return {
        "code": source.strip(),
        "hasError": False,
        "transpiled": "",
    }


def http_request_config(
    url: str,
    *,
    context_key: str,
    method: str = "GET",
    payload_json: str = "{}",
) -> dict[str, Any]:
    headers = {
        "Accept": "application/json",
        "x-api-key": FAKE_BANKING_API_KEY,
    }
    return {
        "type": method,
        "url": url,
        "headers": json.dumps(headers, ensure_ascii=False, indent=2),
        "payloadType": "json" if method != "GET" else "text",
        "payloadText": "",
        "payloadJSON": payload_json,
        "payloadFormData": "{}",
        "storeLocation": "context",
        "inputKey": "httprequest",
        "contextKey": context_key,
        "authType": "none",
        "basicConnection": "",
        "apiKeyAuthKeyConnection": "",
        "apiKeyXKeyConnection": "",
        "oAuth2Connection": "",
        "async": False,
        "cache": False,
        "cacheExpiry": 0,
        "timeout": 8000,
        "retryAttempts": 0,
        "storeResponseHeaders": False,
        "allowSelfSigned": False,
        "errorLogging": "none",
        "debugLogging": "none",
        "abortOnError": False,
        "logWarning": "",
    }


def exact_match(items: list[dict[str, Any]], name: str) -> dict[str, Any] | None:
    matches = [item for item in items if item.get("name") == name]
    return matches[0] if matches else None


def tool_answer_config() -> dict[str, Any]:
    return {
        "answer": "{{ context.toolFollowUpInstruction }}",
        "debugToolAnswer": False,
    }


def ai_agent_job_config(ai_agent_reference_id: str) -> dict[str, Any]:
    return {
        "aiAgent": ai_agent_reference_id,
        "llmProviderReferenceId": "default",
        "name": "Simple Fake API Banking Info Router",
        "description": "A lightweight Hebrew AI router for account information after authentication.",
        "instructions": (
            "אתה נציג בנקאי דיגיטלי שפועל בעברית בלבד.\n"
            "- הלקוח כבר זוהה ואומת.\n"
            "- החשבון הפעיל הוא {{ context.selectedAccountDetails.account.account_label }}.\n"
            "- המוצרים הזמינים בחשבון הפעיל הם {{ context.selectedAccountProductKeys }}.\n"
            "- שם הלקוח הפרטי הוא {{ context.customerProfile.first_name }}.\n"
            "- אפשר לענות רק על מידע שקשור לחשבון הפעיל.\n"
            "- אם הלקוח מבקש מידע על מוצר שלא קיים בחשבון הפעיל, יש לסרב בנימוס ולציין אילו מוצרים כן זמינים.\n"
            "- השתמש בכלי account_information_service כדי לקבל נתונים מדויקים על מוצרים, יתרות ועסקאות.\n"
            "- אם בחשבון יש רק מוצר אחד והלקוח לא ציין מוצר, אפשר להניח שהוא מתכוון למוצר היחיד הזה.\n"
            "- תשובות צריכות להיות קצרות, שירותיות וברורות."
        ),
        "toolChoice": "auto",
        "useStrict": False,
        "memoryType": "inherit",
        "selectedProfileFields": "",
        "memoryContextInjection": "[[snippet-eyJ0eXBlIjoiY29udGV4dCIsImxhYmVsIjoiU2hvcnQtVGVybSBNZW1vcnkiLCJzY3JpcHQiOiJjb250ZXh0LnNob3J0VGVybU1lbW9yeSJ9]]",
        "knowledgeSearchBehavior": "onDemand",
        "knowledgeSearchAlwaysWarning": "",
        "knowledgeSearchTags": "",
        "knowledgeSearchTagsFilterOp": "and",
        "knowledgeSearchAiAgentKnowledge": False,
        "knowledgeSearchJobKnowledge": False,
        "knowledgeSearchGenerateSearchPrompt": True,
        "knowledgeSearchTopK": 3,
        "knowledgeSearchJobStore": "",
        "apiVersion": "1.0",
        "timeoutInMs": 8000,
        "maxTokens": 3000,
        "temperature": 0.2,
        "useTextAlternativeForLLM": True,
        "advancedLogging": False,
        "loggingWebhookUrl": "",
        "loggingCustomData": "",
        "loggingHeaders": "{}",
        "conditionForLogging": "",
        "logErrorToSystem": False,
        "storeErrorInInput": True,
        "errorHandling": "continue",
        "errorMessage": "",
        "errorHandlingGotoTarget": "",
        "debugLogTokenCount": False,
        "debugLogSystemPrompt": False,
        "debugLogToolDefinitions": False,
        "debugResult": False,
        "debugConfig": True,
        "debugLogLLMLatency": False,
        "storeLocation": "stream",
        "streamStoreCopyInInput": True,
        "inputKey": "customerInput",
        "contextKey": "simpleAiOutput",
        "outputImmediately": True,
        "streamStopTokens": [".", "!", "?", "\n"],
        "processImages": False,
        "transcriptImageHandling": "minify",
        "voiceSetting": "inheritFromAiAgent",
        "ttsVendor": "",
        "ttsLanguage": "",
        "ttsModel": "",
        "ttsVoice": "",
        "ttsLabel": "",
        "ttsDisableCache": False,
    }


def account_information_tool_config() -> dict[str, Any]:
    return {
        "toolId": "account_information_service",
        "description": (
            "Use this tool for exact account and product information on the active account, "
            "including balances, summaries, available products, and recent transactions."
        ),
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": [
                            "list_products",
                            "account_summary",
                            "product_summary",
                            "recent_transactions",
                        ],
                        "description": "The exact read-only information request.",
                    },
                    "requestSummary": {
                        "type": "string",
                        "description": "A short description of what the customer wants to know.",
                    },
                    "productType": {
                        "type": "string",
                        "description": "Product type when relevant, such as checking, savings, mortgage, investments, credit_card, or foreign_currency.",
                    },
                    "transactionCount": {
                        "type": "integer",
                        "description": "Requested number of recent transactions when relevant.",
                    },
                    "detailFocus": {
                        "type": "string",
                        "description": "Optional focus for the answer, such as balance, due date, interest rate, or holdings.",
                    },
                },
                "required": ["operation", "requestSummary"],
                "additionalProperties": False,
            },
            ensure_ascii=False,
            indent=2,
        ),
        "debugMessage": True,
        "condition": "",
    }


def js_runtime_helpers() -> str:
    return f"""
const productCatalogHe = {json.dumps(PRODUCT_LABELS_HE, ensure_ascii=False, indent=2)};
const uiTexts = {json.dumps(TEXTS, ensure_ascii=False, indent=2)};

function text(key, variables) {{
  const params = variables || {{}};
  let template = uiTexts[key] || "";
  Object.keys(params).forEach((name) => {{
    template = template.replaceAll(`{{${{name}}}}`, String(params[name]));
  }});
  return template;
}}

function normalizeText(value) {{
  return String(value || "")
    .toLowerCase()
    .replace(/[_-]+/g, " ")
    .replace(/[^a-z0-9\\u0590-\\u05ff\\s]/g, " ")
    .replace(/\\s+/g, " ")
    .trim();
}}

function sanitizeDigits(value) {{
  return String(value || "").replace(/\\D+/g, "");
}}

function isValidIsraeliId(rawValue) {{
  const digits = sanitizeDigits(rawValue);
  if (!/^\\d{{9}}$/.test(digits)) {{
    return false;
  }}

  let sum = 0;
  for (let index = 0; index < digits.length; index += 1) {{
    let num = Number(digits[index]) * ((index % 2) + 1);
    if (num > 9) {{
      num -= 9;
    }}
    sum += num;
  }}

  return sum % 10 === 0;
}}

function extractCustomerId(text) {{
  const raw = String(text || "").trim();
  const match = raw.match(/\\b\\d{{9}}\\b/);
  if (match && isValidIsraeliId(match[0])) {{
    return match[0];
  }}
  return "";
}}

function extractAccountId(text) {{
  const raw = String(text || "").trim();
  const match = raw.match(/\\b\\d{{6}}\\b/);
  return match ? match[0] : "";
}}

function productLabel(productKey) {{
  return productCatalogHe[productKey] || productKey;
}}

function joinProducts(productKeys) {{
  return (productKeys || []).map((item) => productLabel(item)).join(", ");
}}

function formatMoney(value, currency) {{
  const numeric = Number(value || 0);
  return `${{numeric.toFixed(2)}} ${{currency || "ILS"}}`;
}}

function formatDate(value) {{
  return String(value || "").trim() || "לא זמין";
}}

function readHttpPayload(source) {{
  if (!source) {{
    return {{}};
  }}
  const candidates = [
    source,
    source.response,
    source.result,
    source.result && source.result.response,
    source.body,
    source.data,
  ].filter(Boolean);

  for (const candidate of candidates) {{
    if (candidate && typeof candidate === "object" && !Array.isArray(candidate)) {{
      return candidate;
    }}
    if (typeof candidate === "string") {{
      try {{
        const parsed = JSON.parse(candidate);
        if (parsed && typeof parsed === "object") {{
          return parsed;
        }}
      }} catch (error) {{
      }}
    }}
  }}
  return {{}};
}}

function buildAccountChoiceLine(accountEntry) {{
  const account = (accountEntry || {{}}).account || {{}};
  const productTypes = account.product_types || [];
  return `${{account.account_id}}: ${{account.account_label}} (${{joinProducts(productTypes)}})`;
}}

function buildAccountOptions(accounts) {{
  return (accounts || []).map((entry) => buildAccountChoiceLine(entry)).join("; ");
}}

function extractAccountSelection(text, accounts) {{
  const raw = String(text || "").trim();
  const accountId = extractAccountId(raw);
  if (accountId) {{
    const byId = (accounts || []).find((entry) => String((((entry || {{}}).account || {{}}).account_id) || "") === accountId);
    if (byId) {{
      return byId;
    }}
  }}

  const normalized = normalizeText(raw);
  if (!normalized) {{
    return null;
  }}

  const productMatches = (accounts || []).filter((entry) => {{
    const productTypes = (((entry || {{}}).account || {{}}).product_types) || [];
    return productTypes.some((productKey) => {{
      const keyText = normalizeText(String(productKey).replaceAll("_", " "));
      const labelText = normalizeText(productLabel(productKey));
      return normalized.includes(keyText) || normalized.includes(labelText);
    }});
  }});
  if (productMatches.length === 1) {{
    return productMatches[0];
  }}

  const labelMatches = (accounts || []).filter((entry) => {{
    const label = normalizeText((((entry || {{}}).account || {{}}).account_label) || "");
    return label && normalized.includes(label);
  }});
  if (labelMatches.length === 1) {{
    return labelMatches[0];
  }}

  return null;
}}

function normalizeProductType(value) {{
  const normalized = normalizeText(value);
  const aliases = {{
    checking: "checking",
    "checking account": "checking",
    "חשבון עוש": "checking",
    "חשבון עו ש": "checking",
    "עו ש": "checking",
    savings: "savings",
    "savings account": "savings",
    "חיסכון": "savings",
    mortgage: "mortgage",
    "משכנתא": "mortgage",
    investments: "investments",
    investment: "investments",
    "השקעות": "investments",
    "credit card": "credit_card",
    "כרטיס אשראי": "credit_card",
    card: "credit_card",
    fx: "foreign_currency",
    "foreign currency": "foreign_currency",
    "מטבע חוץ": "foreign_currency",
  }};
  return aliases[normalized] || "";
}}

function getProductTransactions(product, productKey) {{
  if (!product || typeof product !== "object") {{
    return [];
  }}
  if (Array.isArray(product.transactions)) {{
    return product.transactions;
  }}
  if (Array.isArray(product.recent_transactions)) {{
    return product.recent_transactions;
  }}
  if (productKey === "foreign_currency" && Array.isArray(product.fx_transactions)) {{
    return product.fx_transactions;
  }}
  return [];
}}

function transactionLines(items, currency, limit) {{
  return (items || []).slice(0, limit || 5).map((item) => {{
    const amount = Number(item.amount || item.net_amount || item.gross_amount || 0);
    const itemCurrency = item.currency || currency || "ILS";
    const dateValue = item.value_date || item.trade_date || item.date || item.booked_at || "לא זמין";
    const description = item.description || item.transaction_type || "ללא תיאור";
    return `${{dateValue}} | ${{description}} | ${{formatMoney(amount, itemCurrency)}}`;
  }}).join("; ");
}}

function holdingsLines(items, limit) {{
  return (items || []).slice(0, limit || 3).map((item) => {{
    return `${{item.symbol}}: ${{item.units}} יחידות, שווי ${{formatMoney(item.market_value, "USD")}}`;
  }}).join("; ");
}}

function walletLines(items) {{
  return (items || []).map((item) => `${{item.currency}} ${{Number(item.available_balance || item.balance || 0).toFixed(2)}}`).join("; ");
}}
""".strip()


def bootstrap_code() -> str:
    return """
api.addToContext("conversationLanguage", "he", "simple");
if (typeof context.customerResolved === "undefined") {
  api.addToContext("customerResolved", false, "simple");
}
if (typeof context.authenticated === "undefined") {
  api.addToContext("authenticated", false, "simple");
}
if (typeof context.customerAccounts === "undefined") {
  api.addToContext("customerAccounts", [], "simple");
}
if (typeof context.accountCount === "undefined") {
  api.addToContext("accountCount", 0, "simple");
}
if (typeof context.selectedAccountId === "undefined") {
  api.addToContext("selectedAccountId", "", "simple");
}
if (typeof context.selectedAccountDetails === "undefined") {
  api.addToContext("selectedAccountDetails", null, "simple");
}
if (typeof context.selectedAccountProductKeys === "undefined") {
  api.addToContext("selectedAccountProductKeys", [], "simple");
}
if (typeof context.firstCustomerUtterance === "undefined" && String(input.text || "").trim()) {
  api.addToContext("firstCustomerUtterance", input.text, "simple");
}
""".strip()


def route_code() -> str:
    return f"""
{js_runtime_helpers()}

const currentInput = String(input.text || "").trim();
const candidateCustomerId = extractCustomerId(currentInput);
let nextStep = "ask_customer_id";

if (!context.customerResolved) {{
  nextStep = candidateCustomerId ? "lookup_customer" : "ask_customer_id";
}} else if (!context.authenticated) {{
  nextStep = "verify_passkey";
}} else if (!context.selectedAccountId && Number(context.accountCount || 0) > 1) {{
  nextStep = "process_account_selection";
}} else {{
  nextStep = "ai_ready";
}}

api.addToContext("routingStep", nextStep, "simple");
api.addToContext("lookupCustomerId", candidateCustomerId || String(context.lookupCustomerId || ""), "simple");
""".strip()


def lookup_customer_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.simpleFakeBankingDirectory);
const customer = response.customer || null;
const accounts = response.accounts || [];

if (!customer) {{
  api.addToContext("customerResolved", false, "simple");
  api.addToContext("authenticated", false, "simple");
  api.addToContext("customerProfile", null, "simple");
  api.addToContext("customerAccounts", [], "simple");
  api.addToContext("accountCount", 0, "simple");
  api.addToContext("selectedAccountId", "", "simple");
  api.addToContext("selectedAccountDetails", null, "simple");
  api.addToContext("selectedAccountProductKeys", [], "simple");
  api.addToContext("lookupMessage", text("customer_not_found"), "simple");
}} else {{
  api.addToContext("customerResolved", true, "simple");
  api.addToContext("authenticated", false, "simple");
  api.addToContext("customerProfile", customer, "simple");
  api.addToContext("customerAccounts", accounts, "simple");
  api.addToContext("accountCount", response.account_count || accounts.length, "simple");
  api.addToContext("selectedAccountId", "", "simple");
  api.addToContext("selectedAccountDetails", null, "simple");
  api.addToContext("selectedAccountProductKeys", [], "simple");
  api.addToContext(
    "lookupMessage",
    `שלום ${{customer.first_name || "לך"}}. ${{text("ask_passkey")}}`,
    "simple"
  );
}}
""".strip()


def verify_passkey_code() -> str:
    return f"""
{js_runtime_helpers()}

const customer = context.customerProfile || {{}};
const accounts = context.customerAccounts || [];
const enteredPasskey = String(input.text || "").trim();
const expectedPasskey = String(customer.personal_passkey || "").trim();

if (!expectedPasskey || enteredPasskey !== expectedPasskey) {{
  api.addToContext("verificationOutcome", "failed", "simple");
  api.addToContext("verificationMessage", text("verification_failed"), "simple");
}} else if (accounts.length > 1) {{
  api.addToContext("authenticated", true, "simple");
  api.addToContext("verificationOutcome", "awaiting_account_selection", "simple");
  api.addToContext(
    "verificationMessage",
    `האימות הושלם. עכשיו נא לבחור את החשבון שעליו אתה מתקשר. אפשר לענות עם מזהה חשבון בן 6 ספרות או עם שם המוצר. החשבונות הזמינים הם: ${{buildAccountOptions(accounts)}}.`,
    "simple"
  );
}} else {{
  const selectedAccount = accounts[0] || null;
  const productKeys = selectedAccount ? Object.keys(selectedAccount.products || {{}}) : [];
  api.addToContext("authenticated", true, "simple");
  api.addToContext("selectedAccountId", selectedAccount ? String(selectedAccount.account.account_id || "") : "", "simple");
  api.addToContext("selectedAccountDetails", selectedAccount, "simple");
  api.addToContext("selectedAccountProductKeys", productKeys, "simple");
  api.addToContext("verificationOutcome", "account_ready", "simple");
  api.addToContext(
    "verificationMessage",
    `האימות הושלם. נעבוד עם החשבון ${{selectedAccount ? selectedAccount.account.account_label : "הפעיל"}}. המוצרים הזמינים בחשבון הם: ${{joinProducts(productKeys)}}.`,
    "simple"
  );
}}
""".strip()


def account_selection_code() -> str:
    return f"""
{js_runtime_helpers()}

const accounts = context.customerAccounts || [];
const selectedAccount = extractAccountSelection(input.text, accounts);

if (!selectedAccount) {{
  api.addToContext("accountSelectionResolved", false, "simple");
  api.addToContext(
    "accountSelectionMessage",
    text("account_selection_retry", {{
      accounts: buildAccountOptions(accounts),
    }}),
    "simple"
  );
}} else {{
  const productKeys = Object.keys(selectedAccount.products || {{}});
  api.addToContext("accountSelectionResolved", true, "simple");
  api.addToContext("selectedAccountId", String(selectedAccount.account.account_id || ""), "simple");
  api.addToContext("selectedAccountDetails", selectedAccount, "simple");
  api.addToContext("selectedAccountProductKeys", productKeys, "simple");
  api.addToContext(
    "accountSelectionMessage",
    `מעולה. נעבוד עם החשבון ${{selectedAccount.account.account_label}}. המוצרים הזמינים בחשבון הזה הם: ${{joinProducts(productKeys)}}.`,
    "simple"
  );
}}
""".strip()


def prepare_ai_input_code() -> str:
    return """
input.customerInput = input.text || "";
""".strip()


def account_info_preflight_code() -> str:
    return f"""
{js_runtime_helpers()}

const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
const selectedAccount = context.selectedAccountDetails || {{}};
const availableProducts = Object.keys(selectedAccount.products || {{}});
let requestedProduct = normalizeProductType(toolArgs.productType || "");

if (!requestedProduct && availableProducts.length === 1) {{
  requestedProduct = availableProducts[0];
}}

api.addToContext("resolvedInfoToolArgs", {{
  operation: String(toolArgs.operation || "").trim(),
  requestSummary: String(toolArgs.requestSummary || "").trim(),
  productType: requestedProduct,
  transactionCount: Number(toolArgs.transactionCount || 5),
  detailFocus: String(toolArgs.detailFocus || "").trim(),
}}, "simple");

if (requestedProduct && !availableProducts.includes(requestedProduct)) {{
  api.addToContext("toolDecision", "respond", "simple");
  api.addToContext(
    "toolResponseMessage",
    text("product_not_available", {{
      products: joinProducts(availableProducts),
    }}),
    "simple"
  );
}} else if (!requestedProduct && ["product_summary", "recent_transactions"].includes(String(toolArgs.operation || "").trim()) && availableProducts.length > 1) {{
  api.addToContext("toolDecision", "respond", "simple");
  api.addToContext(
    "toolResponseMessage",
    text("clarify_product", {{
      products: joinProducts(availableProducts),
    }}),
    "simple"
  );
}} else {{
  api.addToContext("toolDecision", "execute", "simple");
}}
""".strip()


def account_info_execution_code() -> str:
    return f"""
{js_runtime_helpers()}

const selectedAccount = context.selectedAccountDetails || {{}};
const account = selectedAccount.account || {{}};
const products = selectedAccount.products || {{}};
const availableProducts = Object.keys(products);
const toolArgs = context.resolvedInfoToolArgs || {{}};
const operation = String(toolArgs.operation || "").trim();
const productKey = String(toolArgs.productType || "").trim();
const product = products[productKey] || {{}};
const currency = account.currency || product.primary_currency || "ILS";
const firstName = ((context.customerProfile || {{}}).first_name || "").trim();
const transactionCount = Math.max(1, Math.min(10, Number(toolArgs.transactionCount || 5)));
let message = "";

switch (operation) {{
  case "list_products":
    message = `בחשבון ${{account.account_label || "הפעיל"}} זמינים המוצרים הבאים: ${{joinProducts(availableProducts)}}.`;
    break;
  case "account_summary":
    message = `סיכום החשבון: ${{account.account_label || "ללא שם"}}, מזהה חשבון ${{account.account_id || "לא זמין"}}, מטבע בסיס ${{account.currency || "ILS"}}, והמוצרים הזמינים הם ${{joinProducts(availableProducts)}}.`;
    break;
  case "recent_transactions": {{
    const transactions = getProductTransactions(product, productKey);
    message = `אלה ${{transactionCount}} העסקאות האחרונות עבור ${{productLabel(productKey)}}: ${{transactionLines(transactions, currency, transactionCount)}}.`;
    break;
  }}
  case "product_summary":
  default:
    switch (productKey) {{
      case "checking":
        message = `ב${{productLabel(productKey)}} היתרה הנוכחית היא ${{formatMoney(product.current_balance, currency)}}, היתרה הזמינה היא ${{formatMoney(product.available_balance, currency)}}, ומסגרת האוברדרפט היא ${{formatMoney(product.overdraft_limit, currency)}}.`;
        break;
      case "savings":
        message = `ב${{productLabel(productKey)}} היתרה היא ${{formatMoney(product.current_balance, currency)}}, הריבית היא ${{product.interest_rate || 0}} אחוז, היעד הוא ${{product.goal_name || "לא הוגדר"}}, והפקדה חודשית היא ${{formatMoney(product.monthly_contribution, currency)}}.`;
        break;
      case "mortgage":
        message = `ב${{productLabel(productKey)}} יתרת הקרן היא ${{formatMoney(product.outstanding_principal, currency)}}, התשלום החודשי הוא ${{formatMoney(product.monthly_payment, currency)}}, מועד התשלום הבא הוא ${{formatDate(product.next_payment_date)}}, והריבית היא ${{product.interest_rate || 0}} אחוז.`;
        break;
      case "investments":
        message = `ב${{productLabel(productKey)}} שווי התיק הוא ${{formatMoney(product.portfolio_value, currency)}}, יתרת המזומן היא ${{formatMoney(product.cash_position, currency)}}, רמת הסיכון היא ${{product.risk_level || "לא זמינה"}}, וההחזקות המרכזיות הן: ${{holdingsLines(product.holdings, 3)}}.`;
        break;
      case "credit_card":
        message = `ב${{productLabel(productKey)}} מסגרת האשראי היא ${{formatMoney(product.credit_limit, currency)}}, החיוב הנוכחי הוא ${{formatMoney(product.current_balance, currency)}}, האשראי הזמין הוא ${{formatMoney(product.available_credit, currency)}}, ומועד התשלום הבא הוא ${{formatDate(product.payment_due_date)}}.`;
        break;
      case "foreign_currency":
        message = `ב${{productLabel(productKey)}} היתרות בארנקים הן: ${{walletLines(product.fx_wallets)}}. עסקת המט"ח האחרונה הייתה בתאריך ${{formatDate((product.last_fx_trade || {{}}).trade_date)}}.`;
        break;
      default:
        message = `אני יכול למסור מידע על המוצרים הבאים בלבד: ${{joinProducts(availableProducts)}}.`;
        break;
    }}
    break;
}}

api.addToContext("toolResponseMessage", message, "simple");
api.addToContext(
  "toolFollowUpInstruction",
  "מידע דטרמיניסטי כבר נשלח. בעברית, בשורה אחת קצרה, שאל מה עוד הלקוח צריך לגבי החשבון הפעיל.",
  "simple"
);
""".strip()


class FlowBuilder:
    def __init__(self, client: CognigyClient, config: Config) -> None:
        self.client = client
        self.config = config

    def node_payload(
        self,
        node_type: str,
        label: str,
        config: dict[str, Any] | None = None,
        *,
        extension: str = "@cognigy/basic-nodes",
        comment: str = "",
        comment_color: str = "",
        is_entry_point: bool = False,
        is_disabled: bool = False,
    ) -> dict[str, Any]:
        return {
            "type": node_type,
            "extension": extension,
            "label": label,
            "comment": comment,
            "commentColor": comment_color,
            "isEntryPoint": is_entry_point,
            "isDisabled": is_disabled,
            "config": config or {},
            "mock": {"isEnabled": False, "code": ""},
        }

    def create_node(
        self,
        flow_id: str,
        target_id: str,
        mode: str,
        node_type: str,
        label: str,
        config: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        payload = self.node_payload(node_type, label, config)
        payload["target"] = target_id
        payload["mode"] = mode
        return self.client.post(f"/v2.0/flows/{flow_id}/chart/nodes", json=payload)

    def update_node(
        self,
        flow_id: str,
        node_id: str,
        label: str,
        config: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        payload = {
            "label": label,
            "comment": "",
            "commentColor": "",
            "isEntryPoint": False,
            "isDisabled": False,
            "config": config or {},
            "mock": {"isEnabled": False, "code": ""},
        }
        return self.client.patch(f"/v2.0/flows/{flow_id}/chart/nodes/{node_id}", json=payload)

    def get_chart(self, flow_id: str) -> dict[str, Any]:
        return self.client.get(f"/v2.0/flows/{flow_id}/chart")

    def get_node(self, flow_id: str, node_id: str) -> dict[str, Any]:
        return self.client.get(f"/v2.0/flows/{flow_id}/chart/nodes/{node_id}")

    def relation_children(self, flow_id: str, parent_node_id: str) -> list[dict[str, Any]]:
        chart = self.get_chart(flow_id)
        relation = next(rel for rel in chart["relations"] if rel["node"] == parent_node_id)
        return [self.get_node(flow_id, child_id) for child_id in relation["children"]]

    def unique_flow_name(self, base_name: str) -> str:
        flows = self.client.get_all("/v2.0/flows", params={"projectId": self.config.project_id, "filter": base_name})
        if not exact_match(flows, base_name):
            return base_name

        suffix = 2
        while True:
            candidate = f"{base_name} {suffix}"
            if not exact_match(flows, candidate):
                return candidate
            suffix += 1

    def upsert_ai_agent(self) -> dict[str, Any]:
        ai_agents = self.client.get_all("/v2.0/aiagents", params={"projectId": self.config.project_id, "filter": AI_AGENT_NAME})
        existing = exact_match(ai_agents, AI_AGENT_NAME)
        if existing:
            self.client.patch(f"/v2.0/aiagents/{existing['_id']}", json=AI_AGENT_RESOURCE_PAYLOAD)
            return self.client.get(f"/v2.0/aiagents/{existing['_id']}")

        payload = dict(AI_AGENT_RESOURCE_PAYLOAD)
        payload["projectId"] = self.config.project_id
        return self.client.post("/v2.0/aiagents", json=payload)

    def create_flow(self) -> dict[str, Any]:
        flow_name = self.unique_flow_name(FLOW_BASE_NAME)
        return self.client.post(
            "/v2.0/flows",
            json={
                "name": flow_name,
                "description": FLOW_DESCRIPTION,
                "context": {},
                "attachedFlows": [],
                "attachedLexicons": [],
                "img": "",
                "projectId": self.config.project_id,
            },
        )

    def build(self) -> dict[str, Any]:
        ai_agent = self.upsert_ai_agent()
        flow = self.create_flow()
        flow_id = flow["_id"]

        initial_nodes = self.client.get_all(f"/v2.0/flows/{flow_id}/chart/nodes")
        start = next(node for node in initial_nodes if node["type"] == "start")

        bootstrap = self.create_node(
            flow_id,
            start["_id"],
            "append",
            "code",
            "Bootstrap Simple Fake Banking Session",
            code_config(bootstrap_code()),
        )
        route = self.create_node(
            flow_id,
            bootstrap["_id"],
            "append",
            "code",
            "Route Simple Conversation State",
            code_config(route_code()),
        )

        ai_ready_if = self.create_node(
            flow_id,
            route["_id"],
            "append",
            "if",
            "If AI Ready",
            if_config("{{ context.routingStep }}", "ai_ready"),
        )
        ai_ready_children = {node["type"]: node for node in self.relation_children(flow_id, ai_ready_if["_id"])}
        ai_ready_then = ai_ready_children["then"]
        ai_ready_else = ai_ready_children["else"]

        prepare_ai = self.create_node(
            flow_id,
            ai_ready_then["_id"],
            "append",
            "code",
            "Prepare AI Input",
            code_config(prepare_ai_input_code()),
        )
        ai_job = self.create_node(
            flow_id,
            prepare_ai["_id"],
            "append",
            "aiAgentJob",
            "Simple Fake API Banking AI",
            ai_agent_job_config(ai_agent["referenceId"]),
        )

        account_selection_if = self.create_node(
            flow_id,
            ai_ready_else["_id"],
            "append",
            "if",
            "If Awaiting Account Selection",
            if_config("{{ context.routingStep }}", "process_account_selection"),
        )
        account_selection_children = {
            node["type"]: node for node in self.relation_children(flow_id, account_selection_if["_id"])
        }
        account_selection_then = account_selection_children["then"]
        account_selection_else = account_selection_children["else"]

        process_account_selection = self.create_node(
            flow_id,
            account_selection_then["_id"],
            "append",
            "code",
            "Process Account Selection",
            code_config(account_selection_code()),
        )
        account_selected_if = self.create_node(
            flow_id,
            process_account_selection["_id"],
            "append",
            "if",
            "If Account Selection Resolved",
            if_config("{{ context.accountSelectionResolved }}", "true"),
        )
        account_selected_children = {
            node["type"]: node for node in self.relation_children(flow_id, account_selected_if["_id"])
        }
        account_selected_then = account_selected_children["then"]
        account_selected_else = account_selected_children["else"]
        self.create_node(
            flow_id,
            account_selected_then["_id"],
            "append",
            "say",
            "Account Selection Success Message",
            say_config("{{ context.accountSelectionMessage }}"),
        )
        self.create_node(
            flow_id,
            account_selected_else["_id"],
            "append",
            "say",
            "Account Selection Retry Message",
            say_config("{{ context.accountSelectionMessage }}"),
        )

        verify_if = self.create_node(
            flow_id,
            account_selection_else["_id"],
            "append",
            "if",
            "If Awaiting Passkey Verification",
            if_config("{{ context.routingStep }}", "verify_passkey"),
        )
        verify_children = {node["type"]: node for node in self.relation_children(flow_id, verify_if["_id"])}
        verify_then = verify_children["then"]
        verify_else = verify_children["else"]

        verify_code = self.create_node(
            flow_id,
            verify_then["_id"],
            "append",
            "code",
            "Verify Customer Passkey",
            code_config(verify_passkey_code()),
        )
        verify_success_if = self.create_node(
            flow_id,
            verify_code["_id"],
            "append",
            "if",
            "If Verification Failed",
            if_config("{{ context.verificationOutcome }}", "failed"),
        )
        verify_success_children = {
            node["type"]: node for node in self.relation_children(flow_id, verify_success_if["_id"])
        }
        verify_failed_then = verify_success_children["then"]
        verify_success_else = verify_success_children["else"]
        self.create_node(
            flow_id,
            verify_failed_then["_id"],
            "append",
            "say",
            "Verification Failed Message",
            say_config("{{ context.verificationMessage }}"),
        )
        self.create_node(
            flow_id,
            verify_success_else["_id"],
            "append",
            "say",
            "Verification Success Message",
            say_config("{{ context.verificationMessage }}"),
        )

        lookup_if = self.create_node(
            flow_id,
            verify_else["_id"],
            "append",
            "if",
            "If Customer ID Available",
            if_config("{{ context.routingStep }}", "lookup_customer"),
        )
        lookup_children = {node["type"]: node for node in self.relation_children(flow_id, lookup_if["_id"])}
        lookup_then = lookup_children["then"]
        lookup_else = lookup_children["else"]

        lookup_request = self.create_node(
            flow_id,
            lookup_then["_id"],
            "append",
            "httpRequest",
            "Load Customer From Fake Banking API",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/customers/{{{{ context.lookupCustomerId }}}}",
                context_key="simpleFakeBankingDirectory",
            ),
        )
        lookup_result = self.create_node(
            flow_id,
            lookup_request["_id"],
            "append",
            "code",
            "Process Customer Lookup Result",
            code_config(lookup_customer_result_code()),
        )
        self.create_node(
            flow_id,
            lookup_result["_id"],
            "append",
            "say",
            "Lookup Result Message",
            say_config("{{ context.lookupMessage }}"),
        )
        self.create_node(
            flow_id,
            lookup_else["_id"],
            "append",
            "say",
            "Ask Customer ID Message",
            say_config(TEXTS["ask_customer_id"]),
        )

        ai_job_children = {node["type"]: node for node in self.relation_children(flow_id, ai_job["_id"])}
        default_node = ai_job_children["aiAgentJobDefault"]
        tool_node = ai_job_children["aiAgentJobTool"]
        self.update_node(flow_id, default_node["_id"], "Default", {})
        self.update_node(flow_id, tool_node["_id"], "Tool", account_information_tool_config())

        tool_preflight = self.create_node(
            flow_id,
            tool_node["_id"],
            "append",
            "code",
            "Preflight Account Information Request",
            code_config(account_info_preflight_code()),
        )
        tool_execute_if = self.create_node(
            flow_id,
            tool_preflight["_id"],
            "append",
            "if",
            "If Execute Account Information Tool",
            if_config("{{ context.toolDecision }}", "execute"),
        )
        tool_execute_children = {
            node["type"]: node for node in self.relation_children(flow_id, tool_execute_if["_id"])
        }
        tool_execute_then = tool_execute_children["then"]
        tool_execute_else = tool_execute_children["else"]

        tool_execute = self.create_node(
            flow_id,
            tool_execute_then["_id"],
            "append",
            "code",
            "Execute Account Information Tool",
            code_config(account_info_execution_code()),
        )
        tool_result_say = self.create_node(
            flow_id,
            tool_execute["_id"],
            "append",
            "say",
            "Account Information Result",
            say_config("{{ context.toolResponseMessage }}"),
        )
        self.create_node(
            flow_id,
            tool_result_say["_id"],
            "append",
            "aiAgentToolAnswer",
            "Account Information Follow Up",
            tool_answer_config(),
        )

        tool_reply_say = self.create_node(
            flow_id,
            tool_execute_else["_id"],
            "append",
            "say",
            "Account Information Clarification",
            say_config("{{ context.toolResponseMessage }}"),
        )
        self.create_node(
            flow_id,
            tool_reply_say["_id"],
            "append",
            "aiAgentToolAnswer",
            "Account Information Clarification Follow Up",
            tool_answer_config(),
        )

        return {
            "ai_agent": ai_agent,
            "flow": flow,
            "ai_job_node": ai_job,
        }


def main() -> None:
    config = Config.from_env()
    client = CognigyClient(config)

    backup = create_snapshot_backup(client, config, BACKUP_LABEL)
    builder = FlowBuilder(client, config)
    result = builder.build()

    exporter = Exporter(client, config)
    exporter.export_all(include_packages=EXPORT_PACKAGES_AFTER_BUILD)

    print(f"Backup snapshot: {backup['zip_path']}")
    print(f"AI Agent: {result['ai_agent']['name']} ({result['ai_agent']['_id']})")
    print(f"Flow: {result['flow']['name']} ({result['flow']['_id']})")
    print(f"Flow referenceId: {result['flow']['referenceId']}")
    print(f"AI Agent job node: {result['ai_job_node']['referenceId']}")
    print(f"Packages exported after build: {EXPORT_PACKAGES_AFTER_BUILD}")


if __name__ == "__main__":
    main()
