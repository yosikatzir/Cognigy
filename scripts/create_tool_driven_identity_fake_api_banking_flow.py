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

FLOW_BASE_NAME = "Banking - Fake API Banking Service Flow - Tool Driven Identity"
FLOW_DESCRIPTION = (
    "AI-first fake banking flow where customer lookup, passkey verification, and account isolation "
    "are exposed as AI-callable tools while product data remains minimally retrieved on demand."
)
AI_AGENT_NAME = "Fake API Banking Tool-Driven Identity Bot"
BACKUP_LABEL = "before-tool-driven-identity-fake-api-banking-flow-create"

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

LOCALE_TEXTS = {
    "he-IL": {
        "ask_customer_id": "כדי להמשיך אני צריך את מספר הלקוח או תעודת הזהות שלך בן 9 הספרות.",
        "customer_not_found": "לא מצאתי לקוח עם המספר הזה. נא לנסות שוב עם מספר תקין בן 9 ספרות.",
        "ask_passkey": "מצאתי את הפרופיל של {name}. עכשיו נא להזין את הקוד האישי שלך.",
        "verification_failed": "הקוד האישי לא תואם לרישומים שלנו. נא לנסות שוב.",
        "verify_first": "לפני שנמשיך אני צריך לאמת אותך עם הקוד האישי שלך.",
        "select_account": "יש ללקוח יותר מחשבון אחד. נא לציין את מספר החשבון בן 6 הספרות שעליו אתה מתקשר: {accounts}.",
        "select_account_retry": "לא הצלחתי לזהות את החשבון המבוקש. נא לענות עם אחד ממספרי החשבון הבאים: {accounts}.",
        "no_accounts": "האימות הושלם, אבל לא נמצאו חשבונות משויכים ללקוח הזה.",
        "service_needs_account": "לפני מתן מידע בנקאי צריך לבודד חשבון אחד.",
    },
    "en-US": {
        "ask_customer_id": "To continue, I need your 9-digit customer ID or national ID.",
        "customer_not_found": "I could not find a customer with that number. Please try again with a valid 9-digit ID.",
        "ask_passkey": "I found the profile for {name}. Please enter your personal passkey.",
        "verification_failed": "The passkey does not match our records. Please try again.",
        "verify_first": "Before we continue, I need to verify you with your personal passkey.",
        "select_account": "There is more than one account. Please tell me which 6-digit account number you are calling about: {accounts}.",
        "select_account_retry": "I could not identify the requested account. Please reply with one of these account numbers: {accounts}.",
        "no_accounts": "Verification is complete, but I could not find any accounts linked to this customer.",
        "service_needs_account": "Before I provide banking information, I need to isolate one account.",
    },
    "ar-IL": {
        "ask_customer_id": "للمتابعة أحتاج إلى رقم العميل أو رقم الهوية المكون من 9 أرقام.",
        "customer_not_found": "لم أتمكن من العثور على عميل بهذا الرقم. يرجى المحاولة مرة أخرى باستخدام رقم صحيح مكون من 9 أرقام.",
        "ask_passkey": "تم العثور على ملف {name}. الرجاء إدخال رمز المرور الشخصي.",
        "verification_failed": "رمز المرور لا يطابق سجلاتنا. الرجاء المحاولة مرة أخرى.",
        "verify_first": "قبل أن نتابع أحتاج إلى التحقق منك باستخدام رمز المرور الشخصي.",
        "select_account": "يوجد أكثر من حساب واحد. الرجاء تحديد رقم الحساب المكون من 6 أرقام الذي تتصل بشأنه: {accounts}.",
        "select_account_retry": "لم أتمكن من تحديد الحساب المطلوب. الرجاء الرد بأحد أرقام الحسابات التالية: {accounts}.",
        "no_accounts": "اكتملت عملية التحقق، لكن لم يتم العثور على حسابات مرتبطة بهذا العميل.",
        "service_needs_account": "قبل تقديم معلومات مصرفية، أحتاج إلى عزل حساب واحد.",
    },
    "ru-RU": {
        "ask_customer_id": "Чтобы продолжить, мне нужен ваш 9-значный номер клиента или номер удостоверения личности.",
        "customer_not_found": "Я не нашел клиента с таким номером. Пожалуйста, попробуйте еще раз, указав корректный 9-значный номер.",
        "ask_passkey": "Я нашел профиль клиента {name}. Теперь введите ваш персональный код.",
        "verification_failed": "Персональный код не совпадает с нашими данными. Пожалуйста, попробуйте еще раз.",
        "verify_first": "Прежде чем продолжить, мне нужно подтвердить вашу личность с помощью персонального кода.",
        "select_account": "У клиента несколько счетов. Укажите 6-значный номер счета, по которому вы обращаетесь: {accounts}.",
        "select_account_retry": "Я не смог определить нужный счет. Ответьте одним из следующих номеров счета: {accounts}.",
        "no_accounts": "Проверка завершена, но я не нашел счетов, связанных с этим клиентом.",
        "service_needs_account": "Прежде чем предоставить банковскую информацию, мне нужно определить один счет.",
    },
}

AI_AGENT_RESOURCE_PAYLOAD = {
    "name": AI_AGENT_NAME,
    "image": "default-avatar:6",
    "imageOptimizedFormat": True,
    "knowledgeReferenceId": None,
    "description": "An AI-first fake banking assistant with tool-driven identity, verification, and account isolation.",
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
        "You are a digital banking assistant.\n"
        "Before the customer profile is resolved, speak in Hebrew.\n"
        "After the profile is resolved, always respond in the locale stored in context.conversationLocale.\n"
        "Use the customer's first name naturally when available.\n"
        "Do not invent banking data.\n"
        "Use tools for customer lookup, passkey confirmation, account isolation, and exact account data."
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


def banking_ai_job_config(ai_agent_reference_id: str) -> dict[str, Any]:
    return {
        "aiAgent": ai_agent_reference_id,
        "llmProviderReferenceId": "default",
        "name": "Tool-Driven Identity Banking AI",
        "description": "Single AI orchestration layer that uses tools for lookup, passkey verification, account isolation, and service data.",
        "instructions": (
            "You are the only banking assistant in this flow.\n"
            "- Before the customer profile is resolved, speak in Hebrew.\n"
            "- After the profile is resolved, always reply in {{ context.conversationLocale }}.\n"
            "- The customer's first message was: {{ context.firstCustomerUtterance }}.\n"
            "- The current stored request is: {{ context.pendingServiceRequest }}.\n"
            "- Current state: customerResolved={{ context.customerResolved }}, authenticated={{ context.authenticated }}, selectedAccountId={{ context.selectedAccountId }}, selectedAccountProducts={{ context.selectedAccountProducts }}.\n"
            "- First understand the customer's banking need.\n"
            "- When you need a customer profile, call retrieve_customer_profile.\n"
            "- When you need to confirm the passkey, call confirm_customer_passkey.\n"
            "- When you need to isolate one account, call isolate_customer_account.\n"
            "- Only after one account is isolated may you call minimal_account_service for banking data.\n"
            "- Whenever you call retrieve_customer_profile, confirm_customer_passkey, or isolate_customer_account, include requestSummary with the customer's core request.\n"
            "- If the customer mentioned a product, include requestedProduct when relevant.\n"
            "- If the tool tells you to ask for missing data, ask exactly for that and wait for the answer.\n"
            "- Do not provide account-specific information before passkey confirmation and account isolation are complete.\n"
            "- Use the customer's first name naturally after it becomes available.\n"
            "- Keep responses concise and practical."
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
        "contextKey": "toolDrivenIdentityAiOutput",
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


def customer_lookup_tool_config() -> dict[str, Any]:
    return {
        "toolId": "retrieve_customer_profile",
        "description": (
            "Resolve the customer's minimal profile by 9-digit customer ID or national ID. "
            "This stores only the customer's name, preferred language, phone number, email, and passkey."
        ),
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": {
                    "customerId": {
                        "type": "string",
                        "description": "The 9-digit customer ID or Israeli national ID.",
                    },
                    "requestSummary": {
                        "type": "string",
                        "description": "A concise summary of the customer's banking request.",
                    },
                    "requestedProduct": {
                        "type": "string",
                        "description": "Optional product hint such as checking, savings, mortgage, investments, credit_card, or foreign_currency.",
                    },
                },
                "additionalProperties": False,
            },
            ensure_ascii=False,
            indent=2,
        ),
        "debugMessage": True,
        "condition": "",
    }


def passkey_tool_config() -> dict[str, Any]:
    return {
        "toolId": "confirm_customer_passkey",
        "description": "Verify the customer's passkey deterministically against the stored profile.",
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": {
                    "passkey": {
                        "type": "string",
                        "description": "The customer's personal passkey.",
                    },
                    "requestSummary": {
                        "type": "string",
                        "description": "A concise summary of the customer's banking request.",
                    },
                    "requestedProduct": {
                        "type": "string",
                        "description": "Optional product hint such as checking, savings, mortgage, investments, credit_card, or foreign_currency.",
                    },
                },
                "additionalProperties": False,
            },
            ensure_ascii=False,
            indent=2,
        ),
        "debugMessage": True,
        "condition": "",
    }


def account_isolation_tool_config() -> dict[str, Any]:
    return {
        "toolId": "isolate_customer_account",
        "description": (
            "Load the customer's account directory after verification, isolate one active account, "
            "and load the owned product list for that account."
        ),
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": {
                    "requestedAccountId": {
                        "type": "string",
                        "description": "The 6-digit account number if the customer already named it.",
                    },
                    "accountSelectionText": {
                        "type": "string",
                        "description": "The raw customer answer when choosing among multiple accounts.",
                    },
                    "requestSummary": {
                        "type": "string",
                        "description": "A concise summary of the customer's banking request.",
                    },
                    "requestedProduct": {
                        "type": "string",
                        "description": "Optional product hint such as checking, savings, mortgage, investments, credit_card, or foreign_currency.",
                    },
                },
                "additionalProperties": False,
            },
            ensure_ascii=False,
            indent=2,
        ),
        "debugMessage": True,
        "condition": "",
    }


def account_information_tool_config() -> dict[str, Any]:
    return {
        "toolId": "minimal_account_service",
        "description": (
            "Retrieve exact information only for products on the isolated account. "
            "Supports listing owned products, product summaries, and recent transactions."
        ),
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": [
                            "list_owned_products",
                            "product_summary",
                            "recent_transactions",
                        ],
                        "description": "The exact information request to execute.",
                    },
                    "requestSummary": {
                        "type": "string",
                        "description": "A concise summary of the customer's banking request.",
                    },
                    "productType": {
                        "type": "string",
                        "description": "Canonical product key when relevant.",
                    },
                    "transactionCount": {
                        "type": "integer",
                        "description": "Requested number of recent transactions when relevant.",
                    },
                    "detailFocus": {
                        "type": "string",
                        "description": "Optional focus such as balance, due date, interest rate, holdings, or limit.",
                    },
                },
                "required": ["operation"],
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
const localeTexts = {json.dumps(LOCALE_TEXTS, ensure_ascii=False, indent=2)};

function normalizeLocale(value) {{
  const raw = String(value || "").trim().toLowerCase();
  if (!raw) {{
    return "he-IL";
  }}
  if (raw === "he" || raw.startsWith("he-")) {{
    return "he-IL";
  }}
  if (raw === "en" || raw.startsWith("en-")) {{
    return "en-US";
  }}
  if (raw === "ar" || raw.startsWith("ar-")) {{
    return "ar-IL";
  }}
  if (raw === "ru" || raw.startsWith("ru-")) {{
    return "ru-RU";
  }}
  return "he-IL";
}}

function conversationLocale() {{
  return normalizeLocale(
    (context.customerProfile && context.customerProfile.preferred_language) ||
    context.conversationLocale ||
    "he-IL"
  );
}}

function text(key, variables, localeOverride) {{
  const params = variables || {{}};
  const locale = normalizeLocale(localeOverride || conversationLocale());
  const table = localeTexts[locale] || localeTexts["he-IL"] || {{}};
  let template = table[key] || "";
  Object.keys(params).forEach((name) => {{
    template = template.replaceAll(`{{${{name}}}}`, String(params[name]));
  }});
  return template;
}}

function normalizeText(value) {{
  return String(value || "")
    .toLowerCase()
    .replace(/[_-]+/g, " ")
    .replace(/[^a-z0-9\\u0590-\\u05ff\\u0600-\\u06ff\\u0400-\\u04ff\\s]/g, " ")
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

function extractCustomerId(value) {{
  const raw = String(value || "").trim();
  const match = raw.match(/\\b\\d{{9}}\\b/);
  if (match && isValidIsraeliId(match[0])) {{
    return match[0];
  }}
  return "";
}}

function extractAccountId(value) {{
  const raw = String(value || "").trim();
  const match = raw.match(/\\b\\d{{6}}\\b/);
  return match ? match[0] : "";
}}

function extractPasskey(value) {{
  const raw = String(value || "").trim();
  if (/^[A-Za-z]+-\\d{{4}}$/i.test(raw) || /^\\d{{4}}$/.test(raw)) {{
    return raw;
  }}
  return "";
}}

function normalizeProductType(value) {{
  const normalized = normalizeText(value);
  const aliases = {{
    checking: "checking",
    "checking account": "checking",
    "current account": "checking",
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
    card: "credit_card",
    "כרטיס אשראי": "credit_card",
    fx: "foreign_currency",
    "foreign currency": "foreign_currency",
    "מטבע חוץ": "foreign_currency",
  }};
  return aliases[normalized] || "";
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

function displayName(profile) {{
  const item = profile || {{}};
  const firstName = String(item.first_name || "").trim();
  const fullName = String(item.full_name || "").trim();
  return firstName || fullName || "the customer";
}}

function rememberRequest(toolArgs) {{
  const requestSummary = String(toolArgs.requestSummary || context.pendingServiceRequest || "").trim();
  if (requestSummary) {{
    api.addToContext("pendingServiceRequest", requestSummary, "simple");
  }}
  const productHint = normalizeProductType(toolArgs.requestedProduct || context.pendingRequestedProductHint || "");
  if (productHint) {{
    api.addToContext("pendingRequestedProductHint", productHint, "simple");
  }}
}}

function minimalCustomerProfile(customer) {{
  if (!customer || typeof customer !== "object") {{
    return null;
  }}
  const fullName = String(
    customer.full_name ||
    [customer.first_name || "", customer.last_name || ""].join(" ").trim()
  ).trim();
  const firstName = String(customer.first_name || fullName.split(" ")[0] || "").trim();
  const customerId = String(
    customer.customer_id_display ||
    customer.customer_id ||
    customer.national_id_display ||
    customer.national_id ||
    ""
  ).trim();
  if (!customerId) {{
    return null;
  }}
  return {{
    customer_id: customerId,
    full_name: fullName,
    first_name: firstName,
    preferred_language: normalizeLocale(customer.preferred_language || "he-IL"),
    phone_number: String(customer.phone_number || "").trim(),
    email: String(customer.email || "").trim(),
    personal_passkey: String(customer.personal_passkey || "").trim(),
  }};
}}

function publicCustomerProfile(profile) {{
  const item = profile || {{}};
  return {{
    customer_id: String(item.customer_id || ""),
    full_name: String(item.full_name || ""),
    first_name: String(item.first_name || ""),
    preferred_language: normalizeLocale(item.preferred_language || "he-IL"),
    phone_number: String(item.phone_number || ""),
    email: String(item.email || ""),
  }};
}}

function minimalAccountDirectory(response) {{
  const accounts = Array.isArray(response.accounts) ? response.accounts : [];
  return accounts
    .map((entry) => {{
      const account = (entry || {{}}).account || {{}};
      const relationship = (entry || {{}}).relationship || {{}};
      const accountId = String(account.account_id || relationship.account_id || "").trim();
      if (!accountId) {{
        return null;
      }}
      return {{ accountId }};
    }})
    .filter(Boolean);
}}

function buildAccountOptions(accounts) {{
  return (accounts || []).map((item) => item.accountId).join(", ");
}}

function resolveAccountSelection(selectionText, accounts) {{
  const accountId = extractAccountId(selectionText);
  if (!accountId) {{
    return null;
  }}
  return (accounts || []).find((item) => item.accountId === accountId) || null;
}}

function minimalProductList(response) {{
  const available = Array.isArray(response.available_products)
    ? response.available_products
    : Object.keys(response.products || {{}});
  return available
    .map((item) => normalizeProductType(item))
    .filter(Boolean);
}}

function limitedProductSummary(product, productKey) {{
  const item = product || {{}};
  switch (productKey) {{
    case "checking":
      return {{
        current_balance: Number(item.current_balance || 0),
        available_balance: Number(item.available_balance || 0),
        overdraft_limit: Number(item.overdraft_limit || 0),
        currency: String(item.currency || item.primary_currency || "ILS"),
      }};
    case "savings":
      return {{
        current_balance: Number(item.current_balance || 0),
        interest_rate: Number(item.interest_rate || 0),
        goal_name: String(item.goal_name || ""),
        monthly_contribution: Number(item.monthly_contribution || 0),
        currency: String(item.currency || item.primary_currency || "ILS"),
      }};
    case "mortgage":
      return {{
        outstanding_principal: Number(item.outstanding_principal || 0),
        monthly_payment: Number(item.monthly_payment || 0),
        next_payment_date: String(item.next_payment_date || ""),
        interest_rate: Number(item.interest_rate || 0),
        currency: String(item.currency || item.primary_currency || "ILS"),
      }};
    case "investments":
      return {{
        portfolio_value: Number(item.portfolio_value || 0),
        cash_position: Number(item.cash_position || 0),
        risk_level: String(item.risk_level || ""),
        top_holdings: Array.isArray(item.holdings)
          ? item.holdings.slice(0, 3).map((holding) => ({{
              symbol: String(holding.symbol || ""),
              units: Number(holding.units || 0),
              market_value: Number(holding.market_value || 0),
            }}))
          : [],
        currency: String(item.currency || item.primary_currency || "ILS"),
      }};
    case "credit_card":
      return {{
        credit_limit: Number(item.credit_limit || 0),
        current_balance: Number(item.current_balance || 0),
        available_credit: Number(item.available_credit || 0),
        payment_due_date: String(item.payment_due_date || ""),
        currency: String(item.currency || item.primary_currency || "ILS"),
      }};
    case "foreign_currency":
      return {{
        wallets: Array.isArray(item.fx_wallets)
          ? item.fx_wallets.map((wallet) => ({{
              currency: String(wallet.currency || ""),
              balance: Number(wallet.available_balance || wallet.balance || 0),
            }}))
          : [],
        last_fx_trade: item.last_fx_trade || null,
      }};
    default:
      return {{ raw: item }};
  }}
}}

function limitedTransactions(response, count) {{
  const items = Array.isArray(response.transactions) ? response.transactions : [];
  const limit = Math.max(1, Math.min(10, Number(count || 5)));
  return items.slice(0, limit).map((item) => ({{
    booked_at: String(item.booked_at || ""),
    value_date: String(item.value_date || ""),
    description: String(item.description || item.transaction_type || ""),
    amount: Number(item.amount || item.net_amount || item.gross_amount || 0),
    currency: String(item.currency || "ILS"),
    direction: String(item.direction || ""),
    balance_after: item.balance_after !== undefined ? Number(item.balance_after) : null,
  }}));
}}

function buildAiToolInstruction(payload, guidance) {{
  const lines = [
    `Respond to the banking customer in locale ${{conversationLocale()}}.`,
    `Use the tool result below as the source of truth.`,
  ];
  if (guidance) {{
    lines.push(`Guidance: ${{guidance}}`);
  }}
  lines.push("Tool result:");
  lines.push(JSON.stringify(payload, null, 2));
  return lines.join("\\n");
}}
""".strip()


def bootstrap_code() -> str:
    return """
api.addToContext("conversationLocale", "he-IL", "simple");
if (typeof context.customerResolved === "undefined") {
  api.addToContext("customerResolved", false, "simple");
}
if (typeof context.authenticated === "undefined") {
  api.addToContext("authenticated", false, "simple");
}
if (typeof context.customerProfile === "undefined") {
  api.addToContext("customerProfile", null, "simple");
}
if (typeof context.accountDirectoryLoaded === "undefined") {
  api.addToContext("accountDirectoryLoaded", false, "simple");
}
if (typeof context.accountDirectory === "undefined") {
  api.addToContext("accountDirectory", [], "simple");
}
if (typeof context.accountCount === "undefined") {
  api.addToContext("accountCount", 0, "simple");
}
if (typeof context.selectedAccountId === "undefined") {
  api.addToContext("selectedAccountId", "", "simple");
}
if (typeof context.productDirectoryLoaded === "undefined") {
  api.addToContext("productDirectoryLoaded", false, "simple");
}
if (typeof context.selectedAccountProducts === "undefined") {
  api.addToContext("selectedAccountProducts", [], "simple");
}
if (typeof context.pendingServiceRequest === "undefined") {
  api.addToContext("pendingServiceRequest", "", "simple");
}
if (typeof context.pendingRequestedProductHint === "undefined") {
  api.addToContext("pendingRequestedProductHint", "", "simple");
}
if (typeof context.lookupCustomerId === "undefined") {
  api.addToContext("lookupCustomerId", "", "simple");
}
if (typeof context.toolFollowUpInstruction === "undefined") {
  api.addToContext("toolFollowUpInstruction", "", "simple");
}
if (typeof context.firstCustomerUtterance === "undefined" && String(input.text || "").trim()) {
  api.addToContext("firstCustomerUtterance", input.text, "simple");
}
""".strip()


def prepare_ai_input_code() -> str:
    return """
input.customerInput = input.text || "";
""".strip()


def lookup_tool_preflight_code() -> str:
    return f"""
{js_runtime_helpers()}

const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
rememberRequest(toolArgs);

const candidateCustomerId = extractCustomerId(toolArgs.customerId || input.text || context.lookupCustomerId || "");
if (!candidateCustomerId) {{
  api.addToContext("lookupToolDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_customer_id",
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Ask the customer for a valid 9-digit customer ID or national ID in Hebrew."
    ),
    "simple"
  );
}} else if (
  context.customerResolved &&
  context.customerProfile &&
  String(context.customerProfile.customer_id || "") === candidateCustomerId
) {{
  api.addToContext("lookupCustomerId", candidateCustomerId, "simple");
  api.addToContext("lookupToolDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "customer_profile_already_resolved",
        customer: publicCustomerProfile(context.customerProfile),
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "The customer profile is already resolved. If the customer is not yet verified, ask for the passkey or call confirm_customer_passkey."
    ),
    "simple"
  );
}} else {{
  api.addToContext("lookupCustomerId", candidateCustomerId, "simple");
  api.addToContext("lookupToolDecision", "execute", "simple");
}}
""".strip()


def lookup_tool_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.toolCustomerLookupResult);
const profile = minimalCustomerProfile(response.customer || null);
api.addToContext("toolCustomerLookupResult", null, "simple");

if (!profile) {{
  api.addToContext("customerResolved", false, "simple");
  api.addToContext("authenticated", false, "simple");
  api.addToContext("customerProfile", null, "simple");
  api.addToContext("conversationLocale", "he-IL", "simple");
  api.addToContext("accountDirectoryLoaded", false, "simple");
  api.addToContext("accountDirectory", [], "simple");
  api.addToContext("accountCount", 0, "simple");
  api.addToContext("selectedAccountId", "", "simple");
  api.addToContext("productDirectoryLoaded", false, "simple");
  api.addToContext("selectedAccountProducts", [], "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "customer_not_found",
        customerId: String(context.lookupCustomerId || ""),
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Tell the customer you could not find the customer ID and ask for a valid 9-digit number in Hebrew."
    ),
    "simple"
  );
}} else {{
  api.addToContext("customerResolved", true, "simple");
  api.addToContext("authenticated", false, "simple");
  api.addToContext("customerProfile", profile, "simple");
  api.addToContext("conversationLocale", profile.preferred_language, "simple");
  api.addToContext("accountDirectoryLoaded", false, "simple");
  api.addToContext("accountDirectory", [], "simple");
  api.addToContext("accountCount", 0, "simple");
  api.addToContext("selectedAccountId", "", "simple");
  api.addToContext("productDirectoryLoaded", false, "simple");
  api.addToContext("selectedAccountProducts", [], "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "customer_profile_resolved",
        customer: publicCustomerProfile(profile),
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Switch to the customer's preferred language immediately. Address the customer by first name when appropriate. Ask for the passkey or call confirm_customer_passkey if you already have it."
    ),
    "simple"
  );
}}
""".strip()


def passkey_tool_code() -> str:
    return f"""
{js_runtime_helpers()}

const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
rememberRequest(toolArgs);

const profile = context.customerProfile || {{}};
const passkey = String(toolArgs.passkey || extractPasskey(input.text) || "").trim();

if (!context.customerResolved || !profile) {{
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_customer_profile",
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "You need a resolved customer profile before passkey verification. Ask for the customer ID or call retrieve_customer_profile."
    ),
    "simple"
  );
}} else if (!passkey) {{
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_passkey",
        customer: publicCustomerProfile(profile),
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Ask the customer for the personal passkey in the customer's preferred language."
    ),
    "simple"
  );
}} else if (passkey !== String(profile.personal_passkey || "").trim()) {{
  api.addToContext("authenticated", false, "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "passkey_mismatch",
        customer: publicCustomerProfile(profile),
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Tell the customer the passkey did not match and ask for it again in the customer's preferred language."
    ),
    "simple"
  );
}} else {{
  api.addToContext("authenticated", true, "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "passkey_confirmed",
        customer: publicCustomerProfile(profile),
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "The customer is verified. Next, isolate one account by calling isolate_customer_account."
    ),
    "simple"
  );
}}
""".strip()


def account_isolation_preflight_code() -> str:
    return f"""
{js_runtime_helpers()}

const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
rememberRequest(toolArgs);

const selectionText = String(
  toolArgs.requestedAccountId ||
  toolArgs.accountSelectionText ||
  input.text ||
  ""
).trim();

if (selectionText) {{
  api.addToContext("pendingAccountSelectionText", selectionText, "simple");
}}

if (!context.customerResolved || !context.customerProfile) {{
  api.addToContext("accountIsolationDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_customer_profile",
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Resolve the customer profile first by asking for the customer ID or calling retrieve_customer_profile."
    ),
    "simple"
  );
}} else if (!context.authenticated) {{
  api.addToContext("accountIsolationDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_passkey_verification",
        customer: publicCustomerProfile(context.customerProfile),
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "The customer must be passkey-verified before account isolation. Ask for the passkey or call confirm_customer_passkey."
    ),
    "simple"
  );
}} else if (
  String(context.selectedAccountId || "").trim() &&
  context.productDirectoryLoaded &&
  (!selectionText || String(context.selectedAccountId || "") === extractAccountId(selectionText))
) {{
  api.addToContext("accountIsolationDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "account_already_isolated",
        activeAccountId: String(context.selectedAccountId || ""),
        availableProducts: Array.isArray(context.selectedAccountProducts) ? context.selectedAccountProducts : [],
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "The account is already isolated. Continue with service or call minimal_account_service if exact data is needed."
    ),
    "simple"
  );
}} else if (!context.accountDirectoryLoaded) {{
  api.addToContext("accountIsolationDecision", "load_accounts", "simple");
}} else {{
  const directory = Array.isArray(context.accountDirectory) ? context.accountDirectory : [];
  const resolved = resolveAccountSelection(selectionText, directory);
  if (!directory.length) {{
    api.addToContext("accountIsolationDecision", "respond", "simple");
    api.addToContext(
      "toolFollowUpInstruction",
      buildAiToolInstruction(
        {{
          status: "no_accounts",
          requestSummary: String(context.pendingServiceRequest || ""),
        }},
        "Tell the customer that no linked accounts were found."
      ),
      "simple"
    );
  }} else if (directory.length === 1) {{
    api.addToContext("selectedAccountId", directory[0].accountId, "simple");
    api.addToContext("accountIsolationDecision", "load_products", "simple");
  }} else if (!selectionText) {{
    api.addToContext("accountIsolationDecision", "respond", "simple");
    api.addToContext(
      "toolFollowUpInstruction",
      buildAiToolInstruction(
        {{
          status: "need_account_selection",
          accountOptions: directory,
          requestSummary: String(context.pendingServiceRequest || ""),
        }},
        "Ask the customer which 6-digit account number they are calling about."
      ),
      "simple"
    );
  }} else if (!resolved) {{
    api.addToContext("accountIsolationDecision", "respond", "simple");
    api.addToContext(
      "toolFollowUpInstruction",
      buildAiToolInstruction(
        {{
          status: "invalid_account_selection",
          accountOptions: directory,
          requestSummary: String(context.pendingServiceRequest || ""),
        }},
        "Tell the customer the account selection was not recognized and ask them to choose one of the listed 6-digit account numbers."
      ),
      "simple"
    );
  }} else {{
    api.addToContext("selectedAccountId", resolved.accountId, "simple");
    api.addToContext("accountIsolationDecision", "load_products", "simple");
  }}
}}
""".strip()


def account_directory_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.toolAccountDirectoryResult);
const directory = minimalAccountDirectory(response);
const selectionText = String(context.pendingAccountSelectionText || "").trim();
const resolved = resolveAccountSelection(selectionText, directory);
api.addToContext("toolAccountDirectoryResult", null, "simple");
api.addToContext("accountDirectory", directory, "simple");
api.addToContext("accountCount", directory.length, "simple");
api.addToContext("accountDirectoryLoaded", true, "simple");

if (!directory.length) {{
  api.addToContext("accountIsolationDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "no_accounts",
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Tell the customer that no linked accounts were found."
    ),
    "simple"
  );
}} else if (directory.length === 1) {{
  api.addToContext("selectedAccountId", directory[0].accountId, "simple");
  api.addToContext("accountIsolationDecision", "load_products", "simple");
}} else if (!selectionText) {{
  api.addToContext("accountIsolationDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_account_selection",
        accountOptions: directory,
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Ask the customer which 6-digit account number they are calling about."
    ),
    "simple"
  );
}} else if (!resolved) {{
  api.addToContext("accountIsolationDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "invalid_account_selection",
        accountOptions: directory,
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Tell the customer the account selection was not recognized and ask them to choose one of the listed 6-digit account numbers."
    ),
    "simple"
  );
}} else {{
  api.addToContext("selectedAccountId", resolved.accountId, "simple");
  api.addToContext("accountIsolationDecision", "load_products", "simple");
}}
""".strip()


def product_directory_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.toolProductDirectoryResult);
const products = minimalProductList(response);
api.addToContext("toolProductDirectoryResult", null, "simple");
api.addToContext("pendingAccountSelectionText", "", "simple");
api.addToContext("selectedAccountProducts", products, "simple");
api.addToContext("productDirectoryLoaded", true, "simple");
api.addToContext(
  "toolFollowUpInstruction",
  buildAiToolInstruction(
    {{
      status: "account_isolated",
      activeAccountId: String(context.selectedAccountId || ""),
      availableProducts: products,
      requestSummary: String(context.pendingServiceRequest || ""),
    }},
    "The account is isolated. Continue with the customer's original request and use minimal_account_service if exact banking data is needed."
  ),
  "simple"
);
""".strip()


def service_preflight_code() -> str:
    return f"""
{js_runtime_helpers()}

const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
rememberRequest(toolArgs);

const operation = String(toolArgs.operation || "").trim();
let requestedProduct = normalizeProductType(
  toolArgs.productType ||
  context.pendingRequestedProductHint ||
  input.text ||
  ""
);
const availableProducts = Array.isArray(context.selectedAccountProducts) ? context.selectedAccountProducts : [];

if (!context.customerResolved || !context.authenticated) {{
  api.addToContext("serviceToolDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_verification_before_service",
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Do not provide banking data yet. Resolve the customer profile and confirm the passkey first."
    ),
    "simple"
  );
}} else if (!String(context.selectedAccountId || "").trim() || !context.productDirectoryLoaded) {{
  api.addToContext("serviceToolDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_account_isolation",
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Before providing banking data, isolate one account by calling isolate_customer_account."
    ),
    "simple"
  );
}} else if (operation === "list_owned_products") {{
  api.addToContext("serviceToolDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "owned_products",
        activeAccountId: String(context.selectedAccountId || ""),
        availableProducts,
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Answer with the products owned on the active account and ask what the customer needs."
    ),
    "simple"
  );
}} else if (!operation) {{
  api.addToContext("serviceToolDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_service_operation",
        activeAccountId: String(context.selectedAccountId || ""),
        availableProducts,
        requestSummary: String(context.pendingServiceRequest || ""),
      }},
      "Ask one short question to clarify what exact information the customer wants."
    ),
    "simple"
  );
}} else {{
  if (!requestedProduct && availableProducts.length === 1) {{
    requestedProduct = availableProducts[0];
  }}
  if (requestedProduct) {{
    api.addToContext("pendingRequestedProductHint", requestedProduct, "simple");
  }}
  api.addToContext(
    "resolvedServiceToolArgs",
    {{
      operation,
      requestSummary: String(toolArgs.requestSummary || context.pendingServiceRequest || "").trim(),
      productType: requestedProduct,
      transactionCount: Math.max(1, Math.min(10, Number(toolArgs.transactionCount || 5))),
      detailFocus: String(toolArgs.detailFocus || "").trim(),
    }},
    "simple"
  );

  if (!requestedProduct) {{
    api.addToContext("serviceToolDecision", "respond", "simple");
    api.addToContext(
      "toolFollowUpInstruction",
      buildAiToolInstruction(
        {{
          status: "need_product_selection",
          activeAccountId: String(context.selectedAccountId || ""),
          availableProducts,
          requestSummary: String(context.pendingServiceRequest || ""),
        }},
        "Ask the customer which owned product they mean."
      ),
      "simple"
    );
  }} else if (!availableProducts.includes(requestedProduct)) {{
    api.addToContext("serviceToolDecision", "respond", "simple");
    api.addToContext(
      "toolFollowUpInstruction",
      buildAiToolInstruction(
        {{
          status: "unsupported_product",
          activeAccountId: String(context.selectedAccountId || ""),
          requestedProduct,
          availableProducts,
          requestSummary: String(context.pendingServiceRequest || ""),
        }},
        "Decline politely and list the products available on the active account."
      ),
      "simple"
    );
  }} else if (operation === "recent_transactions") {{
    api.addToContext("serviceToolDecision", "fetch_transactions", "simple");
  }} else {{
    api.addToContext("serviceToolDecision", "fetch_product_summary", "simple");
  }}
}}
""".strip()


def product_summary_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.toolServiceProductResult);
const resolvedArgs = context.resolvedServiceToolArgs || {{}};
const productKey = String(resolvedArgs.productType || "").trim();
const product = ((response.products || {{}})[productKey]) || {{}};
const summary = limitedProductSummary(product, productKey);
api.addToContext("toolServiceProductResult", null, "simple");
api.addToContext(
  "toolFollowUpInstruction",
  buildAiToolInstruction(
    {{
      status: "service_result",
      operation: "product_summary",
      activeAccountId: String(context.selectedAccountId || ""),
      productType: productKey,
      detailFocus: String(resolvedArgs.detailFocus || ""),
      requestSummary: String(resolvedArgs.requestSummary || ""),
      data: summary,
    }},
    "Answer the customer using only this product data, then ask whether more help is needed on the active account."
  ),
  "simple"
);
""".strip()


def transactions_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.toolServiceTransactionsResult);
const resolvedArgs = context.resolvedServiceToolArgs || {{}};
const productKey = String(resolvedArgs.productType || "").trim();
const items = limitedTransactions(response, resolvedArgs.transactionCount || 5);
api.addToContext("toolServiceTransactionsResult", null, "simple");
api.addToContext(
  "toolFollowUpInstruction",
  buildAiToolInstruction(
    {{
      status: "service_result",
      operation: "recent_transactions",
      activeAccountId: String(context.selectedAccountId || ""),
      productType: productKey,
      transactionCount: Number(resolvedArgs.transactionCount || 5),
      requestSummary: String(resolvedArgs.requestSummary || ""),
      transactions: items,
    }},
    "Answer the customer using only these transactions, then ask whether more help is needed on the active account."
  ),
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
            "Bootstrap Tool-Driven Identity Session",
            code_config(bootstrap_code()),
        )
        prepare_ai_input = self.create_node(
            flow_id,
            bootstrap["_id"],
            "append",
            "code",
            "Prepare Tool-Driven Identity AI Input",
            code_config(prepare_ai_input_code()),
        )
        ai_job = self.create_node(
            flow_id,
            prepare_ai_input["_id"],
            "append",
            "aiAgentJob",
            "Tool-Driven Identity Banking AI",
            banking_ai_job_config(ai_agent["referenceId"]),
        )

        ai_job_children = {node["type"]: node for node in self.relation_children(flow_id, ai_job["_id"])}
        default_node = ai_job_children["aiAgentJobDefault"]
        first_tool_placeholder = ai_job_children["aiAgentJobTool"]
        self.update_node(flow_id, default_node["_id"], "Default", {})
        self.update_node(flow_id, first_tool_placeholder["_id"], "Tool", customer_lookup_tool_config())

        passkey_tool = self.create_node(
            flow_id,
            ai_job["_id"],
            "appendChild",
            "aiAgentJobTool",
            "Tool",
            passkey_tool_config(),
        )
        account_isolation_tool = self.create_node(
            flow_id,
            ai_job["_id"],
            "appendChild",
            "aiAgentJobTool",
            "Tool",
            account_isolation_tool_config(),
        )
        service_tool = self.create_node(
            flow_id,
            ai_job["_id"],
            "appendChild",
            "aiAgentJobTool",
            "Tool",
            account_information_tool_config(),
        )

        lookup_preflight = self.create_node(
            flow_id,
            first_tool_placeholder["_id"],
            "append",
            "code",
            "Preflight Customer Lookup Tool",
            code_config(lookup_tool_preflight_code()),
        )
        lookup_if = self.create_node(
            flow_id,
            lookup_preflight["_id"],
            "append",
            "if",
            "If Execute Customer Lookup Tool",
            if_config("{{ context.lookupToolDecision }}", "execute"),
        )
        lookup_children = {node["type"]: node for node in self.relation_children(flow_id, lookup_if["_id"])}
        lookup_then = lookup_children["then"]
        lookup_else = lookup_children["else"]

        lookup_request = self.create_node(
            flow_id,
            lookup_then["_id"],
            "append",
            "httpRequest",
            "Load Customer Profile For Tool",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/customers?customer_id={{{{ context.lookupCustomerId }}}}&include_accounts=false",
                context_key="toolCustomerLookupResult",
            ),
        )
        lookup_process = self.create_node(
            flow_id,
            lookup_request["_id"],
            "append",
            "code",
            "Process Customer Lookup Tool Result",
            code_config(lookup_tool_result_code()),
        )
        self.create_node(
            flow_id,
            lookup_process["_id"],
            "append",
            "aiAgentToolAnswer",
            "Customer Lookup Tool Answer",
            tool_answer_config(),
        )
        self.create_node(
            flow_id,
            lookup_else["_id"],
            "append",
            "aiAgentToolAnswer",
            "Customer Lookup Tool Immediate Answer",
            tool_answer_config(),
        )

        passkey_code = self.create_node(
            flow_id,
            passkey_tool["_id"],
            "append",
            "code",
            "Execute Passkey Verification Tool",
            code_config(passkey_tool_code()),
        )
        self.create_node(
            flow_id,
            passkey_code["_id"],
            "append",
            "aiAgentToolAnswer",
            "Passkey Verification Tool Answer",
            tool_answer_config(),
        )

        isolation_preflight = self.create_node(
            flow_id,
            account_isolation_tool["_id"],
            "append",
            "code",
            "Preflight Account Isolation Tool",
            code_config(account_isolation_preflight_code()),
        )
        isolation_load_accounts_if = self.create_node(
            flow_id,
            isolation_preflight["_id"],
            "append",
            "if",
            "If Load Account Directory",
            if_config("{{ context.accountIsolationDecision }}", "load_accounts"),
        )
        isolation_load_accounts_children = {
            node["type"]: node for node in self.relation_children(flow_id, isolation_load_accounts_if["_id"])
        }
        isolation_accounts_then = isolation_load_accounts_children["then"]
        isolation_accounts_else = isolation_load_accounts_children["else"]

        accounts_request = self.create_node(
            flow_id,
            isolation_accounts_then["_id"],
            "append",
            "httpRequest",
            "Load Account Directory For Tool",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/customers/{{{{ context.lookupCustomerId }}}}/accounts",
                context_key="toolAccountDirectoryResult",
            ),
        )
        accounts_process = self.create_node(
            flow_id,
            accounts_request["_id"],
            "append",
            "code",
            "Process Account Directory For Tool",
            code_config(account_directory_result_code()),
        )
        accounts_load_products_if = self.create_node(
            flow_id,
            accounts_process["_id"],
            "append",
            "if",
            "If Load Products After Account Directory",
            if_config("{{ context.accountIsolationDecision }}", "load_products"),
        )
        accounts_load_products_children = {
            node["type"]: node for node in self.relation_children(flow_id, accounts_load_products_if["_id"])
        }
        accounts_products_then = accounts_load_products_children["then"]
        accounts_products_else = accounts_load_products_children["else"]

        accounts_products_request = self.create_node(
            flow_id,
            accounts_products_then["_id"],
            "append",
            "httpRequest",
            "Load Product Directory After Account Directory",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/products",
                context_key="toolProductDirectoryResult",
            ),
        )
        accounts_products_process = self.create_node(
            flow_id,
            accounts_products_request["_id"],
            "append",
            "code",
            "Process Product Directory After Account Directory",
            code_config(product_directory_result_code()),
        )
        self.create_node(
            flow_id,
            accounts_products_process["_id"],
            "append",
            "aiAgentToolAnswer",
            "Account Isolation Tool Answer After Account Directory",
            tool_answer_config(),
        )
        self.create_node(
            flow_id,
            accounts_products_else["_id"],
            "append",
            "aiAgentToolAnswer",
            "Account Isolation Tool Prompt After Account Directory",
            tool_answer_config(),
        )

        isolation_load_products_if = self.create_node(
            flow_id,
            isolation_accounts_else["_id"],
            "append",
            "if",
            "If Load Product Directory Directly",
            if_config("{{ context.accountIsolationDecision }}", "load_products"),
        )
        isolation_load_products_children = {
            node["type"]: node for node in self.relation_children(flow_id, isolation_load_products_if["_id"])
        }
        isolation_products_then = isolation_load_products_children["then"]
        isolation_respond_else = isolation_load_products_children["else"]

        direct_products_request = self.create_node(
            flow_id,
            isolation_products_then["_id"],
            "append",
            "httpRequest",
            "Load Product Directory For Tool",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/products",
                context_key="toolProductDirectoryResult",
            ),
        )
        direct_products_process = self.create_node(
            flow_id,
            direct_products_request["_id"],
            "append",
            "code",
            "Process Product Directory For Tool",
            code_config(product_directory_result_code()),
        )
        self.create_node(
            flow_id,
            direct_products_process["_id"],
            "append",
            "aiAgentToolAnswer",
            "Account Isolation Tool Answer After Direct Product Load",
            tool_answer_config(),
        )
        self.create_node(
            flow_id,
            isolation_respond_else["_id"],
            "append",
            "aiAgentToolAnswer",
            "Account Isolation Tool Immediate Answer",
            tool_answer_config(),
        )

        service_preflight = self.create_node(
            flow_id,
            service_tool["_id"],
            "append",
            "code",
            "Preflight Minimal Account Service Tool",
            code_config(service_preflight_code()),
        )
        service_fetch_transactions_if = self.create_node(
            flow_id,
            service_preflight["_id"],
            "append",
            "if",
            "If Fetch Transactions For Service Tool",
            if_config("{{ context.serviceToolDecision }}", "fetch_transactions"),
        )
        service_fetch_transactions_children = {
            node["type"]: node for node in self.relation_children(flow_id, service_fetch_transactions_if["_id"])
        }
        service_transactions_then = service_fetch_transactions_children["then"]
        service_transactions_else = service_fetch_transactions_children["else"]

        transactions_request = self.create_node(
            flow_id,
            service_transactions_then["_id"],
            "append",
            "httpRequest",
            "Load Transactions For Service Tool",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/transactions/{{{{ context.resolvedServiceToolArgs.productType }}}}",
                context_key="toolServiceTransactionsResult",
            ),
        )
        transactions_process = self.create_node(
            flow_id,
            transactions_request["_id"],
            "append",
            "code",
            "Process Transactions For Service Tool",
            code_config(transactions_result_code()),
        )
        self.create_node(
            flow_id,
            transactions_process["_id"],
            "append",
            "aiAgentToolAnswer",
            "Transactions Service Tool Answer",
            tool_answer_config(),
        )

        service_fetch_product_if = self.create_node(
            flow_id,
            service_transactions_else["_id"],
            "append",
            "if",
            "If Fetch Product Summary For Service Tool",
            if_config("{{ context.serviceToolDecision }}", "fetch_product_summary"),
        )
        service_fetch_product_children = {
            node["type"]: node for node in self.relation_children(flow_id, service_fetch_product_if["_id"])
        }
        service_product_then = service_fetch_product_children["then"]
        service_respond_else = service_fetch_product_children["else"]

        product_request = self.create_node(
            flow_id,
            service_product_then["_id"],
            "append",
            "httpRequest",
            "Load Product Summary Source For Service Tool",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/products",
                context_key="toolServiceProductResult",
            ),
        )
        product_process = self.create_node(
            flow_id,
            product_request["_id"],
            "append",
            "code",
            "Process Product Summary For Service Tool",
            code_config(product_summary_result_code()),
        )
        self.create_node(
            flow_id,
            product_process["_id"],
            "append",
            "aiAgentToolAnswer",
            "Product Summary Service Tool Answer",
            tool_answer_config(),
        )
        self.create_node(
            flow_id,
            service_respond_else["_id"],
            "append",
            "aiAgentToolAnswer",
            "Service Tool Immediate Answer",
            tool_answer_config(),
        )

        return {
            "ai_agent": ai_agent,
            "flow": flow,
            "ai_job": ai_job,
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
    print(f"AI node: {result['ai_job']['referenceId']}")
    print(f"Packages exported after build: {EXPORT_PACKAGES_AFTER_BUILD}")


if __name__ == "__main__":
    main()
