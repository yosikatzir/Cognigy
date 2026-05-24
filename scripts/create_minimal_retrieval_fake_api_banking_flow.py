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

FLOW_BASE_NAME = "Banking - Fake API Banking Service Flow - Minimal Retrieval"
FLOW_DESCRIPTION = (
    "AI-first fake banking flow that keeps only a minimal customer profile before authentication, "
    "retrieves only account identifiers after passkey verification, and fetches product data only on demand."
)
AI_AGENT_NAME = "Fake API Banking Minimal Retrieval Bot"
BACKUP_LABEL = "before-minimal-retrieval-fake-api-banking-flow-create"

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
        "ask_service": "בשמחה. נא לתאר בקצרה איזה שירות בנקאי אתה צריך.",
        "ask_customer_id": "כדי להמשיך אני צריך את מספר הלקוח או תעודת הזהות שלך בן 9 הספרות.",
        "customer_not_found": "לא מצאתי לקוח עם המספר הזה. נא לנסות שוב עם מספר תקין בן 9 ספרות.",
        "ask_passkey": "מצאתי את הפרופיל של {name}. עכשיו נא להזין את הקוד האישי שלך.",
        "verification_failed": "הקוד האישי לא תואם לרישומים שלנו. נא לנסות שוב.",
        "no_accounts": "האימות הושלם, אבל לא נמצאו חשבונות משויכים ללקוח הזה.",
        "account_selection_prompt": "האימות הושלם. קיימים כמה חשבונות. נא לציין את מספר החשבון בן 6 הספרות שעליו אתה מתקשר: {accounts}.",
        "account_selection_retry": "לא הצלחתי לזהות את החשבון המבוקש. נא לענות עם מספר חשבון בן 6 ספרות מתוך: {accounts}.",
    },
    "en-US": {
        "ask_service": "Please briefly describe the banking service you need.",
        "ask_customer_id": "To continue, I need your 9-digit customer ID or national ID.",
        "customer_not_found": "I could not find a customer with that number. Please try again with a valid 9-digit ID.",
        "ask_passkey": "I found the profile for {name}. Please enter your personal passkey.",
        "verification_failed": "The passkey does not match our records. Please try again.",
        "no_accounts": "Verification is complete, but I could not find any accounts linked to this customer.",
        "account_selection_prompt": "Verification is complete. There is more than one account. Please tell me which 6-digit account number you are calling about: {accounts}.",
        "account_selection_retry": "I could not identify the requested account. Please reply with one of these 6-digit account numbers: {accounts}.",
    },
    "ar-IL": {
        "ask_service": "يرجى وصف الخدمة المصرفية التي تحتاجها باختصار.",
        "ask_customer_id": "للمتابعة أحتاج إلى رقم العميل أو رقم الهوية المكون من 9 أرقام.",
        "customer_not_found": "لم أتمكن من العثور على عميل بهذا الرقم. يرجى المحاولة مرة أخرى باستخدام رقم صحيح مكون من 9 أرقام.",
        "ask_passkey": "تم العثور على ملف {name}. الرجاء إدخال رمز المرور الشخصي.",
        "verification_failed": "رمز المرور لا يطابق سجلاتنا. الرجاء المحاولة مرة أخرى.",
        "no_accounts": "اكتملت عملية التحقق، لكن لم يتم العثور على حسابات مرتبطة بهذا العميل.",
        "account_selection_prompt": "اكتملت عملية التحقق. يوجد أكثر من حساب واحد. الرجاء تحديد رقم الحساب المكون من 6 أرقام الذي تتصل بشأنه: {accounts}.",
        "account_selection_retry": "لم أتمكن من تحديد الحساب المطلوب. الرجاء الرد بأحد أرقام الحسابات التالية المكونة من 6 أرقام: {accounts}.",
    },
    "ru-RU": {
        "ask_service": "Пожалуйста, кратко опишите, какая банковская услуга вам нужна.",
        "ask_customer_id": "Чтобы продолжить, мне нужен ваш 9-значный номер клиента или номер удостоверения личности.",
        "customer_not_found": "Я не нашел клиента с таким номером. Пожалуйста, попробуйте еще раз, указав корректный 9-значный номер.",
        "ask_passkey": "Я нашел профиль клиента {name}. Теперь введите ваш персональный код.",
        "verification_failed": "Персональный код не совпадает с нашими данными. Пожалуйста, попробуйте еще раз.",
        "no_accounts": "Проверка завершена, но я не нашел счетов, связанных с этим клиентом.",
        "account_selection_prompt": "Проверка завершена. У клиента несколько счетов. Укажите 6-значный номер счета, по которому вы обращаетесь: {accounts}.",
        "account_selection_retry": "Я не смог определить нужный счет. Ответьте одним из этих 6-значных номеров счета: {accounts}.",
    },
}

SILENT_TOOL_ANSWER = "A deterministic message was already sent to the customer. Do not add anything else."

AI_AGENT_RESOURCE_PAYLOAD = {
    "name": AI_AGENT_NAME,
    "image": "default-avatar:6",
    "imageOptimizedFormat": True,
    "knowledgeReferenceId": None,
    "description": "An AI-first fake banking assistant that minimizes retrieved and retained customer data.",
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
        "Before customer lookup succeeds, speak in Hebrew.\n"
        "After the flow resolves the customer profile, always respond in the locale stored in context.conversationLocale.\n"
        "Use the customer's first name naturally when available.\n"
        "The flow performs identity verification, account isolation, and API access deterministically.\n"
        "Do not invent banking data.\n"
        "When exact data is needed, use the available tool."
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


def intake_ai_job_config(ai_agent_reference_id: str) -> dict[str, Any]:
    return {
        "aiAgent": ai_agent_reference_id,
        "llmProviderReferenceId": "default",
        "name": "Minimal Retrieval Intake AI",
        "description": "AI intake that captures the requested banking service before deterministic verification.",
        "instructions": (
            "You are the first banking assistant the customer meets.\n"
            "- Before the customer profile is resolved, speak in Hebrew.\n"
            "- After the customer profile is resolved, always respond in {{ context.conversationLocale }}.\n"
            "- Your first job is to understand what the customer wants.\n"
            "- Once you have a clear request, call the tool minimal_service_intake_capture.\n"
            "- Always send requestSummary when you call the tool.\n"
            "- If the customer provided a 9-digit customer ID, send it in customerId.\n"
            "- If the customer provided a passkey, send it in passkey.\n"
            "- If the customer already chose an account, send it in requestedAccountId or accountSelectionText.\n"
            "- If the customer mentioned a product, send a canonical product key when possible: checking, savings, mortgage, investments, credit_card, foreign_currency.\n"
            "- Do not provide final banking information before the flow completes verification and account isolation.\n"
            "- Keep your questions short and practical."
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
        "contextKey": "minimalRetrievalIntakeAiOutput",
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


def service_ai_job_config(ai_agent_reference_id: str) -> dict[str, Any]:
    return {
        "aiAgent": ai_agent_reference_id,
        "llmProviderReferenceId": "default",
        "name": "Minimal Retrieval Service AI",
        "description": "Authenticated AI service layer that fetches only product-relevant data on demand.",
        "instructions": (
            "The customer is already identified, authenticated, and tied to one active account.\n"
            "- Always respond in {{ context.conversationLocale }}.\n"
            "- The customer's first name is {{ context.customerProfile.first_name }}.\n"
            "- The active account ID is {{ context.selectedAccountId }}.\n"
            "- The products available on the active account are {{ context.selectedAccountProducts }}.\n"
            "- The customer's first message was: {{ context.firstCustomerUtterance }}.\n"
            "- The original request stored by the flow is: {{ context.pendingServiceRequest }}.\n"
            "- Use the tool minimal_account_service whenever exact banking data is needed.\n"
            "- Only help with products that exist on the active account.\n"
            "- If the customer asks about a product they do not own, decline politely and list the owned products.\n"
            "- If information is missing, ask one short follow-up question.\n"
            "- Keep answers concise and practical."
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
        "contextKey": "minimalRetrievalServiceAiOutput",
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


def service_intake_tool_config() -> dict[str, Any]:
    return {
        "toolId": "minimal_service_intake_capture",
        "description": (
            "Store the customer's requested banking service and any customer ID, passkey, "
            "account choice, or product hints so the flow can authenticate and resume the original request."
        ),
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": {
                    "requestSummary": {
                        "type": "string",
                        "description": "A concise summary of the banking service the customer wants.",
                    },
                    "customerId": {
                        "type": "string",
                        "description": "The 9-digit customer ID if the customer provided it.",
                    },
                    "passkey": {
                        "type": "string",
                        "description": "The customer's personal passkey if it was provided.",
                    },
                    "requestedProduct": {
                        "type": "string",
                        "description": "Requested product key such as checking, savings, mortgage, investments, credit_card, or foreign_currency.",
                    },
                    "requestedAccountId": {
                        "type": "string",
                        "description": "6-digit account ID if the customer already referenced a specific account.",
                    },
                    "accountSelectionText": {
                        "type": "string",
                        "description": "Raw account-selection answer when the customer is choosing among multiple accounts.",
                    },
                },
                "required": ["requestSummary"],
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
            "Use this tool to retrieve only the exact product-related data needed for the active account. "
            "Supported operations are listing owned products, fetching a product summary, and fetching recent transactions."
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
                        "description": "A short description of what the customer wants.",
                    },
                    "productType": {
                        "type": "string",
                        "description": "Canonical product key when relevant: checking, savings, mortgage, investments, credit_card, or foreign_currency.",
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

function extractCustomerId(rawValue) {{
  const raw = String(rawValue || "").trim();
  const match = raw.match(/\\b\\d{{9}}\\b/);
  if (match && isValidIsraeliId(match[0])) {{
    return match[0];
  }}
  return "";
}}

function extractAccountId(rawValue) {{
  const raw = String(rawValue || "").trim();
  const match = raw.match(/\\b\\d{{6}}\\b/);
  return match ? match[0] : "";
}}

function extractPasskey(rawValue) {{
  const raw = String(rawValue || "").trim();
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

function minimalCustomerProfile(customer) {{
  if (!customer || typeof customer !== "object") {{
    return null;
  }}

  const fullName = String(
    customer.full_name ||
    [customer.first_name || "", customer.last_name || ""].join(" ").trim()
  ).trim();
  const firstName = String(customer.first_name || fullName.split(" ")[0] || "").trim();
  const customerId = String(customer.customer_id_display || customer.customer_id || customer.national_id_display || customer.national_id || "").trim();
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
      return {{
        accountId,
      }};
    }})
    .filter(Boolean);
}}

function buildAccountOptions(accounts) {{
  return (accounts || []).map((item) => item.accountId).join(", ");
}}

function extractAccountSelection(rawValue, accounts) {{
  const accountId = extractAccountId(rawValue);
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
      return {{
        raw: item,
      }};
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

function buildAiToolInstruction(payload) {{
  const locale = conversationLocale();
  return [
    `Respond to the authenticated banking customer in locale ${{locale}}.`,
    `Use only the following tool result and do not invent missing data.`,
    `If the request concerns an unavailable product, politely decline and list the available products.`,
    `If the request is fully answered, end with one short question about whether more help is needed on the active account.`,
    `Tool result:`,
    JSON.stringify(payload, null, 2),
  ].join("\\n");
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
if (typeof context.resumeServiceRequest === "undefined") {
  api.addToContext("resumeServiceRequest", "", "simple");
}
if (typeof context.pendingRequestedProductHint === "undefined") {
  api.addToContext("pendingRequestedProductHint", "", "simple");
}
if (typeof context.pendingPasskeyCandidate === "undefined") {
  api.addToContext("pendingPasskeyCandidate", "", "simple");
}
if (typeof context.pendingAccountSelectionText === "undefined") {
  api.addToContext("pendingAccountSelectionText", "", "simple");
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


def route_code() -> str:
    return """
if (
  context.customerResolved &&
  context.authenticated &&
  String(context.selectedAccountId || "").trim() &&
  context.productDirectoryLoaded
) {
  api.addToContext("routingStep", "service_ai", "simple");
} else {
  api.addToContext("routingStep", "intake_ai", "simple");
}
""".strip()


def prepare_intake_ai_input_code() -> str:
    return """
input.customerInput = input.text || "";
""".strip()


def prepare_service_ai_input_code() -> str:
    return """
const resumeRequest = String(context.resumeServiceRequest || "").trim();
input.customerInput = resumeRequest || input.text || "";
api.addToContext("resumeServiceRequest", "", "simple");
""".strip()


def intake_preflight_code() -> str:
    return f"""
{js_runtime_helpers()}

const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
const currentInput = String(input.text || "").trim();
const requestSummary = String(toolArgs.requestSummary || context.pendingServiceRequest || "").trim();
const candidateCustomerId = extractCustomerId(toolArgs.customerId || currentInput || context.lookupCustomerId || "");
const candidatePasskey = String(toolArgs.passkey || extractPasskey(currentInput) || context.pendingPasskeyCandidate || "").trim();
const candidateProduct = normalizeProductType(toolArgs.requestedProduct || currentInput || context.pendingRequestedProductHint || "");
const candidateAccountId = extractAccountId(toolArgs.requestedAccountId || currentInput || context.pendingAccountSelectionText || "");
const selectionText = String(toolArgs.accountSelectionText || candidateAccountId || currentInput || "").trim();

if (requestSummary) {{
  api.addToContext("pendingServiceRequest", requestSummary, "simple");
}}
if (candidateCustomerId) {{
  api.addToContext("lookupCustomerId", candidateCustomerId, "simple");
}}
if (candidatePasskey) {{
  api.addToContext("pendingPasskeyCandidate", candidatePasskey, "simple");
}}
if (candidateProduct) {{
  api.addToContext("pendingRequestedProductHint", candidateProduct, "simple");
}}
if (selectionText) {{
  api.addToContext("pendingAccountSelectionText", selectionText, "simple");
}}

api.addToContext("toolFollowUpInstruction", {json.dumps(SILENT_TOOL_ANSWER)}, "simple");

if (!String(context.pendingServiceRequest || "").trim()) {{
  api.addToContext("intakeDecision", "respond", "simple");
  api.addToContext("toolResponseMessage", text("ask_service"), "simple");
}} else if (!context.customerResolved) {{
  if (!String(context.lookupCustomerId || "").trim()) {{
    api.addToContext("intakeDecision", "respond", "simple");
    api.addToContext("toolResponseMessage", text("ask_customer_id"), "simple");
  }} else {{
    api.addToContext("intakeDecision", "lookup_customer", "simple");
  }}
}} else if (!context.authenticated) {{
  if (!String(context.pendingPasskeyCandidate || "").trim()) {{
    api.addToContext("intakeDecision", "respond", "simple");
    api.addToContext(
      "toolResponseMessage",
      text("ask_passkey", {{ name: displayName(context.customerProfile) }}),
      "simple"
    );
  }} else {{
    api.addToContext("intakeDecision", "verify_passkey", "simple");
  }}
}} else if (Number(context.accountCount || 0) > 1 && !String(context.selectedAccountId || "").trim()) {{
  if (!String(context.pendingAccountSelectionText || "").trim()) {{
    api.addToContext("intakeDecision", "respond", "simple");
    api.addToContext(
      "toolResponseMessage",
      text("account_selection_prompt", {{ accounts: buildAccountOptions(context.accountDirectory || []) }}),
      "simple"
    );
  }} else {{
    api.addToContext("intakeDecision", "process_account_selection", "simple");
  }}
}} else if (
  context.customerResolved &&
  context.authenticated &&
  String(context.selectedAccountId || "").trim() &&
  !context.productDirectoryLoaded
) {{
  api.addToContext("intakeDecision", "load_products", "simple");
}} else {{
  api.addToContext("intakeDecision", "ready_for_service", "simple");
}}
""".strip()


def lookup_customer_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.minimalProfileLookupResult);
const profile = minimalCustomerProfile(response.customer || null);
api.addToContext("minimalProfileLookupResult", null, "simple");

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
  api.addToContext("lookupOutcome", "not_found", "simple");
  api.addToContext("toolResponseMessage", text("customer_not_found", {{}}, "he-IL"), "simple");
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
  if (String(context.pendingPasskeyCandidate || "").trim()) {{
    api.addToContext("lookupOutcome", "verify_now", "simple");
  }} else {{
    api.addToContext("lookupOutcome", "ask_passkey", "simple");
    api.addToContext(
      "toolResponseMessage",
      text("ask_passkey", {{ name: displayName(profile) }}, profile.preferred_language),
      "simple"
    );
  }}
}}
""".strip()


def verify_passkey_code() -> str:
    return f"""
{js_runtime_helpers()}

const profile = context.customerProfile || {{}};
const enteredPasskey = String(context.pendingPasskeyCandidate || "").trim();
const expectedPasskey = String(profile.personal_passkey || "").trim();

api.addToContext("pendingPasskeyCandidate", "", "simple");

if (!expectedPasskey || enteredPasskey !== expectedPasskey) {{
  api.addToContext("authenticated", false, "simple");
  api.addToContext("verificationOutcome", "prompt", "simple");
  api.addToContext(
    "toolResponseMessage",
    text("verification_failed", {{}}, profile.preferred_language || context.conversationLocale || "he-IL"),
    "simple"
  );
}} else {{
  api.addToContext("authenticated", true, "simple");
  api.addToContext("accountDirectoryLoaded", false, "simple");
  api.addToContext("accountDirectory", [], "simple");
  api.addToContext("accountCount", 0, "simple");
  api.addToContext("selectedAccountId", "", "simple");
  api.addToContext("productDirectoryLoaded", false, "simple");
  api.addToContext("selectedAccountProducts", [], "simple");
  api.addToContext("verificationOutcome", "load_accounts", "simple");
}}
""".strip()


def account_directory_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.accountDirectoryLookupResult);
const directory = minimalAccountDirectory(response);
api.addToContext("accountDirectoryLookupResult", null, "simple");
api.addToContext("accountDirectory", directory, "simple");
api.addToContext("accountCount", directory.length, "simple");
api.addToContext("accountDirectoryLoaded", true, "simple");

if (!directory.length) {{
  api.addToContext("accountDirectoryOutcome", "prompt", "simple");
  api.addToContext("toolResponseMessage", text("no_accounts"), "simple");
}} else if (directory.length === 1) {{
  api.addToContext("selectedAccountId", directory[0].accountId, "simple");
  api.addToContext("accountDirectoryOutcome", "load_products", "simple");
}} else if (String(context.pendingAccountSelectionText || "").trim()) {{
  api.addToContext("accountDirectoryOutcome", "process_account_selection", "simple");
}} else {{
  api.addToContext("accountDirectoryOutcome", "prompt", "simple");
  api.addToContext(
    "toolResponseMessage",
    text("account_selection_prompt", {{ accounts: buildAccountOptions(directory) }}),
    "simple"
  );
}}
""".strip()


def account_selection_code() -> str:
    return f"""
{js_runtime_helpers()}

const directory = context.accountDirectory || [];
const selectionText = String(context.pendingAccountSelectionText || input.text || "").trim();
const selected = extractAccountSelection(selectionText, directory);
api.addToContext("pendingAccountSelectionText", "", "simple");

if (!selected) {{
  api.addToContext("accountSelectionResolved", false, "simple");
  api.addToContext(
    "toolResponseMessage",
    text("account_selection_retry", {{ accounts: buildAccountOptions(directory) }}),
    "simple"
  );
}} else {{
  api.addToContext("accountSelectionResolved", true, "simple");
  api.addToContext("selectedAccountId", selected.accountId, "simple");
  api.addToContext("productDirectoryLoaded", false, "simple");
  api.addToContext("selectedAccountProducts", [], "simple");
}}
""".strip()


def product_directory_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.productDirectoryLookupResult);
const products = minimalProductList(response);
api.addToContext("productDirectoryLookupResult", null, "simple");
api.addToContext("selectedAccountProducts", products, "simple");
api.addToContext("productDirectoryLoaded", true, "simple");
api.addToContext("resumeServiceRequest", context.pendingServiceRequest || "", "simple");
""".strip()


def service_preflight_code() -> str:
    return f"""
{js_runtime_helpers()}

const availableProducts = Array.isArray(context.selectedAccountProducts) ? context.selectedAccountProducts : [];
const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
const operation = String(toolArgs.operation || "").trim();
let requestedProduct = normalizeProductType(toolArgs.productType || context.pendingRequestedProductHint || input.text || "");

if (!requestedProduct && availableProducts.length === 1 && operation !== "list_owned_products") {{
  requestedProduct = availableProducts[0];
}}
if (requestedProduct) {{
  api.addToContext("pendingRequestedProductHint", requestedProduct, "simple");
}}

const resolvedArgs = {{
  operation,
  requestSummary: String(toolArgs.requestSummary || context.pendingServiceRequest || "").trim(),
  productType: requestedProduct,
  transactionCount: Math.max(1, Math.min(10, Number(toolArgs.transactionCount || 5))),
  detailFocus: String(toolArgs.detailFocus || "").trim(),
}};
api.addToContext("resolvedServiceToolArgs", resolvedArgs, "simple");

if (operation === "list_owned_products") {{
  api.addToContext("toolDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction({{
      status: "ok",
      operation: "list_owned_products",
      activeAccountId: String(context.selectedAccountId || ""),
      availableProducts,
      requestSummary: resolvedArgs.requestSummary,
    }}),
    "simple"
  );
}} else if (!requestedProduct) {{
  api.addToContext("toolDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction({{
      status: "clarify_product",
      activeAccountId: String(context.selectedAccountId || ""),
      availableProducts,
      requestSummary: resolvedArgs.requestSummary,
      note: "Ask the customer which owned product they mean before proceeding.",
    }}),
    "simple"
  );
}} else if (!availableProducts.includes(requestedProduct)) {{
  api.addToContext("toolDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction({{
      status: "unsupported_product",
      activeAccountId: String(context.selectedAccountId || ""),
      requestedProduct,
      availableProducts,
      requestSummary: resolvedArgs.requestSummary,
      note: "Decline politely and list the owned products on the active account.",
    }}),
    "simple"
  );
}} else if (operation === "recent_transactions") {{
  api.addToContext("toolDecision", "fetch_transactions", "simple");
}} else {{
  api.addToContext("toolDecision", "fetch_product_summary", "simple");
}}
""".strip()


def product_summary_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.minimalServiceProductResult);
const resolvedArgs = context.resolvedServiceToolArgs || {{}};
const productKey = String(resolvedArgs.productType || "").trim();
const product = ((response.products || {{}})[productKey]) || {{}};
const summary = limitedProductSummary(product, productKey);

api.addToContext("minimalServiceProductResult", null, "simple");
api.addToContext(
  "toolFollowUpInstruction",
  buildAiToolInstruction({{
    status: "ok",
    operation: "product_summary",
    activeAccountId: String(context.selectedAccountId || ""),
    productType: productKey,
    detailFocus: String(resolvedArgs.detailFocus || ""),
    requestSummary: String(resolvedArgs.requestSummary || ""),
    data: summary,
  }}),
  "simple"
);
""".strip()


def transactions_result_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.minimalServiceTransactionsResult);
const resolvedArgs = context.resolvedServiceToolArgs || {{}};
const productKey = String(resolvedArgs.productType || "").trim();
const items = limitedTransactions(response, resolvedArgs.transactionCount || 5);

api.addToContext("minimalServiceTransactionsResult", null, "simple");
api.addToContext(
  "toolFollowUpInstruction",
  buildAiToolInstruction({{
    status: "ok",
    operation: "recent_transactions",
    activeAccountId: String(context.selectedAccountId || ""),
    productType: productKey,
    transactionCount: Number(resolvedArgs.transactionCount || 5),
    requestSummary: String(resolvedArgs.requestSummary || ""),
    transactions: items,
  }}),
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
        flow_reference_id = flow["referenceId"]

        initial_nodes = self.client.get_all(f"/v2.0/flows/{flow_id}/chart/nodes")
        start = next(node for node in initial_nodes if node["type"] == "start")

        bootstrap = self.create_node(
            flow_id,
            start["_id"],
            "append",
            "code",
            "Bootstrap Minimal Retrieval Banking Session",
            code_config(bootstrap_code()),
        )
        route = self.create_node(
            flow_id,
            bootstrap["_id"],
            "append",
            "code",
            "Route Minimal Retrieval Banking Session",
            code_config(route_code()),
        )

        service_ready_if = self.create_node(
            flow_id,
            route["_id"],
            "append",
            "if",
            "If Minimal Retrieval Service AI Ready",
            if_config("{{ context.routingStep }}", "service_ai"),
        )
        route_children = {node["type"]: node for node in self.relation_children(flow_id, service_ready_if["_id"])}
        service_then = route_children["then"]
        intake_else = route_children["else"]

        prepare_service = self.create_node(
            flow_id,
            service_then["_id"],
            "append",
            "code",
            "Prepare Minimal Retrieval Service AI Input",
            code_config(prepare_service_ai_input_code()),
        )
        service_ai_job = self.create_node(
            flow_id,
            prepare_service["_id"],
            "append",
            "aiAgentJob",
            "Minimal Retrieval Service AI",
            service_ai_job_config(ai_agent["referenceId"]),
        )

        prepare_intake = self.create_node(
            flow_id,
            intake_else["_id"],
            "append",
            "code",
            "Prepare Minimal Retrieval Intake AI Input",
            code_config(prepare_intake_ai_input_code()),
        )
        intake_ai_job = self.create_node(
            flow_id,
            prepare_intake["_id"],
            "append",
            "aiAgentJob",
            "Minimal Retrieval Intake AI",
            intake_ai_job_config(ai_agent["referenceId"]),
        )

        intake_children = {node["type"]: node for node in self.relation_children(flow_id, intake_ai_job["_id"])}
        intake_default = intake_children["aiAgentJobDefault"]
        intake_tool = intake_children["aiAgentJobTool"]
        self.update_node(flow_id, intake_default["_id"], "Default", {})
        self.update_node(flow_id, intake_tool["_id"], "Tool", service_intake_tool_config())

        intake_preflight = self.create_node(
            flow_id,
            intake_tool["_id"],
            "append",
            "code",
            "Capture Minimal Retrieval Intake",
            code_config(intake_preflight_code()),
        )

        lookup_if = self.create_node(
            flow_id,
            intake_preflight["_id"],
            "append",
            "if",
            "If Lookup Minimal Customer Profile",
            if_config("{{ context.intakeDecision }}", "lookup_customer"),
        )
        lookup_children = {node["type"]: node for node in self.relation_children(flow_id, lookup_if["_id"])}
        lookup_then = lookup_children["then"]
        lookup_else = lookup_children["else"]

        lookup_request = self.create_node(
            flow_id,
            lookup_then["_id"],
            "append",
            "httpRequest",
            "Load Minimal Customer Profile",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/customers?customer_id={{{{ context.lookupCustomerId }}}}&include_accounts=false",
                context_key="minimalProfileLookupResult",
            ),
        )
        lookup_process = self.create_node(
            flow_id,
            lookup_request["_id"],
            "append",
            "code",
            "Process Minimal Customer Profile",
            code_config(lookup_customer_result_code()),
        )
        lookup_verify_if = self.create_node(
            flow_id,
            lookup_process["_id"],
            "append",
            "if",
            "If Verify Immediately After Minimal Lookup",
            if_config("{{ context.lookupOutcome }}", "verify_now"),
        )
        lookup_verify_children = {
            node["type"]: node for node in self.relation_children(flow_id, lookup_verify_if["_id"])
        }
        lookup_verify_then = lookup_verify_children["then"]
        lookup_verify_else = lookup_verify_children["else"]

        verify_after_lookup = self.create_node(
            flow_id,
            lookup_verify_then["_id"],
            "append",
            "code",
            "Verify Passkey After Minimal Lookup",
            code_config(verify_passkey_code()),
        )
        lookup_prompt_say = self.create_node(
            flow_id,
            lookup_verify_else["_id"],
            "append",
            "say",
            "Minimal Lookup Prompt Message",
            say_config("{{ context.toolResponseMessage }}"),
        )
        self.create_node(
            flow_id,
            lookup_prompt_say["_id"],
            "append",
            "aiAgentToolAnswer",
            "Minimal Lookup Prompt Follow Up",
            tool_answer_config(),
        )

        verify_if = self.create_node(
            flow_id,
            lookup_else["_id"],
            "append",
            "if",
            "If Verify Passkey For Minimal Retrieval",
            if_config("{{ context.intakeDecision }}", "verify_passkey"),
        )
        verify_children = {node["type"]: node for node in self.relation_children(flow_id, verify_if["_id"])}
        verify_then = verify_children["then"]
        verify_else = verify_children["else"]

        verify_direct = self.create_node(
            flow_id,
            verify_then["_id"],
            "append",
            "code",
            "Verify Passkey For Minimal Retrieval",
            code_config(verify_passkey_code()),
        )

        account_if = self.create_node(
            flow_id,
            verify_else["_id"],
            "append",
            "if",
            "If Process Account Selection For Minimal Retrieval",
            if_config("{{ context.intakeDecision }}", "process_account_selection"),
        )
        account_children = {node["type"]: node for node in self.relation_children(flow_id, account_if["_id"])}
        account_then = account_children["then"]
        account_else = account_children["else"]

        account_selection = self.create_node(
            flow_id,
            account_then["_id"],
            "append",
            "code",
            "Process Minimal Account Selection",
            code_config(account_selection_code()),
        )
        account_selected_if = self.create_node(
            flow_id,
            account_selection["_id"],
            "append",
            "if",
            "If Minimal Account Selection Resolved",
            if_config("{{ context.accountSelectionResolved }}", "true"),
        )
        account_selected_children = {
            node["type"]: node for node in self.relation_children(flow_id, account_selected_if["_id"])
        }
        account_selected_then = account_selected_children["then"]
        account_selected_else = account_selected_children["else"]

        selected_product_request = self.create_node(
            flow_id,
            account_selected_then["_id"],
            "append",
            "httpRequest",
            "Load Products After Account Selection",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/products",
                context_key="productDirectoryLookupResult",
            ),
        )
        selected_product_process = self.create_node(
            flow_id,
            selected_product_request["_id"],
            "append",
            "code",
            "Process Product Directory After Account Selection",
            code_config(product_directory_result_code()),
        )
        self.create_node(
            flow_id,
            selected_product_process["_id"],
            "append",
            "goTo",
            "Go To Service AI After Minimal Account Selection",
            {
                "flowNode": {
                    "flow": flow_reference_id,
                    "node": prepare_service["referenceId"],
                },
                "absorbContext": False,
                "executionMode": "continue",
                "injectedText": "",
                "injectedData": "{}",
                "parseIntents": False,
                "parseKeyphrases": False,
            },
        )
        account_retry_say = self.create_node(
            flow_id,
            account_selected_else["_id"],
            "append",
            "say",
            "Minimal Account Selection Retry Message",
            say_config("{{ context.toolResponseMessage }}"),
        )
        self.create_node(
            flow_id,
            account_retry_say["_id"],
            "append",
            "aiAgentToolAnswer",
            "Minimal Account Selection Retry Follow Up",
            tool_answer_config(),
        )

        load_products_if = self.create_node(
            flow_id,
            account_else["_id"],
            "append",
            "if",
            "If Load Products Directly",
            if_config("{{ context.intakeDecision }}", "load_products"),
        )
        load_products_children = {
            node["type"]: node for node in self.relation_children(flow_id, load_products_if["_id"])
        }
        load_products_then = load_products_children["then"]
        load_products_else = load_products_children["else"]

        direct_product_request = self.create_node(
            flow_id,
            load_products_then["_id"],
            "append",
            "httpRequest",
            "Load Products For Single Account",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/products",
                context_key="productDirectoryLookupResult",
            ),
        )
        direct_product_process = self.create_node(
            flow_id,
            direct_product_request["_id"],
            "append",
            "code",
            "Process Product Directory For Single Account",
            code_config(product_directory_result_code()),
        )
        self.create_node(
            flow_id,
            direct_product_process["_id"],
            "append",
            "goTo",
            "Go To Service AI After Direct Product Load",
            {
                "flowNode": {
                    "flow": flow_reference_id,
                    "node": prepare_service["referenceId"],
                },
                "absorbContext": False,
                "executionMode": "continue",
                "injectedText": "",
                "injectedData": "{}",
                "parseIntents": False,
                "parseKeyphrases": False,
            },
        )

        ready_if = self.create_node(
            flow_id,
            load_products_else["_id"],
            "append",
            "if",
            "If Minimal Retrieval Ready For Service",
            if_config("{{ context.intakeDecision }}", "ready_for_service"),
        )
        ready_children = {node["type"]: node for node in self.relation_children(flow_id, ready_if["_id"])}
        ready_then = ready_children["then"]
        ready_else = ready_children["else"]

        self.create_node(
            flow_id,
            ready_then["_id"],
            "append",
            "goTo",
            "Go To Minimal Retrieval Service AI",
            {
                "flowNode": {
                    "flow": flow_reference_id,
                    "node": prepare_service["referenceId"],
                },
                "absorbContext": False,
                "executionMode": "continue",
                "injectedText": "",
                "injectedData": "{}",
                "parseIntents": False,
                "parseKeyphrases": False,
            },
        )
        generic_prompt_say = self.create_node(
            flow_id,
            ready_else["_id"],
            "append",
            "say",
            "Minimal Retrieval Deterministic Prompt",
            say_config("{{ context.toolResponseMessage }}"),
        )
        self.create_node(
            flow_id,
            generic_prompt_say["_id"],
            "append",
            "aiAgentToolAnswer",
            "Minimal Retrieval Deterministic Prompt Follow Up",
            tool_answer_config(),
        )

        def attach_verified_account_chain(verify_node: dict[str, Any], label_prefix: str) -> None:
            verify_outcome_if = self.create_node(
                flow_id,
                verify_node["_id"],
                "append",
                "if",
                f"If {label_prefix} Load Accounts",
                if_config("{{ context.verificationOutcome }}", "load_accounts"),
            )
            verify_outcome_children = {
                node["type"]: node for node in self.relation_children(flow_id, verify_outcome_if["_id"])
            }
            verify_load_then = verify_outcome_children["then"]
            verify_prompt_else = verify_outcome_children["else"]

            accounts_request = self.create_node(
                flow_id,
                verify_load_then["_id"],
                "append",
                "httpRequest",
                f"Load Account Directory After {label_prefix}",
                http_request_config(
                    f"{FAKE_BANKING_API_BASE_URL}/customers/{{{{ context.lookupCustomerId }}}}/accounts",
                    context_key="accountDirectoryLookupResult",
                ),
            )
            accounts_process = self.create_node(
                flow_id,
                accounts_request["_id"],
                "append",
                "code",
                f"Process Account Directory After {label_prefix}",
                code_config(account_directory_result_code()),
            )

            account_outcome_if = self.create_node(
                flow_id,
                accounts_process["_id"],
                "append",
                "if",
                f"If {label_prefix} Single Account",
                if_config("{{ context.accountDirectoryOutcome }}", "load_products"),
            )
            account_outcome_children = {
                node["type"]: node for node in self.relation_children(flow_id, account_outcome_if["_id"])
            }
            single_account_then = account_outcome_children["then"]
            multi_account_else = account_outcome_children["else"]

            single_product_request = self.create_node(
                flow_id,
                single_account_then["_id"],
                "append",
                "httpRequest",
                f"Load Product Directory After {label_prefix}",
                http_request_config(
                    f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/products",
                    context_key="productDirectoryLookupResult",
                ),
            )
            single_product_process = self.create_node(
                flow_id,
                single_product_request["_id"],
                "append",
                "code",
                f"Process Product Directory After {label_prefix}",
                code_config(product_directory_result_code()),
            )
            self.create_node(
                flow_id,
                single_product_process["_id"],
                "append",
                "goTo",
                f"Go To Service AI After {label_prefix}",
                {
                    "flowNode": {
                        "flow": flow_reference_id,
                        "node": prepare_service["referenceId"],
                    },
                    "absorbContext": False,
                    "executionMode": "continue",
                    "injectedText": "",
                    "injectedData": "{}",
                    "parseIntents": False,
                    "parseKeyphrases": False,
                },
            )

            multi_outcome_if = self.create_node(
                flow_id,
                multi_account_else["_id"],
                "append",
                "if",
                f"If {label_prefix} Needs Account Selection",
                if_config("{{ context.accountDirectoryOutcome }}", "process_account_selection"),
            )
            multi_outcome_children = {
                node["type"]: node for node in self.relation_children(flow_id, multi_outcome_if["_id"])
            }
            select_then = multi_outcome_children["then"]
            prompt_else = multi_outcome_children["else"]

            inline_selection = self.create_node(
                flow_id,
                select_then["_id"],
                "append",
                "code",
                f"Process Account Selection After {label_prefix}",
                code_config(account_selection_code()),
            )
            inline_selection_if = self.create_node(
                flow_id,
                inline_selection["_id"],
                "append",
                "if",
                f"If {label_prefix} Account Selection Resolved",
                if_config("{{ context.accountSelectionResolved }}", "true"),
            )
            inline_selection_children = {
                node["type"]: node for node in self.relation_children(flow_id, inline_selection_if["_id"])
            }
            inline_selected_then = inline_selection_children["then"]
            inline_selected_else = inline_selection_children["else"]

            inline_product_request = self.create_node(
                flow_id,
                inline_selected_then["_id"],
                "append",
                "httpRequest",
                f"Load Product Directory After {label_prefix} Selection",
                http_request_config(
                    f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/products",
                    context_key="productDirectoryLookupResult",
                ),
            )
            inline_product_process = self.create_node(
                flow_id,
                inline_product_request["_id"],
                "append",
                "code",
                f"Process Product Directory After {label_prefix} Selection",
                code_config(product_directory_result_code()),
            )
            self.create_node(
                flow_id,
                inline_product_process["_id"],
                "append",
                "goTo",
                f"Go To Service AI After {label_prefix} Selection",
                {
                    "flowNode": {
                        "flow": flow_reference_id,
                        "node": prepare_service["referenceId"],
                    },
                    "absorbContext": False,
                    "executionMode": "continue",
                    "injectedText": "",
                    "injectedData": "{}",
                    "parseIntents": False,
                    "parseKeyphrases": False,
                },
            )

            retry_say = self.create_node(
                flow_id,
                inline_selected_else["_id"],
                "append",
                "say",
                f"{label_prefix} Account Retry Message",
                say_config("{{ context.toolResponseMessage }}"),
            )
            self.create_node(
                flow_id,
                retry_say["_id"],
                "append",
                "aiAgentToolAnswer",
                f"{label_prefix} Account Retry Follow Up",
                tool_answer_config(),
            )

            prompt_say = self.create_node(
                flow_id,
                prompt_else["_id"],
                "append",
                "say",
                f"{label_prefix} Account Prompt Message",
                say_config("{{ context.toolResponseMessage }}"),
            )
            self.create_node(
                flow_id,
                prompt_say["_id"],
                "append",
                "aiAgentToolAnswer",
                f"{label_prefix} Account Prompt Follow Up",
                tool_answer_config(),
            )

            verify_prompt_say = self.create_node(
                flow_id,
                verify_prompt_else["_id"],
                "append",
                "say",
                f"{label_prefix} Verification Prompt Message",
                say_config("{{ context.toolResponseMessage }}"),
            )
            self.create_node(
                flow_id,
                verify_prompt_say["_id"],
                "append",
                "aiAgentToolAnswer",
                f"{label_prefix} Verification Prompt Follow Up",
                tool_answer_config(),
            )

        attach_verified_account_chain(verify_after_lookup, "Lookup Verification")
        attach_verified_account_chain(verify_direct, "Direct Verification")

        service_children = {node["type"]: node for node in self.relation_children(flow_id, service_ai_job["_id"])}
        service_default = service_children["aiAgentJobDefault"]
        service_tool = service_children["aiAgentJobTool"]
        self.update_node(flow_id, service_default["_id"], "Default", {})
        self.update_node(flow_id, service_tool["_id"], "Tool", account_information_tool_config())

        service_preflight = self.create_node(
            flow_id,
            service_tool["_id"],
            "append",
            "code",
            "Preflight Minimal Account Service Request",
            code_config(service_preflight_code()),
        )
        service_execute_if = self.create_node(
            flow_id,
            service_preflight["_id"],
            "append",
            "if",
            "If Minimal Account Service Needs External Fetch",
            if_config("{{ context.toolDecision }}", "respond", operand="neq"),
        )
        service_execute_children = {
            node["type"]: node for node in self.relation_children(flow_id, service_execute_if["_id"])
        }
        service_fetch_then = service_execute_children["then"]
        service_respond_else = service_execute_children["else"]

        self.create_node(
            flow_id,
            service_respond_else["_id"],
            "append",
            "aiAgentToolAnswer",
            "Minimal Account Service Immediate Answer",
            tool_answer_config(),
        )

        fetch_transactions_if = self.create_node(
            flow_id,
            service_fetch_then["_id"],
            "append",
            "if",
            "If Fetch Minimal Transactions",
            if_config("{{ context.toolDecision }}", "fetch_transactions"),
        )
        fetch_children = {
            node["type"]: node for node in self.relation_children(flow_id, fetch_transactions_if["_id"])
        }
        fetch_transactions_then = fetch_children["then"]
        fetch_product_else = fetch_children["else"]

        transactions_request = self.create_node(
            flow_id,
            fetch_transactions_then["_id"],
            "append",
            "httpRequest",
            "Load Minimal Product Transactions",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/transactions/{{{{ context.resolvedServiceToolArgs.productType }}}}",
                context_key="minimalServiceTransactionsResult",
            ),
        )
        transactions_process = self.create_node(
            flow_id,
            transactions_request["_id"],
            "append",
            "code",
            "Process Minimal Product Transactions",
            code_config(transactions_result_code()),
        )
        self.create_node(
            flow_id,
            transactions_process["_id"],
            "append",
            "aiAgentToolAnswer",
            "Minimal Product Transactions Answer",
            tool_answer_config(),
        )

        product_request = self.create_node(
            flow_id,
            fetch_product_else["_id"],
            "append",
            "httpRequest",
            "Load Minimal Product Summary Source",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/products",
                context_key="minimalServiceProductResult",
            ),
        )
        product_process = self.create_node(
            flow_id,
            product_request["_id"],
            "append",
            "code",
            "Process Minimal Product Summary",
            code_config(product_summary_result_code()),
        )
        self.create_node(
            flow_id,
            product_process["_id"],
            "append",
            "aiAgentToolAnswer",
            "Minimal Product Summary Answer",
            tool_answer_config(),
        )

        return {
            "ai_agent": ai_agent,
            "flow": flow,
            "service_ai_job": service_ai_job,
            "intake_ai_job": intake_ai_job,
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
    print(f"Intake AI node: {result['intake_ai_job']['referenceId']}")
    print(f"Service AI node: {result['service_ai_job']['referenceId']}")
    print(f"Packages exported after build: {EXPORT_PACKAGES_AFTER_BUILD}")


if __name__ == "__main__":
    main()
