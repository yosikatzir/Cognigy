#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import json
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from cognigy_repo.client import CognigyClient
from cognigy_repo.config import Config


FLOW_BASE_NAME = "Banking - Call Center - Deterministic Demo"
FLOW_DESCRIPTION = (
    "Deterministic customer identification and passkey verification, followed by "
    "AI intent routing with product-gated mock banking tools."
)
AI_AGENT_NAME = "Leumi Banking Call Center Bot"

PRODUCT_KEYS = [
    "checkings",
    "savings",
    "loans",
    "credit_cards",
    "mortgages",
    "investments",
    "foreign_exchange",
]

SELF_SERVICE_URLS = {
    "checkings": "https://leumi.co.il/checkings",
    "savings": "https://leumi.co.il/savings",
    "loans": "https://leumi.co.il/loans",
    "credit_cards": "https://leumi.co.il/credit-cards",
    "mortgages": "https://leumi.co.il/mortgages",
    "investments": "https://leumi.co.il/investments",
    "foreign_exchange": "https://leumi.co.il/foreign-exchange",
}

PRODUCT_LABELS = {
    "en": {
        "checkings": "checkings",
        "savings": "savings",
        "loans": "loans",
        "credit_cards": "credit cards",
        "mortgages": "mortgages",
        "investments": "investments",
        "foreign_exchange": "foreign exchange",
    },
    "he": {
        "checkings": "חשבון עו״ש",
        "savings": "חסכונות",
        "loans": "הלוואות",
        "credit_cards": "כרטיסי אשראי",
        "mortgages": "משכנתאות",
        "investments": "השקעות",
        "foreign_exchange": "מטבע חוץ",
    },
    "ar": {
        "checkings": "الحساب الجاري",
        "savings": "حسابات التوفير",
        "loans": "القروض",
        "credit_cards": "بطاقات الائتمان",
        "mortgages": "الرهون العقارية",
        "investments": "الاستثمارات",
        "foreign_exchange": "العملات الأجنبية",
    },
}

I18N = {
    "en": {
        "passkey_prompt": "Hello {firstName}. I found these products on your profile: {products}. Please enter your personal passkey to continue.",
        "customer_not_found": "I could not find a customer with that identifier. Please try again with your customer ID or account number.",
        "verification_failed": "The personal passkey did not match our records. Please try again.",
        "verification_complete": "Thank you, {firstName}. You are now verified.",
        "low_balance": "Your available cash balance is {amount}, which is below 5,000 NIS.",
        "high_balance_offer": "Your available cash balance is {amount}. Because it is above 50,000 NIS and you already have an investment product, I can also help with investment requests today.",
        "post_verify_default": "How can I help you today?",
        "self_service": "For future requests, you can also complete this here: {url}.",
        "tool_success": "The mock {product} function completed successfully.",
        "tool_failure": "The mock {product} function returned a failure.",
        "tool_not_owned": "You do not own a {product} product. The products on your profile are: {products}.",
        "tool_follow_up": "Ask briefly whether the customer needs anything else with one of their owned products. Do not repeat the deterministic result verbatim.",
        "needs_verification": "The customer is not verified. Ask them to complete verification first.",
        "identifier_prompt": "Please enter your customer ID or account number.",
    },
    "he": {
        "passkey_prompt": "שלום {firstName}. מצאתי בפרופיל שלך את המוצרים הבאים: {products}. כדי להמשיך, נא להקליד את קוד האימות האישי שלך.",
        "customer_not_found": "לא מצאתי לקוח עם המזהה הזה. נסה שוב עם מספר לקוח או מספר חשבון.",
        "verification_failed": "קוד האימות האישי לא תאם לרישומים שלנו. נסה שוב.",
        "verification_complete": "תודה {firstName}. האימות הושלם בהצלחה.",
        "low_balance": "יתרת המזומן הזמינה שלך היא {amount}, והיא נמוכה מ-5,000 ש\"ח.",
        "high_balance_offer": "יתרת המזומן הזמינה שלך היא {amount}. מכיוון שהיא גבוהה מ-50,000 ש\"ח וכבר יש לך מוצר השקעות, אני יכול לעזור גם בבקשות השקעה.",
        "post_verify_default": "איך אפשר לעזור לך היום?",
        "self_service": "להבא, אפשר לבצע את הפעולה גם כאן: {url}.",
        "tool_success": "פונקציית הדמה עבור {product} הושלמה בהצלחה.",
        "tool_failure": "פונקציית הדמה עבור {product} החזירה כישלון.",
        "tool_not_owned": "אין לך מוצר מסוג {product}. המוצרים שמופיעים בפרופיל שלך הם: {products}.",
        "tool_follow_up": "שאל בקצרה אם הלקוח צריך עזרה נוספת עם אחד המוצרים שבבעלותו. אל תחזור מילה במילה על התוצאה הדטרמיניסטית.",
        "needs_verification": "הלקוח עדיין לא אומת. בקש ממנו להשלים אימות קודם.",
        "identifier_prompt": "נא להזין מספר לקוח או מספר חשבון.",
    },
    "ar": {
        "passkey_prompt": "مرحباً {firstName}. لقد وجدت في ملفك هذه المنتجات: {products}. للمتابعة، يرجى إدخال رمز المرور الشخصي الخاص بك.",
        "customer_not_found": "لم أتمكن من العثور على عميل بهذا المعرّف. يرجى المحاولة مرة أخرى باستخدام رقم العميل أو رقم الحساب.",
        "verification_failed": "رمز المرور الشخصي لا يطابق سجلاتنا. يرجى المحاولة مرة أخرى.",
        "verification_complete": "شكراً {firstName}. تم التحقق منك بنجاح.",
        "low_balance": "رصيدك النقدي المتاح هو {amount}، وهو أقل من 5,000 شيكل.",
        "high_balance_offer": "رصيدك النقدي المتاح هو {amount}. وبما أنه أعلى من 50,000 شيكل ولديك بالفعل منتج استثماري، يمكنني أيضاً مساعدتك في طلبات الاستثمار.",
        "post_verify_default": "كيف يمكنني مساعدتك اليوم؟",
        "self_service": "في المستقبل، يمكنك أيضاً تنفيذ هذا الإجراء من هنا: {url}.",
        "tool_success": "تم تنفيذ وظيفة المحاكاة الخاصة بـ {product} بنجاح.",
        "tool_failure": "أرجعت وظيفة المحاكاة الخاصة بـ {product} نتيجة فشل.",
        "tool_not_owned": "أنت لا تملك منتج {product}. المنتجات الموجودة في ملفك هي: {products}.",
        "tool_follow_up": "اسأل باختصار ما إذا كان العميل يحتاج إلى مساعدة إضافية مع أحد المنتجات التي يملكها. لا تكرر النتيجة الحتمية حرفياً.",
        "needs_verification": "العميل غير موثق بعد. اطلب منه إكمال التحقق أولاً.",
        "identifier_prompt": "يرجى إدخال رقم العميل أو رقم الحساب.",
    },
}

MOCK_CUSTOMERS = [
    {
        "customerId": "100100",
        "accountNumber": "CHK-1001",
        "firstName": "Dana",
        "lastName": "Levi",
        "personalPasskey": "2468",
        "preferredLanguage": "he",
        "products": ["checkings", "savings", "credit_cards"],
        "cashBalanceNis": 4200,
        "mockOutcomes": {
            "checkings": "success",
            "savings": "success",
            "credit_cards": "failure",
        },
    },
    {
        "customerId": "200200",
        "accountNumber": "CHK-2002",
        "firstName": "Omar",
        "lastName": "Haddad",
        "personalPasskey": "1357",
        "preferredLanguage": "ar",
        "products": ["checkings", "loans", "foreign_exchange"],
        "cashBalanceNis": 18250,
        "mockOutcomes": {
            "checkings": "success",
            "loans": "success",
            "foreign_exchange": "failure",
        },
    },
    {
        "customerId": "300300",
        "accountNumber": "CHK-3003",
        "firstName": "Maya",
        "lastName": "Cohen",
        "personalPasskey": "9999",
        "preferredLanguage": "en",
        "products": ["checkings", "savings", "mortgages", "investments"],
        "cashBalanceNis": 78000,
        "mockOutcomes": {
            "checkings": "success",
            "savings": "success",
            "mortgages": "failure",
            "investments": "success",
        },
    },
]

AI_AGENT_RESOURCE_PAYLOAD = {
    "name": AI_AGENT_NAME,
    "image": "default-avatar:6",
    "imageOptimizedFormat": True,
    "knowledgeReferenceId": None,
    "description": (
        "A Leumi banking call center bot that performs deterministic security steps in the Flow "
        "and uses AI only for verified intent routing across owned banking products."
    ),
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
        "- Use the verified customer's preferred language from the Flow context.\n"
        "- Stay concise and call-center oriented.\n"
        "- The Flow performs identification, passkey verification, product ownership checks, "
        "URL prompts, and mock function execution deterministically.\n"
        "- Your job is to understand the customer intent and select the correct owned-product tool."
    ),
}


def tool_id_for(product_key: str) -> str:
    return f"{product_key}_service"


def product_title(product_key: str) -> str:
    return PRODUCT_LABELS["en"][product_key].title()


def say_payload(text: str) -> dict[str, Any]:
    return {
        "data": "",
        "linear": False,
        "loop": False,
        "text": [text],
        "type": "text",
        "_cognigy": {},
        "_data": {
            "_cognigy": {},
        },
    }


def say_config(text: str) -> dict[str, Any]:
    return {
        "say": say_payload(text),
        "handoverOutput": "userAndAgent",
        "preventTranscript": False,
        "generativeAI_rephraseOutputMode": "userInputs",
        "generativeAI_amountOfLastUserInputs": 5,
        "generativeAI_customInputs": "",
        "generativeAI_temperature": 0.7,
    }


def question_config(prompt: str, context_key: str, regex: str | None = None) -> dict[str, Any]:
    return {
        "type": "text",
        "say": say_payload(prompt),
        "validationMessage": "Not sure I understood this correctly.",
        "repromptCondition": "",
        "repromptType": "text",
        "repromptSay": say_payload("Sorry, I didn't understand that correctly."),
        "repromptLLMProvider": "default",
        "repromptLLMPrompt": (
            "You are a chatbot that helps a user. "
            "Guide the user back to the requested value and ask again."
        ),
        "repromptLLMStream": False,
        "repromptLLMTurns": 3,
        "repromptLLMStreamStopTokens": [".", "!", "?", "\\n"],
        "repromptFlowNode": "",
        "repromptParseIntents": True,
        "repromptParseKeyphrases": True,
        "repromptAbsorbContext": "",
        "validationRepeat": True,
        "skipRepromptOnIntent": False,
        "keyphraseTag": "",
        "usePositiveOnly": "",
        "regex": regex or "",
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
            "additionalProperties": [
                {"key": "Key name", "value": "Value from Cognigy"}
            ],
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
            "additionalProperties": [
                {"key": "Key name", "value": "Value from Cognigy"}
            ],
        },
        "escalateIntentsHandoverAdditionalCategoryIds": [],
        "escalateIntentsRepromptPrevention": True,
        "reconfirmationBehaviour": "none",
        "reconfirmationQuestion": "I heard you say [ANSWER]. Is that correct?",
        "reconfirmationQuestionReprompt": "I'm not sure I got that right.",
        "llmEntityExtractLLMProviderReferenceId": "default",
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


def ai_agent_job_config(ai_agent_reference_id: str) -> dict[str, Any]:
    return {
        "aiAgent": ai_agent_reference_id,
        "llmProviderReferenceId": "default",
        "name": "Verified Banking Intent Router",
        "description": (
            "Understand the verified customer's banking intent and route only to owned product tools."
        ),
        "instructions": (
            "You are the Leumi banking call center assistant.\n"
            "- The customer has already been identified and verified deterministically by the Flow.\n"
            "- Speak only in the customer's preferred language from {{ context.customerProfile.preferredLanguage }}.\n"
            "- Use the customer's first name if it is available in {{ context.customerProfile.firstName }}.\n"
            "- The owned products are listed in {{ context.customerProfile.products }}. Only help with those products.\n"
            "- If the customer asks for a product they do not own, explain that only owned products are supported and ask about one of their owned products.\n"
            "- Do not mention self-service URLs proactively. The deterministic Flow will present the URL immediately before tool execution.\n"
            "- Do not claim any action succeeded until the deterministic tool result is returned to you.\n"
            "- If no tool is needed, answer briefly and clearly in the preferred language."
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
        "maxTokens": 4000,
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
        "contextKey": "aiAgentOutput",
        "outputImmediately": True,
        "streamStopTokens": [".", "!", "?", "\\n"],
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


def tool_config(product_key: str) -> dict[str, Any]:
    label = product_title(product_key)
    return {
        "toolId": tool_id_for(product_key),
        "description": (
            f"Use this tool for customer requests related to {PRODUCT_LABELS['en'][product_key]}. "
            "Only use it when the customer intent clearly matches this product."
        ),
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": {
                    "customerRequest": {
                        "type": "string",
                        "description": f"A short summary of the customer's {label} request.",
                    }
                },
                "required": ["customerRequest"],
                "additionalProperties": False,
            },
            ensure_ascii=False,
            indent=2,
        ),
        "debugMessage": True,
        "condition": "",
    }


def load_mock_data_code() -> str:
    return f"""
const mockCustomers = {json.dumps(MOCK_CUSTOMERS, ensure_ascii=False, indent=2)};
const selfServiceCatalog = {json.dumps(SELF_SERVICE_URLS, ensure_ascii=False, indent=2)};
const productCatalog = {json.dumps(PRODUCT_LABELS, ensure_ascii=False, indent=2)};
const i18nCatalog = {json.dumps(I18N, ensure_ascii=False, indent=2)};

api.addToContext("mockCustomers", mockCustomers, "simple");
api.addToContext("selfServiceCatalog", selfServiceCatalog, "simple");
api.addToContext("productCatalog", productCatalog, "simple");
api.addToContext("i18nCatalog", i18nCatalog, "simple");

if (typeof context.authenticated === "undefined") {{
  api.addToContext("authenticated", false, "simple");
}}

if (typeof context.advisoryShown === "undefined") {{
  api.addToContext("advisoryShown", false, "simple");
}}
""".strip()


def prepare_ai_input_code() -> str:
    return """
input.customerInput = input.text || "";
""".strip()


def identify_customer_code() -> str:
    return """
const customers = context.mockCustomers || [];
const i18nCatalog = context.i18nCatalog || {};
const productCatalog = context.productCatalog || {};

function getLanguageValue(language) {
  return i18nCatalog[language] ? language : "en";
}

function t(language, key, variables = {}) {
  const activeLanguage = getLanguageValue(language);
  let template = (i18nCatalog[activeLanguage] || {})[key] || (i18nCatalog.en || {})[key] || "";
  for (const [name, value] of Object.entries(variables)) {
    template = template.replaceAll(`{${name}}`, String(value));
  }
  return template.trim();
}

function localizeProduct(language, productKey) {
  return ((productCatalog[language] || {})[productKey]) || ((productCatalog.en || {})[productKey]) || productKey;
}

function joinProducts(language, productKeys) {
  return (productKeys || []).map((productKey) => localizeProduct(language, productKey)).join(", ");
}

const lookupValue = String(context.customerLookupInput || "").trim().toLowerCase();
const matchedCustomer = customers.find((customer) => {
  return [customer.customerId, customer.accountNumber].some((value) => String(value).trim().toLowerCase() === lookupValue);
});

if (!matchedCustomer) {
  api.addToContext("customerFound", false, "simple");
  api.addToContext("customerProfile", null, "simple");
  api.addToContext("passkeyPrompt", "", "simple");
  api.addToContext("customerNotFoundPrompt", t("en", "customer_not_found"), "simple");
  api.addToContext("authenticated", false, "simple");
} else {
  const language = getLanguageValue(matchedCustomer.preferredLanguage);
  const products = joinProducts(language, matchedCustomer.products || []);
  api.addToContext("customerFound", true, "simple");
  api.addToContext("customerProfile", matchedCustomer, "simple");
  api.addToContext("customerNotFoundPrompt", "", "simple");
  api.addToContext(
    "passkeyPrompt",
    t(language, "passkey_prompt", {
      firstName: matchedCustomer.firstName || "Customer",
      products,
    }),
    "simple"
  );
  api.addToContext("authenticated", false, "simple");
}
""".strip()


def verify_passkey_code() -> str:
    return """
const i18nCatalog = context.i18nCatalog || {};
const customer = context.customerProfile || {};

function getLanguageValue(language) {
  return i18nCatalog[language] ? language : "en";
}

function t(language, key, variables = {}) {
  const activeLanguage = getLanguageValue(language);
  let template = (i18nCatalog[activeLanguage] || {})[key] || (i18nCatalog.en || {})[key] || "";
  for (const [name, value] of Object.entries(variables)) {
    template = template.replaceAll(`{${name}}`, String(value));
  }
  return template.trim();
}

function formatMoney(value) {
  const rounded = Math.round(Number(value || 0));
  const digits = String(Math.abs(rounded)).split("");
  let formatted = "";

  for (let index = 0; index < digits.length; index += 1) {
    const remaining = digits.length - index;
    formatted += digits[index];
    if (remaining > 1 && remaining % 3 === 1) {
      formatted += ",";
    }
  }

  if (rounded < 0) {
    formatted = "-" + formatted;
  }

  return formatted + " NIS";
}

const language = getLanguageValue(customer.preferredLanguage);
const enteredPasskey = String(context.enteredPasskey || "").trim();
const verified = Boolean(customer.personalPasskey) && enteredPasskey === String(customer.personalPasskey);
const balance = Number(customer.cashBalanceNis || 0);
const ownsInvestments = (customer.products || []).includes("investments");

let postVerifyPrompt = "";
let verificationFailurePrompt = t(language, "verification_failed");

if (verified) {
  postVerifyPrompt = t(language, "verification_complete", {
    firstName: customer.firstName || "Customer",
  });

  if (balance < 5000) {
    postVerifyPrompt += " " + t(language, "low_balance", {
      amount: formatMoney(balance),
    });
  } else if (balance > 50000 && ownsInvestments) {
    postVerifyPrompt += " " + t(language, "high_balance_offer", {
      amount: formatMoney(balance),
    });
  }

  postVerifyPrompt += " " + t(language, "post_verify_default");
}

api.addToContext("verificationPassed", verified, "simple");
api.addToContext("authenticated", verified, "simple");
api.addToContext("postVerifyPrompt", postVerifyPrompt.trim(), "simple");
api.addToContext("verificationFailurePrompt", verificationFailurePrompt, "simple");
api.addToContext("advisoryShown", verified, "simple");
""".strip()


def tool_prelude_code(product_key: str) -> str:
    return f"""
const productKey = {json.dumps(product_key)};
const customer = context.customerProfile || {{}};
const i18nCatalog = context.i18nCatalog || {{}};
const selfServiceCatalog = context.selfServiceCatalog || {{}};

function getLanguageValue(language) {{
  return i18nCatalog[language] ? language : "en";
}}

function t(language, key, variables = {{}}) {{
  const activeLanguage = getLanguageValue(language);
  let template = (i18nCatalog[activeLanguage] || {{}})[key] || (i18nCatalog.en || {{}})[key] || "";
  for (const [name, value] of Object.entries(variables)) {{
    template = template.replaceAll(`{{${{name}}}}`, String(value));
  }}
  return template.trim();
}}

const language = getLanguageValue(customer.preferredLanguage);
const url = selfServiceCatalog[productKey] || "https://leumi.co.il/XXXX";
api.addToContext("toolPreludeMessage", t(language, "self_service", {{ url }}), "simple");
""".strip()


def tool_result_code(product_key: str) -> str:
    return f"""
const productKey = {json.dumps(product_key)};
const customer = context.customerProfile || {{}};
const i18nCatalog = context.i18nCatalog || {{}};
const productCatalog = context.productCatalog || {{}};
const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};

function getLanguageValue(language) {{
  return i18nCatalog[language] ? language : "en";
}}

function t(language, key, variables = {{}}) {{
  const activeLanguage = getLanguageValue(language);
  let template = (i18nCatalog[activeLanguage] || {{}})[key] || (i18nCatalog.en || {{}})[key] || "";
  for (const [name, value] of Object.entries(variables)) {{
    template = template.replaceAll(`{{${{name}}}}`, String(value));
  }}
  return template.trim();
}}

function localizeProduct(language, productKeyValue) {{
  return ((productCatalog[language] || {{}})[productKeyValue]) || ((productCatalog.en || {{}})[productKeyValue]) || productKeyValue;
}}

function joinProducts(language, productKeys) {{
  return (productKeys || []).map((item) => localizeProduct(language, item)).join(", ");
}}

const language = getLanguageValue(customer.preferredLanguage);
const products = customer.products || [];
const ownsProduct = products.includes(productKey);
const localizedProduct = localizeProduct(language, productKey);
let deterministicCustomerMessage = "";
let toolFollowUpInstruction = "";

if (!context.authenticated) {{
  deterministicCustomerMessage = t(language, "needs_verification");
  toolFollowUpInstruction = t(language, "needs_verification");
}} else if (!ownsProduct) {{
  deterministicCustomerMessage = t(language, "tool_not_owned", {{
    product: localizedProduct,
    products: joinProducts(language, products),
  }});
  toolFollowUpInstruction = t(language, "tool_follow_up");
}} else {{
  const outcome = (customer.mockOutcomes || {{}})[productKey] || "success";
  if (outcome === "success") {{
    deterministicCustomerMessage = t(language, "tool_success", {{
      product: localizedProduct,
    }});
  }} else {{
    deterministicCustomerMessage = t(language, "tool_failure", {{
      product: localizedProduct,
    }});
  }}
  toolFollowUpInstruction = t(language, "tool_follow_up");
}}

api.addToContext("toolCustomerMessage", deterministicCustomerMessage, "simple");
api.addToContext("toolFollowUpInstruction", toolFollowUpInstruction, "simple");
api.addToContext("lastToolRequest", toolArgs.customerRequest || "", "simple");
""".strip()


def tool_answer_config() -> dict[str, Any]:
    return {
        "answer": "{{ context.toolFollowUpInstruction }}",
        "debugToolAnswer": False,
    }


def exact_match(items: list[dict[str, Any]], name: str) -> dict[str, Any] | None:
    matches = [item for item in items if item.get("name") == name]
    return matches[0] if matches else None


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

        load_data = self.create_node(flow_id, start["_id"], "append", "code", "Load Mock Customer Data", code_config(load_mock_data_code()))
        auth_if = self.create_node(
            flow_id,
            load_data["_id"],
            "append",
            "if",
            "If Authenticated",
            if_config("{{ context.authenticated }}", "true"),
        )
        auth_children = {node["type"]: node for node in self.relation_children(flow_id, auth_if["_id"])}
        auth_then = auth_children["then"]
        auth_else = auth_children["else"]

        prepare_agent_input = self.create_node(
            flow_id,
            auth_then["_id"],
            "append",
            "code",
            "Prepare Agent Input",
            code_config(prepare_ai_input_code()),
        )
        ai_job = self.create_node(
            flow_id,
            prepare_agent_input["_id"],
            "append",
            "aiAgentJob",
            "Leumi Banking Intent Router",
            ai_agent_job_config(ai_agent["referenceId"]),
        )
        ai_job_children = {node["type"]: node for node in self.relation_children(flow_id, ai_job["_id"])}
        default_node = ai_job_children["aiAgentJobDefault"]
        first_tool_placeholder = ai_job_children["aiAgentJobTool"]

        self.update_node(flow_id, default_node["_id"], "Default", {})
        self.update_node(
            flow_id,
            first_tool_placeholder["_id"],
            "Tool",
            tool_config(PRODUCT_KEYS[0]),
        )

        tool_nodes = [first_tool_placeholder]
        for product_key in PRODUCT_KEYS[1:]:
            tool_node = self.create_node(
                flow_id,
                ai_job["_id"],
                "appendChild",
                "aiAgentJobTool",
                "Tool",
                tool_config(product_key),
            )
            tool_nodes.append(tool_node)

        identifier_question = self.create_node(
            flow_id,
            auth_else["_id"],
            "append",
            "question",
            "Ask Customer Identifier",
            question_config(I18N["en"]["identifier_prompt"], "customerLookupInput"),
        )
        identify_customer = self.create_node(
            flow_id,
            identifier_question["_id"],
            "append",
            "code",
            "Identify Customer And Products",
            code_config(identify_customer_code()),
        )
        customer_found_if = self.create_node(
            flow_id,
            identify_customer["_id"],
            "append",
            "if",
            "If Customer Found",
            if_config("{{ context.customerFound }}", "true"),
        )
        found_children = {node["type"]: node for node in self.relation_children(flow_id, customer_found_if["_id"])}
        found_then = found_children["then"]
        found_else = found_children["else"]

        passkey_question = self.create_node(
            flow_id,
            found_then["_id"],
            "append",
            "question",
            "Ask Personal Passkey",
            question_config("{{ context.passkeyPrompt }}", "enteredPasskey", regex="^[0-9]{4,8}$"),
        )
        verify_passkey = self.create_node(
            flow_id,
            passkey_question["_id"],
            "append",
            "code",
            "Verify Personal Passkey",
            code_config(verify_passkey_code()),
        )
        passkey_if = self.create_node(
            flow_id,
            verify_passkey["_id"],
            "append",
            "if",
            "If Passkey Verified",
            if_config("{{ context.verificationPassed }}", "true"),
        )
        passkey_children = {node["type"]: node for node in self.relation_children(flow_id, passkey_if["_id"])}
        passkey_then = passkey_children["then"]
        passkey_else = passkey_children["else"]

        self.create_node(
            flow_id,
            passkey_then["_id"],
            "append",
            "say",
            "Verification Complete Message",
            say_config("{{ context.postVerifyPrompt }}"),
        )
        self.create_node(
            flow_id,
            passkey_else["_id"],
            "append",
            "say",
            "Verification Failed Message",
            say_config("{{ context.verificationFailurePrompt }}"),
        )
        self.create_node(
            flow_id,
            found_else["_id"],
            "append",
            "say",
            "Customer Not Found Message",
            say_config("{{ context.customerNotFoundPrompt }}"),
        )

        for product_key, tool_node in zip(PRODUCT_KEYS, tool_nodes):
            prelude_code = self.create_node(
                flow_id,
                tool_node["_id"],
                "append",
                "code",
                f"Prepare {product_title(product_key)} Self Service Message",
                code_config(tool_prelude_code(product_key)),
            )
            self_service_say = self.create_node(
                flow_id,
                prelude_code["_id"],
                "append",
                "say",
                f"{product_title(product_key)} Self Service URL",
                say_config("{{ context.toolPreludeMessage }}"),
            )
            result_code = self.create_node(
                flow_id,
                self_service_say["_id"],
                "append",
                "code",
                f"Execute {product_title(product_key)} Mock Function",
                code_config(tool_result_code(product_key)),
            )
            result_say = self.create_node(
                flow_id,
                result_code["_id"],
                "append",
                "say",
                f"{product_title(product_key)} Result Message",
                say_config("{{ context.toolCustomerMessage }}"),
            )
            self.create_node(
                flow_id,
                result_say["_id"],
                "append",
                "aiAgentToolAnswer",
                f"{product_title(product_key)} Tool Follow Up",
                tool_answer_config(),
            )

        return {
            "ai_agent": ai_agent,
            "flow": flow,
            "flow_reference_id": flow_reference_id,
            "ai_job_node": ai_job,
        }


def main() -> None:
    config = Config.from_env()
    client = CognigyClient(config)
    builder = FlowBuilder(client, config)
    result = builder.build()

    print(f"AI Agent: {result['ai_agent']['name']} ({result['ai_agent']['_id']})")
    print(f"Flow: {result['flow']['name']} ({result['flow']['_id']})")
    print(f"Flow referenceId: {result['flow_reference_id']}")
    print(f"AI Agent job node: {result['ai_job_node']['referenceId']}")


if __name__ == "__main__":
    main()
