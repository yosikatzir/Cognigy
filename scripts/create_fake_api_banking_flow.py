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

FLOW_BASE_NAME = "Banking - Fake API Banking Service Flow"
FLOW_DESCRIPTION = (
    "Customer lookup from the fake banking API, deterministic passkey verification, "
    "account isolation, locale-aware servicing, and AI-driven banking actions with "
    "ownership-gated product access."
)
AI_AGENT_NAME = "Fake API Banking Service Bot"
BACKUP_LABEL = "before-fake-api-banking-flow-create"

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

PRODUCT_DEFINITIONS = {
    "checking": {
        "label": "checking account",
        "tool_title": "Checking",
        "operations": {
            "get_balance": "Check the current and available balance on the checking account.",
            "recent_transactions": "List up to the latest 20 checking transactions.",
            "transfer_funds": "Transfer funds from the checking account to another owned checking, savings, or foreign currency product using the provided amount, target account, product type, currency, and date if available.",
            "overdraft_status": "Check the overdraft limit and available balance on the checking account.",
            "account_details": "Read the IBAN, masked card details, and next statement timing for the checking account.",
        },
    },
    "savings": {
        "label": "savings account",
        "tool_title": "Savings",
        "operations": {
            "get_balance": "Check the savings balance and available balance.",
            "recent_transactions": "List up to the latest 20 savings transactions.",
            "interest_details": "Check the interest rate and accrued interest on the savings product.",
            "transfer_funds": "Transfer funds into or out of the savings account to another owned checking, savings, or foreign currency product using the provided amount, target account, product type, currency, and date if available.",
            "savings_plan": "Describe the savings goal, recurring contribution, maturity setting, and linked source account.",
        },
    },
    "mortgage": {
        "label": "mortgage",
        "tool_title": "Mortgage",
        "operations": {
            "outstanding_balance": "Check the outstanding mortgage principal and interest rate.",
            "next_payment": "Check the next mortgage payment date and monthly payment amount.",
            "recent_transactions": "List up to the latest 20 mortgage transactions.",
            "escrow_details": "Check the escrow balance and loan-to-value details.",
            "payment_breakdown": "Explain the principal, interest, and escrow split on the latest scheduled mortgage payment.",
            "advance_payment": "Record a deterministic demo advance mortgage payment funded from an owned checking or savings product.",
        },
    },
    "investments": {
        "label": "investment account",
        "tool_title": "Investments",
        "operations": {
            "portfolio_summary": "Check the total portfolio value, cash position, and risk level.",
            "top_holdings": "List the main holdings in the investment portfolio.",
            "recent_transactions": "List up to the latest 20 investment transactions.",
            "cash_position": "Check the cash position and realized or unrealized performance figures.",
            "performance_summary": "Summarize realized and unrealized performance and recent investment activity.",
        },
    },
    "credit_card": {
        "label": "credit card",
        "tool_title": "Credit Card",
        "operations": {
            "recent_transactions": "List up to the latest 20 credit card transactions.",
            "credit_limit": "Check the credit limit, current balance, and available credit.",
            "payment_due": "Check the next payment due date and minimum payment due.",
            "change_credit_limit": "Change the credit limit on the credit card using the new limit and optional reason.",
            "rewards_balance": "Read the rewards points balance and authorized-user details on the credit card.",
        },
    },
    "foreign_currency": {
        "label": "foreign currency account",
        "tool_title": "Foreign Currency",
        "operations": {
            "wallet_balances": "Check balances across the foreign currency wallets.",
            "recent_transactions": "List up to the latest 20 foreign currency transactions.",
            "recent_fx_trade": "Check the most recent foreign exchange trade.",
            "transfer_funds": "Transfer funds from the foreign currency account to another owned checking, savings, or foreign currency product using the provided amount, target account, product type, and matching currency.",
            "wire_capabilities": "Explain whether international wires are enabled and the FX spread settings on the account.",
        },
    },
}

PRODUCT_ORDER = list(PRODUCT_DEFINITIONS.keys())

PROFILE_TOOL_DEFINITION = {
    "tool_id": "customer_profile_service",
    "label": "customer profile",
    "tool_title": "Customer Profile",
    "operations": {
        "get_profile_summary": "Summarize the authenticated customer's profile and service context.",
        "get_contact_details": "Read the current phone number, email, preferred language, and preferred contact channel.",
        "change_phone_number": "Change the authenticated customer's mobile number to a flat Israeli cell phone number.",
        "repeat_original_request": "Repeat or restate the first line the customer wrote at the start of the conversation.",
    },
}

PRODUCT_LABELS = {
    "en": {
        "checking": "checking",
        "savings": "savings",
        "mortgage": "mortgage",
        "investments": "investments",
        "credit_card": "credit card",
        "foreign_currency": "foreign currency",
    },
    "he": {
        "checking": "חשבון עו״ש",
        "savings": "חיסכון",
        "mortgage": "משכנתא",
        "investments": "השקעות",
        "credit_card": "כרטיס אשראי",
        "foreign_currency": "מטבע חוץ",
    },
    "ar": {
        "checking": "الحساب الجاري",
        "savings": "حساب التوفير",
        "mortgage": "الرهن العقاري",
        "investments": "الاستثمارات",
        "credit_card": "بطاقة ائتمان",
        "foreign_currency": "العملات الأجنبية",
    },
    "ru": {
        "checking": "текущий счет",
        "savings": "сберегательный счет",
        "mortgage": "ипотека",
        "investments": "инвестиции",
        "credit_card": "кредитная карта",
        "foreign_currency": "иностранная валюта",
    },
}

CORE_I18N = {
    "en": {
        "ask_customer_id": "Please tell me your 9-digit customer ID so I can find your profile.",
        "customer_not_found": "I could not find a customer with that ID. Please try again with your 9-digit customer ID.",
        "multi_account_verify": "Hello {firstName}. I found {accountCount} accounts linked to your profile. Before I continue, please enter your personal passkey.",
        "single_account_intro": "Hello {firstName}. I found your account {accountLabel}. I can help you with {products}.",
        "account_selection_prompt": "You are verified. Please tell me which account you are calling about. You can answer with the 6-digit account ID or the product name. Available accounts: {accounts}.",
        "account_selection_retry": "I could not match that answer to one of your accounts. Please answer with the 6-digit account ID or product name. Available accounts: {accounts}.",
        "account_intro": "We are now working with account {accountLabel}. The available products on this account are {products}.",
        "verification_failed": "The personal passkey did not match our records. Please try again.",
        "product_verification_prompt": "Before I proceed with your {product} request, please enter your personal passkey.",
        "profile_verification_prompt": "Before I proceed with your customer profile request, please enter your personal passkey.",
        "product_not_owned": "I cannot help with {product} on this account. The products available on this account are {products}.",
        "post_result_follow_up": "What else can I help you with on this account?",
        "deferred_verification_success": "Thank you {firstName}. You are verified.",
        "invalid_phone_number": "That mobile number is not in the expected Israeli format. Please provide a number that starts with 05 and contains 10 digits.",
        "phone_number_changed": "Your phone number was updated from {oldPhone} to {newPhone}.",
        "phone_number_unchanged": "Your mobile number is already {phone}.",
        "credit_limit_changed": "Your credit limit was changed from {oldLimit} to {newLimit}.",
        "transfer_posted": "The transfer of {amount} from account {fromAccount} to account {toAccount} was posted successfully.",
        "invalid_amount": "Please provide a positive amount for that request.",
        "owned_accounts_only": "I can only complete that action with one of your owned accounts. Your available accounts are: {accounts}.",
        "transfer_target_required": "I need the destination account or destination product before I can move the money.",
        "transfer_supported_products": "I can only move money between checking, savings, or foreign currency products that you own.",
        "target_product_not_available": "The destination account does not have the requested {product} product.",
        "action_failed": "I could not complete that action. {reason}",
        "insufficient_funds": "The available balance on account {accountId} is not enough for {amount}.",
        "mortgage_advance_recorded": "I recorded a demo advance mortgage payment of {amount} from account {fromAccount} to mortgage account {toAccount}. The projected remaining principal is {remainingPrincipal}.",
    },
    "he": {
        "ask_customer_id": "נא למסור את מספר הלקוח בן 9 הספרות כדי שאוכל לאתר את הפרופיל שלך.",
        "customer_not_found": "לא מצאתי לקוח עם מספר הלקוח הזה. נסה שוב עם מספר לקוח בן 9 ספרות.",
        "multi_account_verify": "שלום {firstName}. מצאתי {accountCount} חשבונות שמקושרים לפרופיל שלך. לפני שאמשיך, נא להזין את קוד האימות האישי שלך.",
        "single_account_intro": "שלום {firstName}. מצאתי את החשבון שלך {accountLabel}. אני יכול לעזור לך עם {products}.",
        "account_selection_prompt": "האימות הושלם. נא לציין לגבי איזה חשבון אתה מתקשר. אפשר לענות עם מזהה חשבון בן 6 ספרות או שם המוצר. החשבונות הזמינים הם: {accounts}.",
        "account_selection_retry": "לא הצלחתי להתאים את התשובה לאחד החשבונות שלך. נא לענות עם מזהה חשבון בן 6 ספרות או שם המוצר. החשבונות הזמינים הם: {accounts}.",
        "account_intro": "כעת אנחנו עובדים עם החשבון {accountLabel}. המוצרים הזמינים בחשבון זה הם {products}.",
        "verification_failed": "קוד האימות האישי לא תאם לרישומים שלנו. נסה שוב.",
        "product_verification_prompt": "לפני שאמשיך עם הבקשה שלך עבור {product}, נא להזין את קוד האימות האישי שלך.",
        "profile_verification_prompt": "לפני שאמשיך עם בקשת פרטי הלקוח שלך, נא להזין את קוד האימות האישי שלך.",
        "product_not_owned": "אני לא יכול לעזור עם {product} בחשבון הזה. המוצרים הזמינים בחשבון הזה הם {products}.",
        "post_result_follow_up": "עם מה עוד אפשר לעזור לך בחשבון הזה?",
        "deferred_verification_success": "תודה {firstName}. האימות הושלם בהצלחה.",
        "invalid_phone_number": "מספר הנייד לא בפורמט הישראלי הצפוי. נא למסור מספר שמתחיל ב-05 ומכיל 10 ספרות.",
        "phone_number_changed": "מספר הטלפון שלך עודכן מ-{oldPhone} ל-{newPhone}.",
        "phone_number_unchanged": "מספר הנייד שלך כבר מעודכן ל-{phone}.",
        "credit_limit_changed": "מסגרת האשראי שלך עודכנה מ-{oldLimit} ל-{newLimit}.",
        "transfer_posted": "העברה של {amount} מחשבון {fromAccount} לחשבון {toAccount} בוצעה בהצלחה.",
        "invalid_amount": "נא למסור סכום חיובי עבור הבקשה הזאת.",
        "owned_accounts_only": "אני יכול לבצע את הפעולה הזאת רק עם אחד החשבונות שבבעלותך. החשבונות הזמינים הם: {accounts}.",
        "transfer_target_required": "אני צריך את חשבון היעד או את מוצר היעד לפני שאוכל להעביר את הכסף.",
        "transfer_supported_products": "אני יכול להעביר כסף רק בין מוצרי עו״ש, חיסכון או מטבע חוץ שבבעלותך.",
        "target_product_not_available": "בחשבון היעד אין את מוצר {product} שביקשת.",
        "action_failed": "לא הצלחתי להשלים את הפעולה הזאת. {reason}",
        "insufficient_funds": "היתרה הזמינה בחשבון {accountId} לא מספיקה עבור {amount}.",
        "mortgage_advance_recorded": "רשמתי תשלום מוקדם הדגמתי למשכנתא בסך {amount} מחשבון {fromAccount} אל חשבון המשכנתא {toAccount}. יתרת הקרן החזויה היא {remainingPrincipal}.",
    },
    "ar": {
        "ask_customer_id": "يرجى تزويدي برقم العميل المكون من 9 أرقام حتى أتمكن من العثور على ملفك.",
        "customer_not_found": "لم أتمكن من العثور على عميل بهذا الرقم. يرجى المحاولة مرة أخرى باستخدام رقم العميل المكون من 9 أرقام.",
        "multi_account_verify": "مرحباً {firstName}. لقد وجدت {accountCount} حسابات مرتبطة بملفك. قبل أن أتابع، يرجى إدخال رمز المرور الشخصي الخاص بك.",
        "single_account_intro": "مرحباً {firstName}. لقد وجدت حسابك {accountLabel}. يمكنني مساعدتك في {products}.",
        "account_selection_prompt": "تم التحقق منك. أخبرني الآن عن أي حساب تتصل. يمكنك الرد بمعرّف الحساب المكون من 6 أرقام أو اسم المنتج. الحسابات المتاحة هي: {accounts}.",
        "account_selection_retry": "لم أتمكن من مطابقة هذه الإجابة مع أحد حساباتك. يرجى الرد بمعرّف الحساب المكون من 6 أرقام أو اسم المنتج. الحسابات المتاحة هي: {accounts}.",
        "account_intro": "نحن الآن نعمل على الحساب {accountLabel}. المنتجات المتاحة في هذا الحساب هي {products}.",
        "verification_failed": "رمز المرور الشخصي لا يطابق سجلاتنا. يرجى المحاولة مرة أخرى.",
        "product_verification_prompt": "قبل أن أتابع طلبك المتعلق بـ {product}، يرجى إدخال رمز المرور الشخصي الخاص بك.",
        "profile_verification_prompt": "قبل أن أتابع طلب بيانات العميل، يرجى إدخال رمز المرور الشخصي الخاص بك.",
        "product_not_owned": "لا يمكنني مساعدتك في {product} على هذا الحساب. المنتجات المتاحة على هذا الحساب هي {products}.",
        "post_result_follow_up": "ما الذي يمكنني مساعدتك فيه أيضاً على هذا الحساب؟",
        "deferred_verification_success": "شكراً {firstName}. تم التحقق منك بنجاح.",
        "invalid_phone_number": "رقم الجوال ليس بالتنسيق الإسرائيلي المتوقع. يرجى تقديم رقم يبدأ بـ 05 ويتكون من 10 أرقام.",
        "phone_number_changed": "تم تحديث رقم هاتفك من {oldPhone} إلى {newPhone}.",
        "phone_number_unchanged": "رقم الجوال الحالي لديك هو بالفعل {phone}.",
        "credit_limit_changed": "تم تحديث حد الائتمان من {oldLimit} إلى {newLimit}.",
        "transfer_posted": "تم تنفيذ تحويل بقيمة {amount} من الحساب {fromAccount} إلى الحساب {toAccount} بنجاح.",
        "invalid_amount": "يرجى تقديم مبلغ موجب لهذا الطلب.",
        "owned_accounts_only": "لا يمكنني تنفيذ هذا الإجراء إلا باستخدام أحد الحسابات التي تملكها. الحسابات المتاحة لديك هي: {accounts}.",
        "transfer_target_required": "أحتاج إلى حساب الوجهة أو نوع المنتج المقصود قبل أن أتمكن من تحويل الأموال.",
        "transfer_supported_products": "يمكنني نقل الأموال فقط بين منتجات الحساب الجاري أو التوفير أو العملات الأجنبية التي تملكها.",
        "target_product_not_available": "حساب الوجهة لا يحتوي على منتج {product} المطلوب.",
        "action_failed": "لم أتمكن من إكمال هذا الإجراء. {reason}",
        "insufficient_funds": "الرصيد المتاح في الحساب {accountId} غير كافٍ للمبلغ {amount}.",
        "mortgage_advance_recorded": "قمت بتسجيل دفعة رهن عقاري مبكرة تجريبية بقيمة {amount} من الحساب {fromAccount} إلى حساب الرهن {toAccount}. الرصيد المتوقع المتبقي من أصل القرض هو {remainingPrincipal}.",
    },
    "ru": {
        "ask_customer_id": "Пожалуйста, сообщите ваш 9-значный номер клиента, чтобы я мог найти ваш профиль.",
        "customer_not_found": "Я не смог найти клиента с таким номером. Пожалуйста, попробуйте еще раз, указав 9-значный номер клиента.",
        "multi_account_verify": "Здравствуйте, {firstName}. Я нашел {accountCount} счетов, связанных с вашим профилем. Прежде чем продолжить, введите ваш персональный пароль.",
        "single_account_intro": "Здравствуйте, {firstName}. Я нашел ваш счет {accountLabel}. Я могу помочь вам с продуктами: {products}.",
        "account_selection_prompt": "Проверка завершена. Сообщите, по какому счету вы звоните. Можно ответить 6-значным номером счета или названием продукта. Доступные счета: {accounts}.",
        "account_selection_retry": "Я не смог сопоставить ответ с одним из ваших счетов. Пожалуйста, ответьте 6-значным номером счета или названием продукта. Доступные счета: {accounts}.",
        "account_intro": "Сейчас мы работаем со счетом {accountLabel}. Доступные продукты по этому счету: {products}.",
        "verification_failed": "Персональный пароль не совпал с нашими данными. Пожалуйста, попробуйте еще раз.",
        "product_verification_prompt": "Перед тем как обработать ваш запрос по продукту {product}, введите ваш персональный пароль.",
        "profile_verification_prompt": "Перед тем как обработать ваш запрос по данным клиента, введите ваш персональный пароль.",
        "product_not_owned": "Я не могу помочь с продуктом {product} по этому счету. Доступные продукты по счету: {products}.",
        "post_result_follow_up": "Чем еще я могу помочь вам по этому счету?",
        "deferred_verification_success": "Спасибо, {firstName}. Проверка успешно пройдена.",
        "invalid_phone_number": "Номер мобильного телефона не соответствует ожидаемому израильскому формату. Укажите номер, который начинается с 05 и содержит 10 цифр.",
        "phone_number_changed": "Ваш номер телефона был обновлен с {oldPhone} на {newPhone}.",
        "phone_number_unchanged": "Ваш текущий номер мобильного телефона уже {phone}.",
        "credit_limit_changed": "Ваш кредитный лимит был изменен с {oldLimit} на {newLimit}.",
        "transfer_posted": "Перевод на сумму {amount} со счета {fromAccount} на счет {toAccount} успешно выполнен.",
        "invalid_amount": "Пожалуйста, укажите положительную сумму для этого запроса.",
        "owned_accounts_only": "Я могу выполнить это действие только с одним из ваших собственных счетов. Доступные счета: {accounts}.",
        "transfer_target_required": "Мне нужен счет назначения или нужный продукт, прежде чем я смогу перевести деньги.",
        "transfer_supported_products": "Я могу переводить деньги только между вашими продуктами checking, savings или foreign currency.",
        "target_product_not_available": "На счете назначения нет запрошенного продукта {product}.",
        "action_failed": "Я не смог выполнить это действие. {reason}",
        "insufficient_funds": "Доступного остатка на счете {accountId} недостаточно для суммы {amount}.",
        "mortgage_advance_recorded": "Я зарегистрировал демонстрационный досрочный платеж по ипотеке на сумму {amount} со счета {fromAccount} на ипотечный счет {toAccount}. Прогнозируемый остаток основного долга составляет {remainingPrincipal}.",
    },
}

AI_AGENT_RESOURCE_PAYLOAD = {
    "name": AI_AGENT_NAME,
    "image": "default-avatar:6",
    "imageOptimizedFormat": True,
    "knowledgeReferenceId": None,
    "description": (
        "A fake banking API service bot that uses deterministic customer lookup, "
        "verification, and product gating in the Flow."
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
        "You are a banking call-center assistant.\n"
        "Use the customer's preferred language and first name when available.\n"
        "The Flow handles identification, verification, account isolation, and product gating deterministically.\n"
        "Use only tools for products on the active account.\n"
        "For checking, savings, and foreign currency transfer_funds requests, you may move money only between accounts and products the customer owns.\n"
        "For mortgage advance_payment requests, use the mortgage tool and include the amount plus a funding account and product when the customer provided them.\n"
        "Use the customer profile tool only after verification.\n"
        "Reuse details from the first customer message so they do not have to repeat themselves.\n"
        "Keep responses concise and service-oriented."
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
        "generativeAI_temperature": 0.7,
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


def ai_agent_job_config(ai_agent_reference_id: str) -> dict[str, Any]:
    return {
        "aiAgent": ai_agent_reference_id,
        "llmProviderReferenceId": "default",
        "name": "Fake API Banking Intent Router",
        "description": (
            "Understand the customer intent for the selected account and route to the correct product tool."
        ),
        "instructions": (
            "You are the fake banking call-center assistant.\n"
            "- The customer has already been identified and an account has already been isolated.\n"
            "- Speak only in the customer's preferred language from {{ context.customerProfile.preferred_language }}, which is a locale code such as he-IL, en-US, ar-IL, or ru-RU.\n"
            "- Use the customer's first name from {{ context.customerProfile.first_name }}.\n"
            "- The customer's first message was: {{ context.firstCustomerUtterance }}.\n"
            "- If the first message contains an unresolved request, continue from it instead of asking the customer to repeat themselves.\n"
            "- The active account is {{ context.selectedAccountDetails.account.account_label }} and the supported products on this account are {{ context.selectedAccountProductKeys }}.\n"
            "- Use the matching product tool whenever the customer wants information or an action on one of those products.\n"
            "- Use transfer_funds on checking, savings, and foreign currency for owned-account money movement, including savings-to-checking and one owned account to another.\n"
            "- Use advance_payment on the mortgage tool for demo mortgage prepayments. Include amount and, when known, fundingAccountId and fundingProductType.\n"
            "- Use the customer profile tool for profile and phone-number requests once the customer is verified.\n"
            "- Product transactions may have up to 20 rows. Use the recent_transactions operation when the customer asks for transaction history.\n"
            "- When you call a tool, pass the operation and reuse details the customer already gave earlier in the conversation, including amounts, 6-digit account IDs, targetProductType, fundingAccountId, fundingProductType, new phone numbers, requested dates, and new credit limits.\n"
            "- If the customer changes topic between supported products, handle that naturally."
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
    definition = PRODUCT_DEFINITIONS[product_key]
    operation_enum = list(definition["operations"].keys())
    properties = {
        "operation": {
            "type": "string",
            "enum": operation_enum,
            "description": "The exact banking operation the customer wants for this product.",
        },
        "requestSummary": {
            "type": "string",
            "description": "A short plain-language summary of the customer's request.",
        },
        "amount": {
            "type": "number",
            "description": "Amount relevant to the request when the customer gave one.",
        },
        "currency": {
            "type": "string",
            "description": "Currency for the request when relevant, such as USD, EUR, or NIS.",
        },
        "targetAccountId": {
            "type": "string",
            "description": "Destination account identifier for transfers when the customer provided one.",
        },
        "targetProductType": {
            "type": "string",
            "description": "Destination product type for transfers when the customer provided one.",
        },
        "fundingAccountId": {
            "type": "string",
            "description": "Owned funding account identifier for requests such as advance mortgage payments.",
        },
        "fundingProductType": {
            "type": "string",
            "description": "Owned funding product type such as checking or savings for requests such as advance mortgage payments.",
        },
        "executionDate": {
            "type": "string",
            "description": "Requested execution date in the customer's own words or an ISO date.",
        },
        "symbol": {
            "type": "string",
            "description": "Investment symbol when relevant.",
        },
        "units": {
            "type": "number",
            "description": "Number of units or shares when relevant.",
        },
        "sourceCurrency": {
            "type": "string",
            "description": "Source currency for foreign exchange requests.",
        },
        "destinationCurrency": {
            "type": "string",
            "description": "Destination currency for foreign exchange requests.",
        },
        "newCreditLimit": {
            "type": "number",
            "description": "Requested new credit limit when relevant.",
        },
        "reason": {
            "type": "string",
            "description": "Optional reason for the request.",
        },
        "reference": {
            "type": "string",
            "description": "Optional transfer or change reference.",
        },
        "description": {
            "type": "string",
            "description": "Optional free-text description to attach to the request.",
        },
    }
    required = ["operation", "requestSummary"]
    return {
        "toolId": f"{product_key}_service",
        "description": (
            f"Use this tool for {definition['label']} requests. "
            "Only use it if the customer wants one of the supported operations for this product."
        ),
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": properties,
                "required": required,
                "additionalProperties": False,
            },
            ensure_ascii=False,
            indent=2,
        ),
        "debugMessage": True,
        "condition": "",
    }


def profile_tool_config() -> dict[str, Any]:
    operation_enum = list(PROFILE_TOOL_DEFINITION["operations"].keys())
    properties = {
        "operation": {
            "type": "string",
            "enum": operation_enum,
            "description": "The exact customer profile operation the customer wants.",
        },
        "requestSummary": {
            "type": "string",
            "description": "A short plain-language summary of the customer's request.",
        },
        "newPhoneNumber": {
            "type": "string",
            "description": "New Israeli mobile number in flat format when the customer wants to update the phone number.",
        },
    }
    return {
        "toolId": PROFILE_TOOL_DEFINITION["tool_id"],
        "description": (
            "Use this tool for authenticated customer-profile requests such as phone number changes "
            "or profile and contact detail lookups."
        ),
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": properties,
                "required": ["operation", "requestSummary"],
                "additionalProperties": False,
            },
            ensure_ascii=False,
            indent=2,
        ),
        "debugMessage": True,
        "condition": "",
    }


def tool_answer_config() -> dict[str, Any]:
    return {
        "answer": "{{ context.toolFollowUpInstruction }}",
        "debugToolAnswer": False,
    }


def exact_match(items: list[dict[str, Any]], name: str) -> dict[str, Any] | None:
    matches = [item for item in items if item.get("name") == name]
    return matches[0] if matches else None


def js_runtime_helpers() -> str:
    return """
const i18nCatalog = context.i18nCatalog || {};
const productCatalog = context.productCatalog || {};
const supportedProducts = context.supportedProducts || [];

function activeLanguage(rawLanguage) {
  const normalized = String(rawLanguage || "").trim().toLowerCase();
  const prefix = normalized.split("-")[0];
  if (["he", "hebrew", "עברית"].includes(normalized) || prefix === "he") {
    return "he";
  }
  if (["ar", "arabic", "العربية"].includes(normalized) || prefix === "ar") {
    return "ar";
  }
  if (["ru", "russian", "русский"].includes(normalized) || prefix === "ru") {
    return "ru";
  }
  return "en";
}

function t(language, key, variables) {
  const lang = activeLanguage(language);
  const allVariables = variables || {};
  let template = ((i18nCatalog[lang] || {})[key]) || ((i18nCatalog.en || {})[key]) || "";
  Object.keys(allVariables).forEach((name) => {
    template = template.replaceAll(`{${name}}`, String(allVariables[name]));
  });
  return template;
}

function normalizeText(value) {
  return String(value || "")
    .toLowerCase()
    .replace(/[_-]+/g, " ")
    .replace(/[^a-z0-9\\s]/g, " ")
    .replace(/\\s+/g, " ")
    .trim();
}

function localizeProduct(language, productKey) {
  return ((productCatalog[activeLanguage(language)] || {})[productKey]) || ((productCatalog.en || {})[productKey]) || productKey;
}

function joinProducts(language, productKeys) {
  return (productKeys || []).map((item) => localizeProduct(language, item)).join(", ");
}

function formatMoney(value, currency) {
  const numeric = Number(value || 0);
  const rounded = Math.round(numeric * 100) / 100;
  return `${rounded.toFixed(2)} ${currency || "ILS"}`;
}

function formatDate(value) {
  return String(value || "").trim() || "the requested date";
}

function roundMoney(value) {
  return Math.round(Number(value || 0) * 100) / 100;
}

function sanitizeDigits(value) {
  return String(value || "").replace(/\\D+/g, "");
}

function cloneData(value) {
  return JSON.parse(JSON.stringify(value || null));
}

function isValidIsraeliId(rawValue) {
  const digits = sanitizeDigits(rawValue);
  if (!/^\\d{9}$/.test(digits)) {
    return false;
  }

  let sum = 0;
  for (let index = 0; index < digits.length; index += 1) {
    let num = Number(digits[index]) * ((index % 2) + 1);
    if (num > 9) {
      num -= 9;
    }
    sum += num;
  }

  return sum % 10 === 0;
}

function extractCustomerId(text) {
  const raw = String(text || "").trim();
  const israeliIdMatch = raw.match(/\\b\\d{9}\\b/);
  if (israeliIdMatch && isValidIsraeliId(israeliIdMatch[0])) {
    return israeliIdMatch[0];
  }

  const legacyMatch = raw.match(/CUST\\d{4}/i);
  if (legacyMatch) {
    return legacyMatch[0].toUpperCase();
  }
  return "";
}

function extractAccountId(text) {
  const raw = String(text || "").trim();
  const numericMatch = raw.match(/\\b\\d{6}\\b/);
  if (numericMatch) {
    return numericMatch[0];
  }

  const legacyMatch = raw.match(/ACC\\d{4}/i);
  if (legacyMatch) {
    return legacyMatch[0].toUpperCase();
  }

  return "";
}

function shouldResumeFirstRequest(currentInput) {
  const raw = String(currentInput || "").trim();
  if (!raw) {
    return false;
  }
  if (/^\\d{9}$/.test(sanitizeDigits(raw)) || /^CUST\\d{4}$/i.test(raw)) {
    return true;
  }
  if (/^\\d{6}$/.test(sanitizeDigits(raw)) || /^ACC\\d{4}$/i.test(raw)) {
    return true;
  }
  if (/^[A-Z]+-\\d{4}$/i.test(raw)) {
    return true;
  }
  return raw.split(/\\s+/).length <= 4;
}

function buildAccountChoiceLine(language, accountEntry) {
  const account = (accountEntry || {}).account || {};
  const productTypes = account.product_types || [];
  const productList = joinProducts(language, productTypes);
  return `${account.account_id}: ${account.account_label} (${productList})`;
}

function buildAccountOptions(language, accounts) {
  return (accounts || []).map((entry) => buildAccountChoiceLine(language, entry)).join("; ");
}

function extractAccountSelection(text, accounts) {
  const raw = String(text || "").trim();
  const accountId = extractAccountId(raw);
  if (accountId) {
    const byId = (accounts || []).find((entry) => String((((entry || {}).account || {}).account_id) || "").toUpperCase() === String(accountId).toUpperCase());
    if (byId) {
      return byId;
    }
  }

  const normalized = normalizeText(raw);
  if (!normalized) {
    return null;
  }

  const productMatches = (accounts || []).filter((entry) => {
    const productTypes = (((entry || {}).account || {}).product_types) || [];
    return productTypes.some((productKey) => {
      const option = normalizeText(String(productKey).replaceAll("_", " "));
      return normalized.includes(option);
    });
  });
  if (productMatches.length === 1) {
    return productMatches[0];
  }

  const labelMatches = (accounts || []).filter((entry) => {
    const label = normalizeText((((entry || {}).account || {}).account_label) || "");
    return label && normalized.includes(label);
  });
  if (labelMatches.length === 1) {
    return labelMatches[0];
  }

  const last4Match = raw.match(/\\b(\\d{4})\\b/);
  if (last4Match) {
    const digits = last4Match[1];
    const byLast4 = (accounts || []).find((entry) => {
      const masked = String((((entry || {}).account || {}).account_number_masked) || "");
      return masked.endsWith(digits);
    });
    if (byLast4) {
      return byLast4;
    }
  }

  return null;
}

function getSelectedAccountProducts() {
  const selected = context.selectedAccountDetails || {};
  const products = selected.products || {};
  return Object.keys(products);
}

function getProductTransactions(product, productKey) {
  if (!product || typeof product !== "object") {
    return [];
  }
  if (Array.isArray(product.transactions)) {
    return product.transactions;
  }
  if (Array.isArray(product.recent_transactions)) {
    return product.recent_transactions;
  }
  if (productKey === "foreign_currency" && Array.isArray(product.fx_transactions)) {
    return product.fx_transactions;
  }
  return [];
}

function transactionLines(items, currency, limit) {
  return (items || []).slice(0, limit || 20).map((item) => {
    const amount = formatMoney(item.amount || item.net_amount || item.gross_amount || 0, item.currency || currency);
    const parts = [item.value_date || item.trade_date || item.date || item.booked_at, item.description, amount];
    if (item.direction) {
      parts.push(item.direction);
    }
    return parts.join(" | ");
  }).join("; ");
}

function holdingsLines(items, limit) {
  return (items || []).slice(0, limit || 3).map((item) => {
    return `${item.symbol}: ${item.units} units, ${formatMoney(item.market_value, "USD")}`;
  }).join("; ");
}

function walletLines(items) {
  return (items || []).map((item) => `${item.currency} ${Number(item.available_balance || item.balance || 0).toFixed(2)}`).join("; ");
}

function isValidIsraeliMobile(value) {
  return /^05\\d{8}$/.test(sanitizeDigits(value));
}

function normalizeCurrency(value) {
  const normalized = String(value || "").trim().toUpperCase();
  if (!normalized) {
    return "";
  }
  if (["NIS", "ILS", "SHEKEL", "SHEKELS", "SHEQEL", "SHEQELS"].includes(normalized)) {
    return "ILS";
  }
  if (normalized === "USD" || normalized === "EUR" || normalized === "GBP") {
    return normalized;
  }
  return normalized.replace(/[^A-Z]/g, "") || normalized;
}

function normalizeProductType(value) {
  const normalized = normalizeText(value);
  const aliases = {
    checking: "checking",
    "checking account": "checking",
    current: "checking",
    "current account": "checking",
    savings: "savings",
    "savings account": "savings",
    mortgage: "mortgage",
    "home loan": "mortgage",
    investments: "investments",
    investment: "investments",
    "investment account": "investments",
    "credit card": "credit_card",
    creditcard: "credit_card",
    card: "credit_card",
    "foreign currency": "foreign_currency",
    fx: "foreign_currency",
    "fx wallet": "foreign_currency",
    "foreign exchange": "foreign_currency",
  };
  return aliases[normalized] || "";
}

function readHttpPayload(source) {
  if (!source) {
    return {};
  }

  const candidates = [
    source,
    source.response,
    source.result,
    source.result && source.result.response,
    source.body,
    source.data,
  ].filter(Boolean);

  for (const candidate of candidates) {
    if (candidate && typeof candidate === "object" && !Array.isArray(candidate)) {
      return candidate;
    }
    if (typeof candidate === "string") {
      try {
        const parsed = JSON.parse(candidate);
        if (parsed && typeof parsed === "object") {
          return parsed;
        }
      } catch (error) {
      }
    }
  }

  return {};
}

function extractApiErrorMessage(source) {
  const payload = readHttpPayload(source);
  const candidates = [
    payload.message,
    payload.error,
    payload.details,
    payload.detail,
    payload.reason,
    payload.errors && payload.errors[0] && payload.errors[0].message,
    payload.response && payload.response.message,
    payload.body && payload.body.message,
  ].filter(Boolean);
  return candidates.length ? String(candidates[0]) : "No additional error detail was returned.";
}

function findOwnedAccount(accountId) {
  const desiredId = extractAccountId(accountId);
  return (context.customerAccounts || []).find((entry) => {
    const currentId = String((((entry || {}).account || {}).account_id) || "");
    return currentId === desiredId;
  }) || null;
}

function accountEntryHasProduct(accountEntry, productKey) {
  return Object.prototype.hasOwnProperty.call((accountEntry || {}).products || {}, productKey);
}

function getAccountProduct(accountEntry, productKey) {
  return (((accountEntry || {}).products || {})[productKey]) || null;
}

function pickOwnedFundingSource() {
  const candidates = [];
  (context.customerAccounts || []).forEach((entry) => {
    const productTypes = (((entry || {}).account || {}).product_types) || [];
    if (productTypes.includes("checking")) {
      candidates.push({
        accountId: String((((entry || {}).account || {}).account_id) || ""),
        productKey: "checking",
      });
    }
    if (productTypes.includes("savings")) {
      candidates.push({
        accountId: String((((entry || {}).account || {}).account_id) || ""),
        productKey: "savings",
      });
    }
  });
  return candidates[0] || null;
}

function finalToolMessage(message) {
  const prefix = String(context.toolMessagePrefix || "").trim();
  const body = String(message || "").trim();
  if (!prefix) {
    return body;
  }
  return `${prefix} ${body}`.trim();
}

function clearToolExecutionState() {
  api.addToContext("currentToolInvocation", null, "simple");
  api.addToContext("pendingToolInvocation", null, "simple");
  api.addToContext("resolvedToolInvocation", null, "simple");
  api.addToContext("toolExecutionMode", "", "simple");
  api.addToContext("toolMessagePrefix", "", "simple");
  api.addToContext("liveActionPayloadJson", "", "simple");
  api.addToContext("shouldRefreshCustomerContext", false, "simple");
}
""".strip()


def bootstrap_code() -> str:
    return f"""
const fakeBankingApi = {{
  baseUrl: {json.dumps(FAKE_BANKING_API_BASE_URL)},
  apiKey: {json.dumps(FAKE_BANKING_API_KEY)},
}};
const i18nCatalog = {json.dumps(CORE_I18N, ensure_ascii=False, indent=2)};
const productCatalog = {json.dumps(PRODUCT_LABELS, ensure_ascii=False, indent=2)};
const supportedProducts = {json.dumps(PRODUCT_ORDER, ensure_ascii=False, indent=2)};

api.addToContext("fakeBankingApi", fakeBankingApi, "simple");
api.addToContext("i18nCatalog", i18nCatalog, "simple");
api.addToContext("productCatalog", productCatalog, "simple");
api.addToContext("supportedProducts", supportedProducts, "simple");
api.addToContext("lastCustomerUtterance", input.text || "", "simple");

if (typeof context.customerResolved === "undefined") {{
  api.addToContext("customerResolved", false, "simple");
}}
if (typeof context.awaitingVerification === "undefined") {{
  api.addToContext("awaitingVerification", false, "simple");
}}
if (typeof context.awaitingCustomerId === "undefined") {{
  api.addToContext("awaitingCustomerId", false, "simple");
}}
if (typeof context.authenticated === "undefined") {{
  api.addToContext("authenticated", false, "simple");
}}
if (typeof context.firstCustomerUtterance === "undefined" && String(input.text || "").trim()) {{
  api.addToContext("firstCustomerUtterance", input.text, "simple");
}}
""".strip()


def route_code() -> str:
    return f"""
{js_runtime_helpers()}

const currentInput = String(input.text || "").trim();
const candidateCustomerId = extractCustomerId(currentInput);
let nextStep = "ask_customer_id";

if (context.awaitingVerification) {{
  nextStep = "verify_input";
}} else if (context.customerResolved && !context.selectedAccountId && Number(context.accountCount || 0) > 1) {{
  nextStep = "process_account_selection";
}} else if (context.customerResolved && context.selectedAccountId) {{
  nextStep = "agent_ready";
}} else if (candidateCustomerId) {{
  nextStep = "lookup_customer";
}}

api.addToContext("routingStep", nextStep, "simple");
api.addToContext("lookupCustomerId", candidateCustomerId || "", "simple");
""".strip()


def lookup_customer_result_code() -> str:
    return f"""
{js_runtime_helpers()}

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
    if (candidate && typeof candidate === "object") {{
      if (candidate.customer || candidate.accounts || candidate.account_count) {{
        return candidate;
      }}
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

const response = readHttpPayload(context.fakeBankingDirectory);
const customer = response.customer || null;
const accounts = response.accounts || [];
const currentInput = String(input.text || "").trim();

if (!customer) {{
  api.addToContext("lookupOutcome", "not_found", "simple");
  api.addToContext("awaitingCustomerId", true, "simple");
  api.addToContext("customerResolved", false, "simple");
  api.addToContext("customerProfile", null, "simple");
  api.addToContext("customerAccounts", [], "simple");
  api.addToContext("selectedAccountId", "", "simple");
  api.addToContext("selectedAccountDetails", null, "simple");
  api.addToContext("selectedAccountProductKeys", [], "simple");
  api.addToContext("lookupMessage", t("en", "customer_not_found"), "simple");
}} else {{
  const language = activeLanguage(customer.preferred_language);
  api.addToContext("customerResolved", true, "simple");
  api.addToContext("awaitingCustomerId", false, "simple");
  api.addToContext("customerProfile", customer, "simple");
  api.addToContext("customerAccounts", accounts, "simple");
  api.addToContext("accountCount", response.account_count || accounts.length, "simple");
  api.addToContext("authenticated", false, "simple");

  if ((response.account_count || accounts.length) > 1) {{
    api.addToContext("lookupOutcome", "awaiting_verification", "simple");
    api.addToContext("awaitingVerification", true, "simple");
    api.addToContext("verificationReason", "account_selection", "simple");
    api.addToContext("lookupMessage", t(language, "multi_account_verify", {{
      firstName: customer.first_name || "Customer",
      accountCount: response.account_count || accounts.length,
    }}), "simple");
  }} else {{
    const selectedAccount = accounts[0] || null;
    const productKeys = selectedAccount ? Object.keys(selectedAccount.products || {{}}) : [];
    api.addToContext("lookupOutcome", "agent_ready", "simple");
    api.addToContext("selectedAccountId", selectedAccount ? selectedAccount.account.account_id : "", "simple");
    api.addToContext("selectedAccountDetails", selectedAccount, "simple");
    api.addToContext("selectedAccountProductKeys", productKeys, "simple");
    api.addToContext("lookupMessage", t(language, "single_account_intro", {{
      firstName: customer.first_name || "Customer",
      accountLabel: selectedAccount ? selectedAccount.account.account_label : "account",
      products: joinProducts(language, productKeys),
    }}), "simple");

    if (shouldResumeFirstRequest(currentInput) && String(context.firstCustomerUtterance || "").trim()) {{
      api.addToContext("resumeRequestText", context.firstCustomerUtterance, "simple");
    }} else {{
      api.addToContext("resumeRequestText", "", "simple");
    }}
  }}
}}
""".strip()


def account_selection_code() -> str:
    return f"""
{js_runtime_helpers()}

const customer = context.customerProfile || {{}};
const accounts = context.customerAccounts || [];
const language = activeLanguage(customer.preferred_language);
const currentInput = String(input.text || "").trim();
const selectedAccount = extractAccountSelection(currentInput, accounts);

if (!selectedAccount) {{
  api.addToContext("accountSelectionResolved", false, "simple");
  api.addToContext("accountSelectionMessage", t(language, "account_selection_retry", {{
    accounts: buildAccountOptions(language, accounts),
  }}), "simple");
}} else {{
  const productKeys = Object.keys(selectedAccount.products || {{}});
  api.addToContext("accountSelectionResolved", true, "simple");
  api.addToContext("selectedAccountId", selectedAccount.account.account_id, "simple");
  api.addToContext("selectedAccountDetails", selectedAccount, "simple");
  api.addToContext("selectedAccountProductKeys", productKeys, "simple");
  api.addToContext("accountSelectionMessage", t(language, "account_intro", {{
    accountLabel: selectedAccount.account.account_label,
    products: joinProducts(language, productKeys),
  }}), "simple");

  if (shouldResumeFirstRequest(currentInput) && String(context.firstCustomerUtterance || "").trim()) {{
    api.addToContext("resumeRequestText", context.firstCustomerUtterance, "simple");
  }} else {{
    api.addToContext("resumeRequestText", "", "simple");
  }}
}}
""".strip()


def verification_code() -> str:
    return f"""
{js_runtime_helpers()}

const customer = context.customerProfile || {{}};
const language = activeLanguage(customer.preferred_language);
const enteredPasskey = String(input.text || "").trim();
const expectedPasskey = String(customer.personal_passkey || "").trim();
const verified = Boolean(expectedPasskey) && enteredPasskey === expectedPasskey;
const reason = String(context.verificationReason || "").trim();

if (!verified) {{
  api.addToContext("verificationOutcome", "failed", "simple");
  api.addToContext("verificationMessage", t(language, "verification_failed"), "simple");
}} else if (reason === "account_selection") {{
  api.addToContext("authenticated", true, "simple");
  api.addToContext("awaitingVerification", false, "simple");
  api.addToContext("verificationReason", "", "simple");
  api.addToContext("verificationOutcome", "awaiting_account_selection", "simple");
  api.addToContext("verificationMessage", t(language, "account_selection_prompt", {{
    accounts: buildAccountOptions(language, context.customerAccounts || []),
  }}), "simple");
}} else if (reason === "service_access" && context.pendingToolInvocation) {{
  api.addToContext("authenticated", true, "simple");
  api.addToContext("awaitingVerification", false, "simple");
  api.addToContext("verificationReason", "", "simple");
  api.addToContext("verificationOutcome", "execute_pending", "simple");
  api.addToContext("verificationMessage", t(language, "deferred_verification_success", {{
    firstName: customer.first_name || "Customer",
  }}), "simple");
}} else {{
  api.addToContext("authenticated", true, "simple");
  api.addToContext("awaitingVerification", false, "simple");
  api.addToContext("verificationReason", "", "simple");
  api.addToContext("verificationOutcome", "verified", "simple");
  api.addToContext("verificationMessage", t(language, "deferred_verification_success", {{
    firstName: customer.first_name || "Customer",
  }}), "simple");
}}
""".strip()


def prepare_ai_input_code() -> str:
    return """
const resumeRequest = String(context.resumeRequestText || "").trim();
input.customerInput = resumeRequest || input.text || "";
api.addToContext("resumeRequestText", "", "simple");
""".strip()


def product_preflight_code(product_key: str) -> str:
    return f"""
{js_runtime_helpers()}

const productKey = {json.dumps(product_key)};
const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
const customer = context.customerProfile || {{}};
const language = activeLanguage(customer.preferred_language);
const selectedAccount = context.selectedAccountDetails || {{}};
const availableProducts = Object.keys(selectedAccount.products || {{}});
const localizedProduct = localizeProduct(language, productKey);

if (!availableProducts.includes(productKey)) {{
  api.addToContext("toolDecision", "not_owned", "simple");
  api.addToContext("toolResponseMessage", t(language, "product_not_owned", {{
    product: localizedProduct,
    products: joinProducts(language, availableProducts),
  }}), "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    "A deterministic refusal was already sent. In the customer's preferred language, invite the customer to choose one of the available products on the active account.",
    "simple"
  );
}} else if (!context.authenticated) {{
  api.addToContext("toolDecision", "require_verification", "simple");
  api.addToContext("awaitingVerification", true, "simple");
  api.addToContext("verificationReason", "service_access", "simple");
  api.addToContext("pendingToolInvocation", {{
    serviceKey: productKey,
    toolArgs,
  }}, "simple");
  api.addToContext("toolResponseMessage", t(language, "product_verification_prompt", {{
    product: localizedProduct,
  }}), "simple");
}} else {{
  api.addToContext("toolDecision", "execute", "simple");
  api.addToContext("currentToolInvocation", {{
    serviceKey: productKey,
    toolArgs,
  }}, "simple");
}}
""".strip()


def profile_preflight_code() -> str:
    return f"""
{js_runtime_helpers()}

const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
const customer = context.customerProfile || {{}};
const language = activeLanguage(customer.preferred_language);

if (!context.authenticated) {{
  api.addToContext("toolDecision", "require_verification", "simple");
  api.addToContext("awaitingVerification", true, "simple");
  api.addToContext("verificationReason", "service_access", "simple");
  api.addToContext("pendingToolInvocation", {{
    serviceKey: "customer_profile",
    toolArgs,
  }}, "simple");
  api.addToContext("toolResponseMessage", t(language, "profile_verification_prompt"), "simple");
}} else {{
  api.addToContext("toolDecision", "execute", "simple");
  api.addToContext("currentToolInvocation", {{
    serviceKey: "customer_profile",
    toolArgs,
  }}, "simple");
}}
""".strip()


def prepare_tool_execution_code() -> str:
    return f"""
{js_runtime_helpers()}

const pendingEnvelope = context.pendingToolInvocation || {{}};
const currentEnvelope = context.currentToolInvocation || {{}};
const envelope = pendingEnvelope && pendingEnvelope.serviceKey ? pendingEnvelope : currentEnvelope;
const invocation = envelope.toolArgs || {{}};
const serviceKey = String(envelope.serviceKey || "").trim();
const operation = String(invocation.operation || "").trim();
const customer = context.customerProfile || {{}};
const language = activeLanguage(customer.preferred_language);
const selectedAccount = context.selectedAccountDetails || {{}};
const account = selectedAccount.account || {{}};
const product = (selectedAccount.products || {{}})[serviceKey] || {{}};
const selectedAccountId = String(account.account_id || "");
const allAccounts = context.customerAccounts || [];

api.addToContext("resolvedToolInvocation", {{
  serviceKey,
  toolArgs: invocation,
  operation,
}}, "simple");
api.addToContext("refreshCustomerId", customer.customer_id_display || customer.customer_id || "", "simple");
api.addToContext(
  "toolMessagePrefix",
  pendingEnvelope && pendingEnvelope.serviceKey ? String(context.verificationMessage || "").trim() : "",
  "simple"
);
api.addToContext("toolExecutionMode", "local", "simple");
api.addToContext("toolResponseMessage", "", "simple");
api.addToContext("toolResultOutput", "", "simple");

function setPrecomputed(message) {{
  api.addToContext("toolExecutionMode", "precomputed", "simple");
  api.addToContext("toolResponseMessage", message, "simple");
}}

if (!serviceKey || !operation) {{
  setPrecomputed("I could not determine the requested banking action.");
}} else if (["checking", "savings", "foreign_currency"].includes(serviceKey) && operation === "transfer_funds") {{
  const amount = Number(invocation.amount || 0);
  if (!(amount > 0)) {{
    setPrecomputed(t(language, "invalid_amount"));
  }} else {{
    const requestedTargetAccountId = extractAccountId(invocation.targetAccountId || "") || selectedAccountId;
    let requestedTargetProduct = normalizeProductType(invocation.targetProductType || "");
    const selectedAccountProducts = ((selectedAccount.account || {{}}).product_types) || [];

    if (!requestedTargetProduct && requestedTargetAccountId === selectedAccountId) {{
      if (serviceKey === "checking" && selectedAccountProducts.includes("savings")) {{
        requestedTargetProduct = "savings";
      }} else if (serviceKey === "savings" && selectedAccountProducts.includes("checking")) {{
        requestedTargetProduct = "checking";
      }}
    }}

    const targetAccountEntry = findOwnedAccount(requestedTargetAccountId);
    if (!requestedTargetProduct) {{
      setPrecomputed(t(language, "transfer_target_required"));
    }} else if (!["checking", "savings", "foreign_currency"].includes(requestedTargetProduct)) {{
      setPrecomputed(t(language, "transfer_supported_products"));
    }} else if (!targetAccountEntry) {{
      setPrecomputed(t(language, "owned_accounts_only", {{
        accounts: buildAccountOptions(language, allAccounts),
      }}));
    }} else if (!accountEntryHasProduct(targetAccountEntry, requestedTargetProduct)) {{
      setPrecomputed(t(language, "target_product_not_available", {{
        product: localizeProduct(language, requestedTargetProduct),
      }}));
    }} else {{
      const payload = {{
        from_account_id: Number(selectedAccountId),
        from_product_type: serviceKey,
        to_account_id: Number(requestedTargetAccountId),
        to_product_type: requestedTargetProduct,
        amount,
        currency: normalizeCurrency(invocation.currency || invocation.sourceCurrency || account.currency || product.primary_currency || "ILS"),
      }};
      if (String(invocation.reference || "").trim()) {{
        payload.reference = String(invocation.reference).trim();
      }}
      if (String(invocation.description || "").trim()) {{
        payload.description = String(invocation.description).trim();
      }} else if (String(invocation.requestSummary || "").trim()) {{
        payload.description = String(invocation.requestSummary).trim();
      }}
      api.addToContext("toolExecutionMode", "transfer_api", "simple");
      api.addToContext("liveActionPayloadJson", JSON.stringify(payload), "simple");
    }}
  }}
}} else if (serviceKey === "credit_card" && operation === "change_credit_limit") {{
  const newCreditLimit = Number(invocation.newCreditLimit || 0);
  if (!(newCreditLimit > 0)) {{
    setPrecomputed("Please provide a new positive credit limit.");
  }} else {{
    const payload = {{
      new_credit_limit: newCreditLimit,
    }};
    if (String(invocation.reason || "").trim()) {{
      payload.reason = String(invocation.reason).trim();
    }}
    if (String(invocation.reference || "").trim()) {{
      payload.reference = String(invocation.reference).trim();
    }}
    api.addToContext("toolExecutionMode", "credit_limit_api", "simple");
    api.addToContext("liveActionPayloadJson", JSON.stringify(payload), "simple");
  }}
}} else if (serviceKey === "customer_profile" && operation === "change_phone_number") {{
  const newPhoneNumber = sanitizeDigits(invocation.newPhoneNumber || "");
  if (!isValidIsraeliMobile(newPhoneNumber)) {{
    setPrecomputed(t(language, "invalid_phone_number"));
  }} else {{
    api.addToContext("toolExecutionMode", "phone_patch_api", "simple");
    api.addToContext("liveActionPayloadJson", JSON.stringify({{
      phone_number: newPhoneNumber,
      passkey: customer.personal_passkey || "",
    }}), "simple");
  }}
}}
""".strip()


def deterministic_execution_code() -> str:
    operation_catalog = {
        key: list(definition["operations"].keys())
        for key, definition in PRODUCT_DEFINITIONS.items()
    }
    return f"""
{js_runtime_helpers()}

const resolved = context.resolvedToolInvocation || {{}};
const invocation = resolved.toolArgs || {{}};
const serviceKey = String(resolved.serviceKey || "").trim();
const operation = String(resolved.operation || invocation.operation || "").trim();
const customer = context.customerProfile || {{}};
const language = activeLanguage(customer.preferred_language);
const selectedAccount = context.selectedAccountDetails || {{}};
const account = selectedAccount.account || {{}};
const selectedProducts = selectedAccount.products || {{}};
const product = selectedProducts[serviceKey] || {{}};
const currency = normalizeCurrency(account.currency || product.primary_currency || "ILS") || "ILS";
const productTransactions = getProductTransactions(product, serviceKey);
const operationCatalog = {json.dumps(operation_catalog, ensure_ascii=False, indent=2)};
const supportedProfileOperations = {json.dumps(list(PROFILE_TOOL_DEFINITION["operations"].keys()))};
const mode = String(context.toolExecutionMode || "").trim();

function persistCustomerAccounts(updatedAccounts) {{
  const selectedAccountId = String(context.selectedAccountId || "");
  const refreshedSelected = (updatedAccounts || []).find((entry) => {{
    return String((((entry || {{}}).account || {{}}).account_id) || "") === selectedAccountId;
  }}) || null;
  api.addToContext("customerAccounts", updatedAccounts, "simple");
  api.addToContext("selectedAccountDetails", refreshedSelected, "simple");
  api.addToContext("selectedAccountProductKeys", refreshedSelected ? Object.keys(refreshedSelected.products || {{}}) : [], "simple");
}}

function saveResult(message) {{
  api.addToContext("toolResponseMessage", message, "simple");
  api.addToContext("toolResultOutput", finalToolMessage(message), "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    "A deterministic result was already sent. In the customer's preferred language, ask in one short sentence what else they need next.",
    "simple"
  );
  clearToolExecutionState();
}}

if (mode === "precomputed") {{
  saveResult(String(context.toolResponseMessage || "I could not complete that request."));
}} else if (serviceKey === "customer_profile") {{
  let message = "";
  switch (operation) {{
    case "get_profile_summary":
      message = `Customer summary: ${{customer.full_name || ((customer.first_name || "") + " " + (customer.last_name || "")).trim()}}, customer ID ${{customer.customer_id_display || customer.customer_id}}, preferred language ${{customer.preferred_language || "en-US"}}, segment ${{customer.segment || "n/a"}}, and active account ${{account.account_label || "n/a"}}.`;
      break;
    case "get_contact_details":
      message = `Your current mobile number is ${{customer.phone_number || "not available"}}, your email is ${{customer.email || "not available"}}, your preferred language is ${{customer.preferred_language || "en-US"}}, and your preferred contact channel is ${{customer.preferred_contact_channel || "not available"}}.`;
      break;
    case "change_phone_number":
      message = t(language, "invalid_phone_number");
      break;
    case "repeat_original_request":
      message = `Your original request was: ${{context.firstCustomerUtterance || invocation.requestSummary || "not available"}}`;
      break;
    default:
      message = "I completed the customer profile request.";
      break;
  }}
  saveResult(message);
}} else {{
  const supportedOperations = operationCatalog[serviceKey] || [];
  const resolvedOperation = supportedOperations.includes(operation) ? operation : (supportedOperations[0] || "");
  let message = "";

  switch (serviceKey) {{
    case "checking":
      switch (resolvedOperation) {{
        case "get_balance":
          message = `Your checking balance is ${{formatMoney(product.current_balance, currency)}} and your available balance is ${{formatMoney(product.available_balance, currency)}}.`;
          break;
        case "recent_transactions":
          message = `Your latest checking transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
          break;
        case "transfer_funds":
          message = t(language, "transfer_target_required");
          break;
        case "overdraft_status":
          message = `Your overdraft limit is ${{formatMoney(product.overdraft_limit, currency)}} and your available balance is ${{formatMoney(product.available_balance, currency)}}.`;
          break;
        case "account_details":
          message = `Your checking IBAN is ${{product.iban || "not available"}}, debit card ending is ${{product.debit_card_last4 || "not available"}}, direct deposit is ${{product.direct_deposit_enabled ? "enabled" : "not enabled"}}, and the next statement date is ${{formatDate(product.next_statement_date)}}.`;
          break;
      }}
      break;
    case "savings":
      switch (resolvedOperation) {{
        case "get_balance":
          message = `Your savings balance is ${{formatMoney(product.current_balance, currency)}} and the available balance is ${{formatMoney(product.available_balance, currency)}}.`;
          break;
        case "recent_transactions":
          message = `Your latest savings transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
          break;
        case "interest_details":
          message = `Your savings interest rate is ${{product.interest_rate}} percent and accrued interest year to date is ${{formatMoney(product.accrued_interest_ytd, currency)}}.`;
          break;
        case "transfer_funds":
          message = t(language, "transfer_target_required");
          break;
        case "savings_plan":
          message = `Your savings goal is ${{product.goal_name || "not specified"}}, your recurring monthly contribution is ${{formatMoney(product.monthly_contribution, currency)}}, the linked source account is ${{product.auto_transfer_source_account_id || "not specified"}}, and the maturity setting is ${{product.maturity_date || "Open-ended"}}.`;
          break;
      }}
      break;
    case "mortgage":
      switch (resolvedOperation) {{
        case "outstanding_balance":
          message = `Your mortgage outstanding principal is ${{formatMoney(product.outstanding_principal, currency)}} at an interest rate of ${{product.interest_rate}} percent.`;
          break;
        case "next_payment":
          message = `Your next mortgage payment is ${{formatMoney(product.monthly_payment, currency)}} on ${{formatDate(product.next_payment_date)}}.`;
          break;
        case "recent_transactions":
          message = `Your latest mortgage transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
          break;
        case "escrow_details":
          message = `Your escrow balance is ${{formatMoney(product.escrow_balance, currency)}} and the loan to value is ${{product.loan_to_value_pct}} percent.`;
          break;
        case "payment_breakdown": {{
          const latestPayment = productTransactions[0] || {{}};
          message = `On your latest mortgage payment, principal was ${{formatMoney(latestPayment.principal_component, currency)}}, interest was ${{formatMoney(latestPayment.interest_component, currency)}}, escrow was ${{formatMoney(latestPayment.escrow_component, currency)}}, and remaining principal was ${{formatMoney(latestPayment.remaining_principal || product.outstanding_principal, currency)}}.`;
          break;
        }}
        case "advance_payment": {{
          const amount = Number(invocation.amount || 0);
          if (!(amount > 0)) {{
            message = t(language, "invalid_amount");
            break;
          }}

          const updatedAccounts = cloneData(context.customerAccounts || []) || [];
          const selectedAccountId = String(account.account_id || "");
          let fundingAccountId = extractAccountId(invocation.fundingAccountId || "");
          let fundingProductKey = normalizeProductType(invocation.fundingProductType || "");

          if (!fundingAccountId || !fundingProductKey) {{
            const defaultFunding = pickOwnedFundingSource();
            if (defaultFunding) {{
              fundingAccountId = fundingAccountId || defaultFunding.accountId;
              fundingProductKey = fundingProductKey || defaultFunding.productKey;
            }}
          }}

          const fundingEntry = updatedAccounts.find((entry) => {{
            return String((((entry || {{}}).account || {{}}).account_id) || "") === fundingAccountId;
          }}) || null;
          if (!fundingEntry) {{
            message = t(language, "owned_accounts_only", {{
              accounts: buildAccountOptions(language, context.customerAccounts || []),
            }});
            break;
          }}
          if (!["checking", "savings"].includes(fundingProductKey) || !accountEntryHasProduct(fundingEntry, fundingProductKey)) {{
            message = t(language, "transfer_supported_products");
            break;
          }}

          const fundingProduct = getAccountProduct(fundingEntry, fundingProductKey) || {{}};
          const availableBalance = Number(
            typeof fundingProduct.available_balance !== "undefined"
              ? fundingProduct.available_balance
              : (typeof fundingProduct.current_balance !== "undefined" ? fundingProduct.current_balance : 0)
          );
          if (availableBalance < amount) {{
            message = t(language, "insufficient_funds", {{
              accountId: fundingAccountId,
              amount: formatMoney(amount, currency),
            }});
            break;
          }}

          fundingProduct.current_balance = roundMoney(
            Number(typeof fundingProduct.current_balance !== "undefined" ? fundingProduct.current_balance : availableBalance) - amount
          );
          if (typeof fundingProduct.available_balance !== "undefined") {{
            fundingProduct.available_balance = roundMoney(
              Number(typeof fundingProduct.available_balance !== "undefined" ? fundingProduct.available_balance : availableBalance) - amount
            );
          }}

          product.outstanding_principal = roundMoney(Math.max(0, Number(product.outstanding_principal || 0) - amount));
          const effectiveDate = String(invocation.executionDate || "").trim() || new Date().toISOString().slice(0, 10);

          const mortgageTransactions = Array.isArray(product.transactions) ? product.transactions : [];
          mortgageTransactions.unshift({{
            transaction_id: `SIM-MORT-${{selectedAccountId}}-${{Date.now()}}`,
            account_id: Number(selectedAccountId),
            value_date: effectiveDate,
            amount,
            currency,
            description: "Simulated advance mortgage payment",
            transaction_type: "advance_payment",
            principal_component: amount,
            interest_component: 0,
            escrow_component: 0,
            remaining_principal: product.outstanding_principal,
            status: "SIMULATED",
          }});
          product.transactions = mortgageTransactions.slice(0, 20);

          const sourceTransactions = Array.isArray(fundingProduct.transactions) ? fundingProduct.transactions : [];
          sourceTransactions.unshift({{
            transaction_id: `SIM-FUND-${{fundingAccountId}}-${{Date.now()}}`,
            account_id: Number(fundingAccountId),
            value_date: effectiveDate,
            amount,
            currency,
            description: `Simulated mortgage advance payment to account ${{selectedAccountId}}`,
            transaction_type: "internal_transfer_out",
            direction: "debit",
            balance_after: typeof fundingProduct.available_balance !== "undefined"
              ? fundingProduct.available_balance
              : fundingProduct.current_balance,
            status: "SIMULATED",
          }});
          fundingProduct.transactions = sourceTransactions.slice(0, 20);

          persistCustomerAccounts(updatedAccounts);
          message = t(language, "mortgage_advance_recorded", {{
            amount: formatMoney(amount, currency),
            fromAccount: fundingAccountId,
            toAccount: selectedAccountId,
            remainingPrincipal: formatMoney(product.outstanding_principal, currency),
          }});
          break;
        }}
      }}
      break;
    case "investments":
      switch (resolvedOperation) {{
        case "portfolio_summary":
          message = `Your portfolio value is ${{formatMoney(product.portfolio_value, currency)}}, cash position is ${{formatMoney(product.cash_position, currency)}}, and risk level is ${{product.risk_level}}.`;
          break;
        case "top_holdings":
          message = `Your top investment holdings are: ${{holdingsLines(product.holdings, 5)}}.`;
          break;
        case "recent_transactions":
          message = `Your latest investment transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
          break;
        case "cash_position":
          message = `Your investment cash position is ${{formatMoney(product.cash_position, currency)}}, realized P and L year to date is ${{formatMoney(product.realized_pnl_ytd, currency)}}, and unrealized P and L is ${{formatMoney(product.unrealized_pnl, currency)}}.`;
          break;
        case "performance_summary":
          message = `Your investment portfolio value is ${{formatMoney(product.portfolio_value, currency)}}, realized P and L year to date is ${{formatMoney(product.realized_pnl_ytd, currency)}}, unrealized P and L is ${{formatMoney(product.unrealized_pnl, currency)}}, and the latest activity was: ${{transactionLines(productTransactions, currency, 1)}}.`;
          break;
      }}
      break;
    case "credit_card":
      switch (resolvedOperation) {{
        case "recent_transactions":
          message = `Your latest credit card transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
          break;
        case "credit_limit":
          message = `Your credit limit is ${{formatMoney(product.credit_limit, currency)}}, current balance is ${{formatMoney(product.current_balance, currency)}}, and available credit is ${{formatMoney(product.available_credit, currency)}}.`;
          break;
        case "payment_due":
          message = `Your minimum payment due is ${{formatMoney(product.minimum_payment_due, currency)}} on ${{formatDate(product.payment_due_date)}}.`;
          break;
        case "change_credit_limit":
          message = "Please provide a new credit limit.";
          break;
        case "rewards_balance":
          message = `Your rewards points balance is ${{product.rewards_points || 0}} and the authorized users are ${{(product.authorized_users || []).join(", ") || "none"}}.`;
          break;
      }}
      break;
    case "foreign_currency":
      switch (resolvedOperation) {{
        case "wallet_balances":
          message = `Your foreign currency wallet balances are: ${{walletLines(product.fx_wallets)}}.`;
          break;
        case "recent_transactions":
          message = `Your latest foreign currency transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
          break;
        case "recent_fx_trade":
          message = `Your most recent FX trade was on ${{formatDate((product.last_fx_trade || {{}}).trade_date)}}: sold ${{(product.last_fx_trade || {{}}).sold_amount}} ${{(product.last_fx_trade || {{}}).from_currency}} and bought ${{(product.last_fx_trade || {{}}).bought_amount}} ${{(product.last_fx_trade || {{}}).to_currency}} at a rate of ${{(product.last_fx_trade || {{}}).rate}}.`;
          break;
        case "transfer_funds":
          message = t(language, "transfer_target_required");
          break;
        case "wire_capabilities":
          message = `International wires are ${{product.international_wire_enabled ? "enabled" : "not enabled"}} on this account, the primary currency is ${{product.primary_currency || currency}}, and the FX spread setting is ${{product.exchange_margin_bps || 0}} basis points.`;
          break;
      }}
      break;
  }}

  saveResult(message || `I completed the request for ${{localizeProduct(language, serviceKey)}}.`);
}}
""".strip()


def process_live_action_result_code(action_kind: str) -> str:
    return f"""
{js_runtime_helpers()}

const actionKind = {json.dumps(action_kind)};
const payload = readHttpPayload(context.liveActionResponse);
const resolved = context.resolvedToolInvocation || {{}};
const invocation = resolved.toolArgs || {{}};
const customer = context.customerProfile || {{}};
const language = activeLanguage(customer.preferred_language);
const selectedAccount = context.selectedAccountDetails || {{}};
const account = selectedAccount.account || {{}};
const currency = normalizeCurrency(invocation.currency || invocation.sourceCurrency || account.currency || "ILS") || "ILS";
let message = "";
let shouldRefresh = false;

switch (actionKind) {{
  case "transfer":
    if (String(payload.status || "").toLowerCase() === "posted") {{
      const transfer = payload.transfer || {{}};
      message = t(language, "transfer_posted", {{
        amount: formatMoney(transfer.amount || invocation.amount || 0, transfer.currency || currency),
        fromAccount: transfer.from_account_id || account.account_id || "the source account",
        toAccount: transfer.to_account_id || invocation.targetAccountId || "the requested destination",
      }});
      shouldRefresh = true;
    }}
    break;
  case "credit_limit":
    if (String(payload.status || "").toLowerCase() === "updated") {{
      message = t(language, "credit_limit_changed", {{
        oldLimit: formatMoney(payload.old_credit_limit || 0, currency),
        newLimit: formatMoney(payload.new_credit_limit || invocation.newCreditLimit || 0, currency),
      }});
      shouldRefresh = true;
    }}
    break;
  case "phone":
    if (String(payload.status || "").toLowerCase() === "updated") {{
      message = t(language, "phone_number_changed", {{
        oldPhone: payload.old_phone_number || customer.phone_number || "",
        newPhone: payload.new_phone_number || sanitizeDigits(invocation.newPhoneNumber || ""),
      }});
      shouldRefresh = true;
    }} else if (String(payload.status || "").toLowerCase() === "unchanged") {{
      message = t(language, "phone_number_unchanged", {{
        phone: payload.new_phone_number || customer.phone_number || sanitizeDigits(invocation.newPhoneNumber || ""),
      }});
    }}
    break;
}}

if (!message) {{
  message = t(language, "action_failed", {{
    reason: extractApiErrorMessage(context.liveActionResponse),
  }});
}}

api.addToContext("toolResponseMessage", message, "simple");
api.addToContext("toolResultOutput", finalToolMessage(message), "simple");
api.addToContext(
  "toolFollowUpInstruction",
  "A deterministic result was already sent. In the customer's preferred language, ask in one short sentence what else they need next.",
  "simple"
);
api.addToContext("currentToolInvocation", null, "simple");
api.addToContext("pendingToolInvocation", null, "simple");
api.addToContext("resolvedToolInvocation", null, "simple");
api.addToContext("toolExecutionMode", "", "simple");
api.addToContext("toolMessagePrefix", "", "simple");
api.addToContext("liveActionPayloadJson", "", "simple");
api.addToContext("shouldRefreshCustomerContext", shouldRefresh, "simple");

if (!shouldRefresh) {{
  api.addToContext("liveActionResponse", null, "simple");
}}
""".strip()


def apply_customer_refresh_code() -> str:
    return f"""
{js_runtime_helpers()}

const response = readHttpPayload(context.customerRefreshResponse);
const refreshedCustomer = response.customer || context.customerProfile || {{}};
const refreshedAccounts = response.accounts || context.customerAccounts || [];
const selectedAccountId = String(context.selectedAccountId || "");
const refreshedSelected = (refreshedAccounts || []).find((entry) => {{
  return String((((entry || {{}}).account || {{}}).account_id) || "") === selectedAccountId;
}}) || context.selectedAccountDetails || null;

api.addToContext("customerProfile", refreshedCustomer, "simple");
api.addToContext("customerAccounts", refreshedAccounts, "simple");
api.addToContext("accountCount", response.account_count || refreshedAccounts.length, "simple");
api.addToContext("selectedAccountDetails", refreshedSelected, "simple");
api.addToContext("selectedAccountProductKeys", refreshedSelected ? Object.keys(refreshedSelected.products || {{}}) : [], "simple");
api.addToContext("customerRefreshResponse", null, "simple");
api.addToContext("liveActionResponse", null, "simple");
clearToolExecutionState();
""".strip()


def product_execution_code(product_key: str, source: str) -> str:
    operations = list(PRODUCT_DEFINITIONS[product_key]["operations"].keys())
    return f"""
{js_runtime_helpers()}

const productKey = {json.dumps(product_key)};
const invocation = {{"live": (input.aiAgent && input.aiAgent.toolArgs) || {{}}, "pending": ((context.pendingToolInvocation || {{}}).toolArgs) || {{}}}}[{json.dumps(source)}] || {{}};
const operation = String(invocation.operation || "").trim();
const customer = context.customerProfile || {{}};
const language = activeLanguage(customer.preferred_language);
const selectedAccount = context.selectedAccountDetails || {{}};
const account = selectedAccount.account || {{}};
const products = selectedAccount.products || {{}};
const product = products[productKey] || {{}};
const currency = account.currency || "USD";
const localizedProduct = localizeProduct(language, productKey);
const productTransactions = getProductTransactions(product, productKey);

function resolveExecutionDate() {{
  return invocation.executionDate || "the requested date";
}}

function runOperation() {{
  switch (productKey) {{
    case "checking":
      switch (operation) {{
        case "get_balance":
          return `Your checking balance is ${{formatMoney(product.current_balance, currency)}} and your available balance is ${{formatMoney(product.available_balance, currency)}}.`;
        case "recent_transactions":
          return `Your latest checking transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "transfer_funds":
          return t(language, "transfer_posted", {{
            amount: formatMoney(invocation.amount || 0, invocation.currency || currency),
            fromAccount: account.account_id || "the source account",
            toAccount: invocation.targetAccountId || "the requested destination",
          }});
        case "overdraft_status":
          return `Your overdraft limit is ${{formatMoney(product.overdraft_limit, currency)}} and your available balance is ${{formatMoney(product.available_balance, currency)}}.`;
      }}
      break;
    case "savings":
      switch (operation) {{
        case "get_balance":
          return `Your savings balance is ${{formatMoney(product.current_balance, currency)}} and the available balance is ${{formatMoney(product.available_balance, currency)}}.`;
        case "recent_transactions":
          return `Your latest savings transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "interest_details":
          return `Your savings interest rate is ${{product.interest_rate}} percent and accrued interest year to date is ${{formatMoney(product.accrued_interest_ytd, currency)}}.`;
        case "transfer_funds":
          return t(language, "transfer_posted", {{
            amount: formatMoney(invocation.amount || 0, invocation.currency || currency),
            fromAccount: account.account_id || "the source account",
            toAccount: invocation.targetAccountId || "the requested destination",
          }});
      }}
      break;
    case "mortgage":
      switch (operation) {{
        case "outstanding_balance":
          return `Your mortgage outstanding principal is ${{formatMoney(product.outstanding_principal, currency)}} at an interest rate of ${{product.interest_rate}} percent.`;
        case "next_payment":
          return `Your next mortgage payment is ${{formatMoney(product.monthly_payment, currency)}} on ${{formatDate(product.next_payment_date)}}.`;
        case "recent_transactions":
          return `Your latest mortgage transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "escrow_details":
          return `Your escrow balance is ${{formatMoney(product.escrow_balance, currency)}} and the loan to value is ${{product.loan_to_value_pct}} percent.`;
      }}
      break;
    case "investments":
      switch (operation) {{
        case "portfolio_summary":
          return `Your portfolio value is ${{formatMoney(product.portfolio_value, currency)}}, cash position is ${{formatMoney(product.cash_position, currency)}}, and risk level is ${{product.risk_level}}.`;
        case "top_holdings":
          return `Your top investment holdings are: ${{holdingsLines(product.holdings, 5)}}.`;
        case "recent_transactions":
          return `Your latest investment transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "cash_position":
          return `Your investment cash position is ${{formatMoney(product.cash_position, currency)}}, realized P and L year to date is ${{formatMoney(product.realized_pnl_ytd, currency)}}, and unrealized P and L is ${{formatMoney(product.unrealized_pnl, currency)}}.`;
      }}
      break;
    case "credit_card":
      switch (operation) {{
        case "recent_transactions":
          return `Your latest credit card transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "credit_limit":
          return `Your credit limit is ${{formatMoney(product.credit_limit, currency)}}, current balance is ${{formatMoney(product.current_balance, currency)}}, and available credit is ${{formatMoney(product.available_credit, currency)}}.`;
        case "payment_due":
          return `Your minimum payment due is ${{formatMoney(product.minimum_payment_due, currency)}} on ${{formatDate(product.payment_due_date)}}.`;
        case "change_credit_limit":
          return t(language, "credit_limit_changed", {{
            oldLimit: formatMoney(product.credit_limit, currency),
            newLimit: formatMoney(invocation.newCreditLimit || product.credit_limit, currency),
          }});
      }}
      break;
    case "foreign_currency":
      switch (operation) {{
        case "wallet_balances":
          return `Your foreign currency wallet balances are: ${{walletLines(product.fx_wallets)}}.`;
        case "recent_transactions":
          return `Your latest foreign currency transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "recent_fx_trade":
          return `Your most recent FX trade was on ${{formatDate((product.last_fx_trade || {{}}).trade_date)}}: sold ${{(product.last_fx_trade || {{}}).sold_amount}} ${{(product.last_fx_trade || {{}}).from_currency}} and bought ${{(product.last_fx_trade || {{}}).bought_amount}} ${{(product.last_fx_trade || {{}}).to_currency}} at a rate of ${{(product.last_fx_trade || {{}}).rate}}.`;
        case "transfer_funds":
          return t(language, "transfer_posted", {{
            amount: formatMoney(invocation.amount || 0, invocation.sourceCurrency || invocation.currency || currency),
            fromAccount: account.account_id || "the source account",
            toAccount: invocation.targetAccountId || "the requested destination",
          }});
      }}
      break;
  }}

  return `I completed the mock request for ${{localizedProduct}}.`;
}}

const supportedOperations = {json.dumps(operations)};
const resolvedOperation = supportedOperations.includes(operation) ? operation : supportedOperations[0];
const message = runOperation(resolvedOperation);

api.addToContext("toolResponseMessage", message, "simple");
api.addToContext("toolFollowUpInstruction", "A deterministic result was already sent. In the customer's preferred language, ask in one short sentence what else they need on the active account.", "simple");

if ({json.dumps(source)} === "pending") {{
  api.addToContext("pendingToolInvocation", null, "simple");
}}
""".strip()


def profile_execution_code(source: str) -> str:
    operations = list(PROFILE_TOOL_DEFINITION["operations"].keys())
    return f"""
{js_runtime_helpers()}

const invocation = {{"live": (input.aiAgent && input.aiAgent.toolArgs) || {{}}, "pending": ((context.pendingToolInvocation || {{}}).toolArgs) || {{}}}}[{json.dumps(source)}] || {{}};
const operation = String(invocation.operation || "").trim();
const customer = context.customerProfile || {{}};
const language = activeLanguage(customer.preferred_language);
const supportedOperations = {json.dumps(operations)};
const resolvedOperation = supportedOperations.includes(operation) ? operation : supportedOperations[0];
let message = "";

switch (resolvedOperation) {{
  case "get_profile_summary":
    message = `Customer summary: ${{customer.full_name || ((customer.first_name || "") + " " + (customer.last_name || "")).trim()}}, customer ID ${{customer.customer_id}}, preferred language ${{customer.preferred_language || "en-US"}}, segment ${{customer.segment || "n/a"}}, and active account ${{((context.selectedAccountDetails || {{}}).account || {{}}).account_label || "n/a"}}.`;
    break;
  case "get_contact_details":
    message = `Your current mobile number is ${{customer.phone_number || "not available"}}, your email is ${{customer.email || "not available"}}, your preferred language is ${{customer.preferred_language || "en-US"}}, and your preferred contact channel is ${{customer.preferred_contact_channel || "not available"}}.`;
    break;
  case "change_phone_number": {{
    const oldPhone = customer.phone_number || "";
    const newPhone = sanitizeDigits(invocation.newPhoneNumber || "");
    if (!isValidIsraeliMobile(newPhone)) {{
      message = t(language, "invalid_phone_number");
    }} else {{
      customer.phone_number = newPhone;
      api.addToContext("customerProfile", customer, "simple");
      message = t(language, "phone_number_changed", {{
        oldPhone,
        newPhone,
      }});
    }}
    break;
  }}
  case "repeat_original_request":
    message = `Your original request was: ${{context.firstCustomerUtterance || invocation.requestSummary || "not available"}}`;
    break;
}}

api.addToContext("toolResponseMessage", message, "simple");
api.addToContext("toolFollowUpInstruction", "A deterministic result was already sent. In the customer's preferred language, ask in one short sentence what else they need.", "simple");

if ({json.dumps(source)} === "pending") {{
  api.addToContext("pendingToolInvocation", null, "simple");
}}
""".strip()


def pending_execution_code() -> str:
    operation_catalog = {
        key: list(definition["operations"].keys())
        for key, definition in PRODUCT_DEFINITIONS.items()
    }
    return f"""
{js_runtime_helpers()}

const invocation = ((context.pendingToolInvocation || {{}}).toolArgs) || {{}};
const serviceKey = String(((context.pendingToolInvocation || {{}}).serviceKey) || "").trim();
const operation = String(invocation.operation || "").trim();
const customer = context.customerProfile || {{}};
const language = activeLanguage(customer.preferred_language);
const selectedAccount = context.selectedAccountDetails || {{}};
const account = selectedAccount.account || {{}};
const products = selectedAccount.products || {{}};
const product = products[serviceKey] || {{}};
const currency = account.currency || "USD";
const localizedProduct = localizeProduct(language, serviceKey);
const operationCatalog = {json.dumps(operation_catalog, ensure_ascii=False, indent=2)};
const productTransactions = getProductTransactions(product, serviceKey);

function resolveExecutionDate() {{
  return invocation.executionDate || "the requested date";
}}

function runOperation() {{
  switch (serviceKey) {{
    case "customer_profile":
      switch (operation) {{
        case "get_profile_summary":
          return `Customer summary: ${{customer.full_name || ((customer.first_name || "") + " " + (customer.last_name || "")).trim()}}, customer ID ${{customer.customer_id}}, preferred language ${{customer.preferred_language || "en-US"}}, segment ${{customer.segment || "n/a"}}, and active account ${{account.account_label || "n/a"}}.`;
        case "get_contact_details":
          return `Your current mobile number is ${{customer.phone_number || "not available"}}, your email is ${{customer.email || "not available"}}, your preferred language is ${{customer.preferred_language || "en-US"}}, and your preferred contact channel is ${{customer.preferred_contact_channel || "not available"}}.`;
        case "change_phone_number": {{
          const oldPhone = customer.phone_number || "";
          const newPhone = sanitizeDigits(invocation.newPhoneNumber || "");
          if (!isValidIsraeliMobile(newPhone)) {{
            return t(language, "invalid_phone_number");
          }}
          customer.phone_number = newPhone;
          api.addToContext("customerProfile", customer, "simple");
          return t(language, "phone_number_changed", {{
            oldPhone,
            newPhone,
          }});
        }}
        case "repeat_original_request":
          return `Your original request was: ${{context.firstCustomerUtterance || invocation.requestSummary || "not available"}}`;
      }}
      break;
    case "checking":
      switch (operation) {{
        case "get_balance":
          return `Your checking balance is ${{formatMoney(product.current_balance, currency)}} and your available balance is ${{formatMoney(product.available_balance, currency)}}.`;
        case "recent_transactions":
          return `Your latest checking transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "transfer_funds":
          return t(language, "transfer_posted", {{
            amount: formatMoney(invocation.amount || 0, invocation.currency || currency),
            fromAccount: account.account_id || "the source account",
            toAccount: invocation.targetAccountId || "the requested destination",
          }});
        case "overdraft_status":
          return `Your overdraft limit is ${{formatMoney(product.overdraft_limit, currency)}} and your available balance is ${{formatMoney(product.available_balance, currency)}}.`;
      }}
      break;
    case "savings":
      switch (operation) {{
        case "get_balance":
          return `Your savings balance is ${{formatMoney(product.current_balance, currency)}} and the available balance is ${{formatMoney(product.available_balance, currency)}}.`;
        case "recent_transactions":
          return `Your latest savings transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "interest_details":
          return `Your savings interest rate is ${{product.interest_rate}} percent and accrued interest year to date is ${{formatMoney(product.accrued_interest_ytd, currency)}}.`;
        case "transfer_funds":
          return t(language, "transfer_posted", {{
            amount: formatMoney(invocation.amount || 0, invocation.currency || currency),
            fromAccount: account.account_id || "the source account",
            toAccount: invocation.targetAccountId || "the requested destination",
          }});
      }}
      break;
    case "mortgage":
      switch (operation) {{
        case "outstanding_balance":
          return `Your mortgage outstanding principal is ${{formatMoney(product.outstanding_principal, currency)}} at an interest rate of ${{product.interest_rate}} percent.`;
        case "next_payment":
          return `Your next mortgage payment is ${{formatMoney(product.monthly_payment, currency)}} on ${{formatDate(product.next_payment_date)}}.`;
        case "recent_transactions":
          return `Your latest mortgage transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "escrow_details":
          return `Your escrow balance is ${{formatMoney(product.escrow_balance, currency)}} and the loan to value is ${{product.loan_to_value_pct}} percent.`;
      }}
      break;
    case "investments":
      switch (operation) {{
        case "portfolio_summary":
          return `Your portfolio value is ${{formatMoney(product.portfolio_value, currency)}}, cash position is ${{formatMoney(product.cash_position, currency)}}, and risk level is ${{product.risk_level}}.`;
        case "top_holdings":
          return `Your top investment holdings are: ${{holdingsLines(product.holdings, 5)}}.`;
        case "recent_transactions":
          return `Your latest investment transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "cash_position":
          return `Your investment cash position is ${{formatMoney(product.cash_position, currency)}}, realized P and L year to date is ${{formatMoney(product.realized_pnl_ytd, currency)}}, and unrealized P and L is ${{formatMoney(product.unrealized_pnl, currency)}}.`;
      }}
      break;
    case "credit_card":
      switch (operation) {{
        case "recent_transactions":
          return `Your latest credit card transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "credit_limit":
          return `Your credit limit is ${{formatMoney(product.credit_limit, currency)}}, current balance is ${{formatMoney(product.current_balance, currency)}}, and available credit is ${{formatMoney(product.available_credit, currency)}}.`;
        case "payment_due":
          return `Your minimum payment due is ${{formatMoney(product.minimum_payment_due, currency)}} on ${{formatDate(product.payment_due_date)}}.`;
        case "change_credit_limit":
          return t(language, "credit_limit_changed", {{
            oldLimit: formatMoney(product.credit_limit, currency),
            newLimit: formatMoney(invocation.newCreditLimit || product.credit_limit, currency),
          }});
      }}
      break;
    case "foreign_currency":
      switch (operation) {{
        case "wallet_balances":
          return `Your foreign currency wallet balances are: ${{walletLines(product.fx_wallets)}}.`;
        case "recent_transactions":
          return `Your latest foreign currency transactions are: ${{transactionLines(productTransactions, currency, 20)}}.`;
        case "recent_fx_trade":
          return `Your most recent FX trade was on ${{formatDate((product.last_fx_trade || {{}}).trade_date)}}: sold ${{(product.last_fx_trade || {{}}).sold_amount}} ${{(product.last_fx_trade || {{}}).from_currency}} and bought ${{(product.last_fx_trade || {{}}).bought_amount}} ${{(product.last_fx_trade || {{}}).to_currency}} at a rate of ${{(product.last_fx_trade || {{}}).rate}}.`;
        case "transfer_funds":
          return t(language, "transfer_posted", {{
            amount: formatMoney(invocation.amount || 0, invocation.sourceCurrency || invocation.currency || currency),
            fromAccount: account.account_id || "the source account",
            toAccount: invocation.targetAccountId || "the requested destination",
          }});
      }}
      break;
  }}

  return `I completed the mock request for ${{localizedProduct}}.`;
}}

const supportedOperations = serviceKey === "customer_profile"
  ? {json.dumps(list(PROFILE_TOOL_DEFINITION["operations"].keys()))}
  : (operationCatalog[serviceKey] || []);
const resolvedOperation = supportedOperations.includes(operation) ? operation : (supportedOperations[0] || "");
const message = runOperation(resolvedOperation);

api.addToContext("toolResponseMessage", message, "simple");
api.addToContext("postVerificationFollowUp", t(language, "post_result_follow_up"), "simple");
api.addToContext("pendingToolInvocation", null, "simple");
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
            "Bootstrap Fake Banking Session",
            code_config(bootstrap_code()),
        )
        route = self.create_node(
            flow_id,
            bootstrap["_id"],
            "append",
            "code",
            "Route Conversation State",
            code_config(route_code()),
        )

        verify_if = self.create_node(
            flow_id,
            route["_id"],
            "append",
            "if",
            "If Awaiting Verification",
            if_config("{{ context.routingStep }}", "verify_input"),
        )
        verify_children = {node["type"]: node for node in self.relation_children(flow_id, verify_if["_id"])}
        verify_then = verify_children["then"]
        verify_else = verify_children["else"]

        verification_code_node = self.create_node(
            flow_id,
            verify_then["_id"],
            "append",
            "code",
            "Verify Personal Passkey",
            code_config(verification_code()),
        )
        verify_failed_if = self.create_node(
            flow_id,
            verification_code_node["_id"],
            "append",
            "if",
            "If Verification Failed",
            if_config("{{ context.verificationOutcome }}", "failed"),
        )
        verify_failed_children = {node["type"]: node for node in self.relation_children(flow_id, verify_failed_if["_id"])}
        verify_failed_then = verify_failed_children["then"]
        verify_failed_else = verify_failed_children["else"]
        self.create_node(
            flow_id,
            verify_failed_then["_id"],
            "append",
            "say",
            "Verification Failed Message",
            say_config("{{ context.verificationMessage }}"),
        )

        verify_pending_if = self.create_node(
            flow_id,
            verify_failed_else["_id"],
            "append",
            "if",
            "If Execute Pending Tool",
            if_config("{{ context.verificationOutcome }}", "execute_pending"),
        )
        verify_pending_children = {node["type"]: node for node in self.relation_children(flow_id, verify_pending_if["_id"])}
        verify_pending_then = verify_pending_children["then"]
        verify_pending_else = verify_pending_children["else"]

        self.create_node(
            flow_id,
            verify_pending_else["_id"],
            "append",
            "say",
            "Verification Success Message",
            say_config("{{ context.verificationMessage }}"),
        )

        customer_resolved_if = self.create_node(
            flow_id,
            verify_else["_id"],
            "append",
            "if",
            "If Customer Resolved",
            if_config("{{ context.customerResolved }}", "true"),
        )
        customer_children = {node["type"]: node for node in self.relation_children(flow_id, customer_resolved_if["_id"])}
        customer_then = customer_children["then"]
        customer_else = customer_children["else"]

        selected_account_if = self.create_node(
            flow_id,
            customer_then["_id"],
            "append",
            "if",
            "If Account Already Selected",
            if_config("{{ context.selectedAccountId }}", "", operand="neq"),
        )
        selected_children = {node["type"]: node for node in self.relation_children(flow_id, selected_account_if["_id"])}
        selected_then = selected_children["then"]
        selected_else = selected_children["else"]

        account_select_code_node = self.create_node(
            flow_id,
            selected_else["_id"],
            "append",
            "code",
            "Process Account Selection",
            code_config(account_selection_code()),
        )
        account_selected_if = self.create_node(
            flow_id,
            account_select_code_node["_id"],
            "append",
            "if",
            "If Account Selection Resolved",
            if_config("{{ context.accountSelectionResolved }}", "true"),
        )
        account_selected_children = {node["type"]: node for node in self.relation_children(flow_id, account_selected_if["_id"])}
        account_selected_then = account_selected_children["then"]
        account_selected_else = account_selected_children["else"]
        self.create_node(
            flow_id,
            account_selected_else["_id"],
            "append",
            "say",
            "Account Selection Prompt",
            say_config("{{ context.accountSelectionMessage }}"),
        )

        lookup_id_if = self.create_node(
            flow_id,
            customer_else["_id"],
            "append",
            "if",
            "If Customer ID Available",
            if_config("{{ context.routingStep }}", "lookup_customer"),
        )
        lookup_id_children = {node["type"]: node for node in self.relation_children(flow_id, lookup_id_if["_id"])}
        lookup_then = lookup_id_children["then"]
        lookup_else = lookup_id_children["else"]

        self.create_node(
            flow_id,
            lookup_else["_id"],
            "append",
            "say",
            "Ask Customer ID",
            say_config("{{ context.i18nCatalog.en.ask_customer_id }}"),
        )

        customer_directory = self.create_node(
            flow_id,
            lookup_then["_id"],
            "append",
            "httpRequest",
            "Load Fake Banking Customers",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/customers/{{{{ context.lookupCustomerId }}}}",
                context_key="fakeBankingDirectory",
            ),
        )
        process_lookup = self.create_node(
            flow_id,
            customer_directory["_id"],
            "append",
            "code",
            "Process Customer Lookup Result",
            code_config(lookup_customer_result_code()),
        )
        lookup_agent_if = self.create_node(
            flow_id,
            process_lookup["_id"],
            "append",
            "if",
            "If Lookup Ready For Agent",
            if_config("{{ context.lookupOutcome }}", "agent_ready"),
        )
        lookup_agent_children = {node["type"]: node for node in self.relation_children(flow_id, lookup_agent_if["_id"])}
        lookup_agent_then = lookup_agent_children["then"]
        lookup_agent_else = lookup_agent_children["else"]

        lookup_verify_if = self.create_node(
            flow_id,
            lookup_agent_else["_id"],
            "append",
            "if",
            "If Lookup Needs Verification",
            if_config("{{ context.lookupOutcome }}", "awaiting_verification"),
        )
        lookup_verify_children = {node["type"]: node for node in self.relation_children(flow_id, lookup_verify_if["_id"])}
        lookup_verify_then = lookup_verify_children["then"]
        lookup_verify_else = lookup_verify_children["else"]
        self.create_node(
            flow_id,
            lookup_verify_then["_id"],
            "append",
            "say",
            "Lookup Verification Prompt",
            say_config("{{ context.lookupMessage }}"),
        )
        self.create_node(
            flow_id,
            lookup_verify_else["_id"],
            "append",
            "say",
            "Lookup Failure Message",
            say_config("{{ context.lookupMessage }}"),
        )

        intro_say_from_lookup = self.create_node(
            flow_id,
            lookup_agent_then["_id"],
            "append",
            "say",
            "Single Account Intro",
            say_config("{{ context.lookupMessage }}"),
        )

        intro_say_from_selection = self.create_node(
            flow_id,
            account_selected_then["_id"],
            "append",
            "say",
            "Selected Account Intro",
            say_config("{{ context.accountSelectionMessage }}"),
        )

        selected_prepare = self.create_node(
            flow_id,
            selected_then["_id"],
            "append",
            "code",
            "Prepare AI Input",
            code_config(prepare_ai_input_code()),
        )
        lookup_prepare = self.create_node(
            flow_id,
            intro_say_from_lookup["_id"],
            "append",
            "code",
            "Prepare AI Input",
            code_config(prepare_ai_input_code()),
        )
        selection_prepare = self.create_node(
            flow_id,
            intro_say_from_selection["_id"],
            "append",
            "code",
            "Prepare AI Input",
            code_config(prepare_ai_input_code()),
        )

        ai_job = self.create_node(
            flow_id,
            selected_prepare["_id"],
            "append",
            "aiAgentJob",
            "Fake API Banking Intent Router",
            ai_agent_job_config(ai_agent["referenceId"]),
        )
        self.create_node(
            flow_id,
            lookup_prepare["_id"],
            "append",
            "goTo",
            "Go To AI Job",
            {
                "flowNode": {
                    "flow": flow_reference_id,
                    "node": ai_job["referenceId"],
                },
                "absorbContext": False,
                "executionMode": "continue",
                "injectedText": "",
                "injectedData": "{}",
                "parseIntents": False,
                "parseKeyphrases": False,
            },
        )
        self.create_node(
            flow_id,
            selection_prepare["_id"],
            "append",
            "goTo",
            "Go To AI Job",
            {
                "flowNode": {
                    "flow": flow_reference_id,
                    "node": ai_job["referenceId"],
                },
                "absorbContext": False,
                "executionMode": "continue",
                "injectedText": "",
                "injectedData": "{}",
                "parseIntents": False,
                "parseKeyphrases": False,
            },
        )

        ai_job_children = {node["type"]: node for node in self.relation_children(flow_id, ai_job["_id"])}
        default_node = ai_job_children["aiAgentJobDefault"]
        first_tool_placeholder = ai_job_children["aiAgentJobTool"]
        self.update_node(flow_id, default_node["_id"], "Default", {})
        self.update_node(flow_id, first_tool_placeholder["_id"], "Tool", tool_config(PRODUCT_ORDER[0]))

        tool_nodes = [first_tool_placeholder]
        for product_key in PRODUCT_ORDER[1:]:
            tool_nodes.append(
                self.create_node(
                    flow_id,
                    ai_job["_id"],
                    "appendChild",
                    "aiAgentJobTool",
                    "Tool",
                    tool_config(product_key),
                )
            )

        shared_execute_entry: dict[str, Any] | None = None

        for product_key, tool_node in zip(PRODUCT_ORDER, tool_nodes):
            preflight = self.create_node(
                flow_id,
                tool_node["_id"],
                "append",
                "code",
                f"Preflight {PRODUCT_DEFINITIONS[product_key]['tool_title']} Request",
                code_config(product_preflight_code(product_key)),
            )
            execute_if = self.create_node(
                flow_id,
                preflight["_id"],
                "append",
                "if",
                f"If Execute {PRODUCT_DEFINITIONS[product_key]['tool_title']}",
                if_config("{{ context.toolDecision }}", "execute"),
            )
            execute_children = {node["type"]: node for node in self.relation_children(flow_id, execute_if["_id"])}
            execute_then = execute_children["then"]
            execute_else = execute_children["else"]

            if shared_execute_entry is None:
                shared_execute_entry = self.create_node(
                    flow_id,
                    execute_then["_id"],
                    "append",
                    "code",
                    "Prepare Shared Tool Execution",
                    code_config(prepare_tool_execution_code()),
                )

                transfer_if = self.create_node(
                    flow_id,
                    shared_execute_entry["_id"],
                    "append",
                    "if",
                    "If Transfer API Action",
                    if_config("{{ context.toolExecutionMode }}", "transfer_api"),
                )
                transfer_children = {node["type"]: node for node in self.relation_children(flow_id, transfer_if["_id"])}
                transfer_then = transfer_children["then"]
                transfer_else = transfer_children["else"]
                transfer_request = self.create_node(
                    flow_id,
                    transfer_then["_id"],
                    "append",
                    "httpRequest",
                    "Execute Transfer Action",
                    http_request_config(
                        f"{FAKE_BANKING_API_BASE_URL}/transfers",
                        context_key="liveActionResponse",
                        method="POST",
                        payload_json="{{ context.liveActionPayloadJson }}",
                    ),
                )
                transfer_result = self.create_node(
                    flow_id,
                    transfer_request["_id"],
                    "append",
                    "code",
                    "Process Transfer Action Result",
                    code_config(process_live_action_result_code("transfer")),
                )
                transfer_refresh_if = self.create_node(
                    flow_id,
                    transfer_result["_id"],
                    "append",
                    "if",
                    "If Refresh Customer After Transfer",
                    if_config("{{ context.shouldRefreshCustomerContext }}", "true"),
                )
                transfer_refresh_children = {node["type"]: node for node in self.relation_children(flow_id, transfer_refresh_if["_id"])}
                transfer_refresh_then = transfer_refresh_children["then"]
                transfer_refresh_else = transfer_refresh_children["else"]
                transfer_refresh_request = self.create_node(
                    flow_id,
                    transfer_refresh_then["_id"],
                    "append",
                    "httpRequest",
                    "Refresh Customer After Transfer",
                    http_request_config(
                        f"{FAKE_BANKING_API_BASE_URL}/customers/{{{{ context.refreshCustomerId }}}}",
                        context_key="customerRefreshResponse",
                    ),
                )
                transfer_refresh_apply = self.create_node(
                    flow_id,
                    transfer_refresh_request["_id"],
                    "append",
                    "code",
                    "Apply Customer Refresh After Transfer",
                    code_config(apply_customer_refresh_code()),
                )
                transfer_refresh_say = self.create_node(
                    flow_id,
                    transfer_refresh_apply["_id"],
                    "append",
                    "say",
                    "Transfer Result Message",
                    say_config("{{ context.toolResultOutput }}"),
                )
                self.create_node(
                    flow_id,
                    transfer_refresh_say["_id"],
                    "append",
                    "aiAgentToolAnswer",
                    "Transfer Follow Up",
                    tool_answer_config(),
                )
                transfer_error_say = self.create_node(
                    flow_id,
                    transfer_refresh_else["_id"],
                    "append",
                    "say",
                    "Transfer Error Message",
                    say_config("{{ context.toolResultOutput }}"),
                )
                self.create_node(
                    flow_id,
                    transfer_error_say["_id"],
                    "append",
                    "aiAgentToolAnswer",
                    "Transfer Error Follow Up",
                    tool_answer_config(),
                )

                credit_if = self.create_node(
                    flow_id,
                    transfer_else["_id"],
                    "append",
                    "if",
                    "If Credit Limit API Action",
                    if_config("{{ context.toolExecutionMode }}", "credit_limit_api"),
                )
                credit_children = {node["type"]: node for node in self.relation_children(flow_id, credit_if["_id"])}
                credit_then = credit_children["then"]
                credit_else = credit_children["else"]
                credit_request = self.create_node(
                    flow_id,
                    credit_then["_id"],
                    "append",
                    "httpRequest",
                    "Execute Credit Limit Action",
                    http_request_config(
                        f"{FAKE_BANKING_API_BASE_URL}/accounts/{{{{ context.selectedAccountId }}}}/credit-limit-change",
                        context_key="liveActionResponse",
                        method="POST",
                        payload_json="{{ context.liveActionPayloadJson }}",
                    ),
                )
                credit_result = self.create_node(
                    flow_id,
                    credit_request["_id"],
                    "append",
                    "code",
                    "Process Credit Limit Action Result",
                    code_config(process_live_action_result_code("credit_limit")),
                )
                credit_refresh_if = self.create_node(
                    flow_id,
                    credit_result["_id"],
                    "append",
                    "if",
                    "If Refresh Customer After Credit Limit Change",
                    if_config("{{ context.shouldRefreshCustomerContext }}", "true"),
                )
                credit_refresh_children = {node["type"]: node for node in self.relation_children(flow_id, credit_refresh_if["_id"])}
                credit_refresh_then = credit_refresh_children["then"]
                credit_refresh_else = credit_refresh_children["else"]
                credit_refresh_request = self.create_node(
                    flow_id,
                    credit_refresh_then["_id"],
                    "append",
                    "httpRequest",
                    "Refresh Customer After Credit Limit Change",
                    http_request_config(
                        f"{FAKE_BANKING_API_BASE_URL}/customers/{{{{ context.refreshCustomerId }}}}",
                        context_key="customerRefreshResponse",
                    ),
                )
                credit_refresh_apply = self.create_node(
                    flow_id,
                    credit_refresh_request["_id"],
                    "append",
                    "code",
                    "Apply Customer Refresh After Credit Limit Change",
                    code_config(apply_customer_refresh_code()),
                )
                credit_refresh_say = self.create_node(
                    flow_id,
                    credit_refresh_apply["_id"],
                    "append",
                    "say",
                    "Credit Limit Result Message",
                    say_config("{{ context.toolResultOutput }}"),
                )
                self.create_node(
                    flow_id,
                    credit_refresh_say["_id"],
                    "append",
                    "aiAgentToolAnswer",
                    "Credit Limit Follow Up",
                    tool_answer_config(),
                )
                credit_error_say = self.create_node(
                    flow_id,
                    credit_refresh_else["_id"],
                    "append",
                    "say",
                    "Credit Limit Error Message",
                    say_config("{{ context.toolResultOutput }}"),
                )
                self.create_node(
                    flow_id,
                    credit_error_say["_id"],
                    "append",
                    "aiAgentToolAnswer",
                    "Credit Limit Error Follow Up",
                    tool_answer_config(),
                )

                phone_if = self.create_node(
                    flow_id,
                    credit_else["_id"],
                    "append",
                    "if",
                    "If Phone Update API Action",
                    if_config("{{ context.toolExecutionMode }}", "phone_patch_api"),
                )
                phone_children = {node["type"]: node for node in self.relation_children(flow_id, phone_if["_id"])}
                phone_then = phone_children["then"]
                phone_else = phone_children["else"]
                phone_request = self.create_node(
                    flow_id,
                    phone_then["_id"],
                    "append",
                    "httpRequest",
                    "Execute Phone Update Action",
                    http_request_config(
                        f"{FAKE_BANKING_API_BASE_URL}/customers/{{{{ context.refreshCustomerId }}}}/phone-number",
                        context_key="liveActionResponse",
                        method="PATCH",
                        payload_json="{{ context.liveActionPayloadJson }}",
                    ),
                )
                phone_result = self.create_node(
                    flow_id,
                    phone_request["_id"],
                    "append",
                    "code",
                    "Process Phone Update Action Result",
                    code_config(process_live_action_result_code("phone")),
                )
                phone_refresh_if = self.create_node(
                    flow_id,
                    phone_result["_id"],
                    "append",
                    "if",
                    "If Refresh Customer After Phone Update",
                    if_config("{{ context.shouldRefreshCustomerContext }}", "true"),
                )
                phone_refresh_children = {node["type"]: node for node in self.relation_children(flow_id, phone_refresh_if["_id"])}
                phone_refresh_then = phone_refresh_children["then"]
                phone_refresh_else = phone_refresh_children["else"]
                phone_refresh_request = self.create_node(
                    flow_id,
                    phone_refresh_then["_id"],
                    "append",
                    "httpRequest",
                    "Refresh Customer After Phone Update",
                    http_request_config(
                        f"{FAKE_BANKING_API_BASE_URL}/customers/{{{{ context.refreshCustomerId }}}}",
                        context_key="customerRefreshResponse",
                    ),
                )
                phone_refresh_apply = self.create_node(
                    flow_id,
                    phone_refresh_request["_id"],
                    "append",
                    "code",
                    "Apply Customer Refresh After Phone Update",
                    code_config(apply_customer_refresh_code()),
                )
                phone_refresh_say = self.create_node(
                    flow_id,
                    phone_refresh_apply["_id"],
                    "append",
                    "say",
                    "Phone Update Result Message",
                    say_config("{{ context.toolResultOutput }}"),
                )
                self.create_node(
                    flow_id,
                    phone_refresh_say["_id"],
                    "append",
                    "aiAgentToolAnswer",
                    "Phone Update Follow Up",
                    tool_answer_config(),
                )
                phone_error_say = self.create_node(
                    flow_id,
                    phone_refresh_else["_id"],
                    "append",
                    "say",
                    "Phone Update Error Message",
                    say_config("{{ context.toolResultOutput }}"),
                )
                self.create_node(
                    flow_id,
                    phone_error_say["_id"],
                    "append",
                    "aiAgentToolAnswer",
                    "Phone Update Error Follow Up",
                    tool_answer_config(),
                )

                local_execute_code = self.create_node(
                    flow_id,
                    phone_else["_id"],
                    "append",
                    "code",
                    "Execute Deterministic Tool Request",
                    code_config(deterministic_execution_code()),
                )
                local_execute_say = self.create_node(
                    flow_id,
                    local_execute_code["_id"],
                    "append",
                    "say",
                    "Deterministic Tool Result",
                    say_config("{{ context.toolResultOutput }}"),
                )
                self.create_node(
                    flow_id,
                    local_execute_say["_id"],
                    "append",
                    "aiAgentToolAnswer",
                    "Deterministic Tool Follow Up",
                    tool_answer_config(),
                )

                self.create_node(
                    flow_id,
                    verify_pending_then["_id"],
                    "append",
                    "goTo",
                    "Go To Pending Tool Execution",
                    {
                        "flowNode": {
                            "flow": flow_reference_id,
                            "node": shared_execute_entry["referenceId"],
                        },
                        "absorbContext": False,
                        "executionMode": "continue",
                        "injectedText": "",
                        "injectedData": "{}",
                        "parseIntents": False,
                        "parseKeyphrases": False,
                    },
                )
            else:
                self.create_node(
                    flow_id,
                    execute_then["_id"],
                    "append",
                    "goTo",
                    f"Go To Shared {PRODUCT_DEFINITIONS[product_key]['tool_title']} Execution",
                    {
                        "flowNode": {
                            "flow": flow_reference_id,
                            "node": shared_execute_entry["referenceId"],
                        },
                        "absorbContext": False,
                        "executionMode": "continue",
                        "injectedText": "",
                        "injectedData": "{}",
                        "parseIntents": False,
                        "parseKeyphrases": False,
                    },
                )

            verify_needed_if = self.create_node(
                flow_id,
                execute_else["_id"],
                "append",
                "if",
                f"If Verification Needed For {PRODUCT_DEFINITIONS[product_key]['tool_title']}",
                if_config("{{ context.toolDecision }}", "require_verification"),
            )
            verify_needed_children = {node["type"]: node for node in self.relation_children(flow_id, verify_needed_if["_id"])}
            verify_needed_then = verify_needed_children["then"]
            verify_needed_else = verify_needed_children["else"]

            self.create_node(
                flow_id,
                verify_needed_then["_id"],
                "append",
                "say",
                f"{PRODUCT_DEFINITIONS[product_key]['tool_title']} Verification Prompt",
                say_config("{{ context.toolResponseMessage }}"),
            )

            not_owned_say = self.create_node(
                flow_id,
                verify_needed_else["_id"],
                "append",
                "say",
                f"{PRODUCT_DEFINITIONS[product_key]['tool_title']} Not Owned",
                say_config("{{ context.toolResponseMessage }}"),
            )
            self.create_node(
                flow_id,
                not_owned_say["_id"],
                "append",
                "aiAgentToolAnswer",
                f"{PRODUCT_DEFINITIONS[product_key]['tool_title']} Not Owned Follow Up",
                tool_answer_config(),
            )

        profile_tool_node = self.create_node(
            flow_id,
            ai_job["_id"],
            "appendChild",
            "aiAgentJobTool",
            "Tool",
            profile_tool_config(),
        )
        profile_preflight = self.create_node(
            flow_id,
            profile_tool_node["_id"],
            "append",
            "code",
            "Preflight Customer Profile Request",
            code_config(profile_preflight_code()),
        )
        profile_execute_if = self.create_node(
            flow_id,
            profile_preflight["_id"],
            "append",
            "if",
            "If Execute Customer Profile",
            if_config("{{ context.toolDecision }}", "execute"),
        )
        profile_execute_children = {node["type"]: node for node in self.relation_children(flow_id, profile_execute_if["_id"])}
        profile_execute_then = profile_execute_children["then"]
        profile_execute_else = profile_execute_children["else"]

        if shared_execute_entry is None:
            raise RuntimeError("Shared tool execution entry was not created.")
        self.create_node(
            flow_id,
            profile_execute_then["_id"],
            "append",
            "goTo",
            "Go To Shared Customer Profile Execution",
            {
                "flowNode": {
                    "flow": flow_reference_id,
                    "node": shared_execute_entry["referenceId"],
                },
                "absorbContext": False,
                "executionMode": "continue",
                "injectedText": "",
                "injectedData": "{}",
                "parseIntents": False,
                "parseKeyphrases": False,
            },
        )

        self.create_node(
            flow_id,
            profile_execute_else["_id"],
            "append",
            "say",
            "Customer Profile Verification Prompt",
            say_config("{{ context.toolResponseMessage }}"),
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

    backup = create_snapshot_backup(client, config, BACKUP_LABEL)
    builder = FlowBuilder(client, config)
    result = builder.build()

    exporter = Exporter(client, config)
    exporter.export_all(include_packages=EXPORT_PACKAGES_AFTER_BUILD)

    print(f"Backup snapshot: {backup['zip_path']}")
    print(f"AI Agent: {result['ai_agent']['name']} ({result['ai_agent']['_id']})")
    print(f"Flow: {result['flow']['name']} ({result['flow']['_id']})")
    print(f"Flow referenceId: {result['flow_reference_id']}")
    print(f"AI Agent job node: {result['ai_job_node']['referenceId']}")
    print(f"Packages exported after build: {EXPORT_PACKAGES_AFTER_BUILD}")


if __name__ == "__main__":
    main()
