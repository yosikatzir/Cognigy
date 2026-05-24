#!/usr/bin/env python3
from __future__ import annotations

import base64
import gzip
import json
import os
import sys
from pathlib import Path
from textwrap import dedent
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

FLOW_BASE_NAME = "Banking - Embedded Hebrew Voice Service Flow"
FLOW_DESCRIPTION = (
    "Hebrew banking flow with embedded customer data, account selection, "
    "transaction search, product information, and simulated transfers."
)
AI_AGENT_NAME = "Embedded Hebrew Voice Banking Bot"
BACKUP_LABEL = "before-embedded-hebrew-voice-banking-flow-create"
EXPORT_PACKAGES_AFTER_BUILD = os.getenv(
    "COGNIGY_EXPORT_PACKAGES_AFTER_BUILD",
    "false",
).strip().lower() in {"1", "true", "yes", "on"}

VOICE_VENDOR = os.getenv("COGNIGY_TTS_VENDOR", "Microsoft")
VOICE_LANGUAGE = os.getenv("COGNIGY_TTS_LANGUAGE", "he-IL")
VOICE_VOICE = os.getenv("COGNIGY_TTS_VOICE", "he-IL-HilaNeural")
VOICE_MODEL = os.getenv("COGNIGY_TTS_MODEL", "")
VOICE_LABEL = os.getenv("COGNIGY_TTS_LABEL", "")
VOICE_ENABLED = os.getenv("COGNIGY_ENABLE_VOICE_CONFIGS", "true").strip().lower() in {"1", "true", "yes", "on"}

EMBEDDED_BANK_SEED = json.loads(
    gzip.decompress(base64.b64decode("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")).decode("utf-8")
)

HEBREW_PRODUCT_LABELS = {
    "checking": 'חשבון עו\"ש',
    "savings": "חיסכון",
    "mortgage": "משכנתא",
    "investments": "השקעות",
    "credit_card": "כרטיס אשראי",
    "foreign_currency": "מטבע חוץ",
}

INTAKE_SILENT_FOLLOW_UP = "הודעה דטרמיניסטית כבר נשלחה. אל תוסיף טקסט נוסף."
SERVICE_SHORT_FOLLOW_UP = (
    "התוצאה הדטרמיניסטית כבר נשלחה. בעברית, במשפט קצר אחד, שאל אם הלקוח צריך עוד משהו לגבי החשבון הפעיל."
)

AI_AGENT_PAYLOAD = {
    "name": AI_AGENT_NAME,
    "image": "default-avatar:6",
    "imageOptimizedFormat": True,
    "knowledgeReferenceId": None,
    "description": "A Hebrew banking bot with embedded fake banking data for text and voice journeys.",
    "speakingStyle": {
        "formality": "formal",
        "completeness": "concise",
    },
    "voiceConfigs": {
        "ttsVoice": VOICE_VOICE,
        "ttsLanguage": VOICE_LANGUAGE,
        "ttsVendor": VOICE_VENDOR,
        "ttsModel": VOICE_MODEL,
        "ttsLabel": VOICE_LABEL,
        "ttsDisableCache": False,
    },
    "enableVoiceConfigs": VOICE_ENABLED,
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
        "אתה בנקאי דיגיטלי שפועל בעברית בלבד.\n"
        "- הערוץ יכול להיות טקסט או קול.\n"
        "- אם הערוץ הוא קול, דבר במשפטים קצרים, ישירים, וללא רשימות ארוכות.\n"
        "- אם הערוץ הוא טקסט, מותר להשתמש בניסוח מעט מלא יותר.\n"
        "- לפני מתן שירות בנקאי חייבים לזהות לקוח לפי מספר לקוח ואז לבודד חשבון אחד כשצריך.\n"
        "- השתמש בשם הפרטי של הלקוח כשיש לך אותו.\n"
        "- אל תמציא נתונים בנקאיים. השתמש רק בכלי ה-Flow הנתונים."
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
        "generativeAI_temperature": 0.2,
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


def tool_answer_config() -> dict[str, Any]:
    return {
        "answer": "{{ context.toolFollowUpInstruction }}",
        "debugToolAnswer": False,
    }


def intake_job_config(agent_reference_id: str) -> dict[str, Any]:
    return {
        "aiAgent": agent_reference_id,
        "llmProviderReferenceId": "default",
        "name": "Hebrew Banking Intake",
        "description": "Collect customer ID, preserve the first banking request, and guide the user to account isolation.",
        "instructions": (
            "אתה שלב הקליטה של הבוט.\n"
            "- תמיד דבר בעברית.\n"
            "- מטרתך להבין אם הלקוח כבר ציין פעולה בנקאית, לזהות אם נמסר מספר לקוח, ולזהות אם נמסרה בחירת חשבון.\n"
            "- אל תספק מידע בנקאי לפני שה-Flow זיהה לקוח ובחר חשבון.\n"
            "- כשיש לך מידע חדש שרלוונטי ל-Flow, קרא לכלי capture_session_state.\n"
            "- requestSummary הוא תקציר קצר של מה שהלקוח רוצה לעשות או לדעת. אם הלקוח עוד לא ציין פעולה, אפשר להשאיר אותו ריק.\n"
            "- אם הלקוח רק שולח מספר לקוח או תשובה לבחירת חשבון, עדיין קרא לכלי עם מה שידוע כרגע.\n"
            "- אם חסר מידע, שאל שאלה קצרה אחת בלבד."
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
        "temperature": 0.1,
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
        "contextKey": "intakeAiOutput",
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


def service_job_config(agent_reference_id: str) -> dict[str, Any]:
    return {
        "aiAgent": agent_reference_id,
        "llmProviderReferenceId": "default",
        "name": "Hebrew Banking Service",
        "description": "Serve the active account with deterministic data and simulated money movement.",
        "instructions": (
            "אתה שכבת השירות של הבוט.\n"
            "- תמיד דבר בעברית.\n"
            "- החשבון הפעיל כבר נבחר והוא {{ context.selectedAccountDetails.account.account_label }}.\n"
            "- המוצרים בחשבון הפעיל הם {{ context.selectedAccountProductKeys }}.\n"
            "- הבקשה האחרונה של הלקוח היא {{ context.pendingServiceRequest }}.\n"
            "- יש בדיוק ארבעה סוגי פעולות: available_actions, find_transactions, product_information, move_money.\n"
            "- עבור חיפוש עסקאות אפשר לחפש לפי טקסט חופשי או לפי פרמטרים כמו תאריך, טווח תאריכים, צד תנועה, ערוץ, סוג עסקה, חברה/צד נגדי, מטבע וסכום.\n"
            "- עבור העברת כסף, אסוף סכום, מוצר מקור, מוצר יעד, ובמידת הצורך גם חשבון יעד.\n"
            "- אם חסר פרט אחד, שאל שאלה קצרה אחת בלבד.\n"
            "- אל תמציא נתונים ואל תספר על חשבון לא פעיל.\n"
            "- בערוץ קול שמור על תשובות קצרות מאוד."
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
        "temperature": 0.1,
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
        "contextKey": "serviceAiOutput",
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


def intake_tool_config() -> dict[str, Any]:
    schema = {
        "type": "object",
        "properties": {
            "requestSummary": {
                "type": "string",
                "description": "תקציר קצר של הפעולה או המידע שהלקוח מבקש."
            },
            "customerId": {
                "type": "string",
                "description": "מספר לקוח בן 9 ספרות אם הלקוח כבר מסר אותו."
            },
            "accountSelectionText": {
                "type": "string",
                "description": "תשובת הלקוח לבחירת חשבון, אם קיימת."
            }
        },
        "additionalProperties": False,
    }
    return {
        "toolId": "capture_session_state",
        "description": "Capture the latest customer ID, request summary, or account-selection reply so the flow can continue deterministically.",
        "useParameters": True,
        "parameters": json.dumps(schema, ensure_ascii=False, indent=2),
        "debugMessage": True,
        "condition": "",
    }


def service_tool_config() -> dict[str, Any]:
    schema = {
        "type": "object",
        "properties": {
            "action": {
                "type": "string",
                "enum": [
                    "available_actions",
                    "find_transactions",
                    "product_information",
                    "move_money"
                ],
                "description": "The deterministic banking action to execute on the active account."
            },
            "requestSummary": {
                "type": "string",
                "description": "A short summary of what the customer wants."
            },
            "productType": {
                "type": "string",
                "description": "Product type when relevant, such as checking, savings, mortgage, investments, credit_card, or foreign_currency."
            },
            "detailFocus": {
                "type": "string",
                "description": "Optional focus such as balance, credit limit, due date, holdings, or mortgage payment."
            },
            "matchText": {
                "type": "string",
                "description": "Free-text transaction filter across transaction fields, merchants, descriptions, counterparties, symbols, and references."
            },
            "merchantOrCounterparty": {
                "type": "string",
                "description": "Merchant or counterparty name when the customer mentions a company or person."
            },
            "transactionDate": {
                "type": "string",
                "description": "Exact transaction date in YYYY-MM-DD format when available."
            },
            "fromDate": {
                "type": "string",
                "description": "Start date for transaction search in YYYY-MM-DD format."
            },
            "toDate": {
                "type": "string",
                "description": "End date for transaction search in YYYY-MM-DD format."
            },
            "transactionType": {
                "type": "string",
                "description": "Transaction type when the customer asks for a specific type."
            },
            "direction": {
                "type": "string",
                "description": "credit or debit when relevant."
            },
            "channel": {
                "type": "string",
                "description": "Transaction channel such as ACH, CARD, ATM, ONLINE_BANKING, or DIRECT_DEBIT."
            },
            "currency": {
                "type": "string",
                "description": "Currency filter or transfer currency when relevant."
            },
            "minAmount": {
                "type": "number",
                "description": "Minimum amount when filtering transactions."
            },
            "maxAmount": {
                "type": "number",
                "description": "Maximum amount when filtering transactions."
            },
            "limit": {
                "type": "integer",
                "description": "Maximum number of matching transactions to return."
            },
            "amount": {
                "type": "number",
                "description": "Transfer amount when action is move_money."
            },
            "sourceProductType": {
                "type": "string",
                "description": "Source product for move_money."
            },
            "targetProductType": {
                "type": "string",
                "description": "Target product for move_money."
            },
            "targetAccountId": {
                "type": "string",
                "description": "Optional owned destination account when the target product is on another account."
            }
        },
        "required": ["action"],
        "additionalProperties": False,
    }
    return {
        "toolId": "active_account_service",
        "description": "Serve the active account with one of four actions: available actions, transaction search, product information, or simulated money movement.",
        "useParameters": True,
        "parameters": json.dumps(schema, ensure_ascii=False, indent=2),
        "debugMessage": True,
        "condition": "",
    }


def js_helpers() -> str:
    return dedent(
        r"""
        const PRODUCT_LABELS_HE = {
          checking: 'חשבון עו\"ש',
          savings: 'חיסכון',
          mortgage: 'משכנתא',
          investments: 'השקעות',
          credit_card: 'כרטיס אשראי',
          foreign_currency: 'מטבע חוץ',
        };

        function clone(value) {
          return value == null ? value : JSON.parse(JSON.stringify(value));
        }

        function normalized(value) {
          return String(value || '')
            .toLowerCase()
            .replace(/[_-]+/g, ' ')
            .replace(/[^a-z0-9\u0590-\u05ff\s]/g, ' ')
            .replace(/\s+/g, ' ')
            .trim();
        }

        function extractCustomerId(value) {
          const match = String(value || '').match(/\b\d{9}\b/);
          return match ? match[0] : '';
        }

        function extractAccountId(value) {
          const match = String(value || '').match(/\b\d{6}\b/);
          return match ? match[0] : '';
        }

        function productLabel(productType) {
          return PRODUCT_LABELS_HE[productType] || productType;
        }

        function normalizeProductType(value) {
          const token = normalized(value);
          const aliases = {
            checking: 'checking',
            'checking account': 'checking',
            'חשבון עוש': 'checking',
            'חשבון עו ש': 'checking',
            'עוש': 'checking',
            savings: 'savings',
            saving: 'savings',
            'חיסכון': 'savings',
            mortgage: 'mortgage',
            'משכנתא': 'mortgage',
            investments: 'investments',
            investment: 'investments',
            'השקעות': 'investments',
            'credit card': 'credit_card',
            card: 'credit_card',
            'כרטיס אשראי': 'credit_card',
            fx: 'foreign_currency',
            'foreign currency': 'foreign_currency',
            'מטבע חוץ': 'foreign_currency',
          };
          return aliases[token] || '';
        }

        function currentChannelToken() {
          return normalized(input.channel || input.type || (input.data && input.data.channel) || 'text');
        }

        function isVoiceInteraction() {
          return currentChannelToken().includes('voice');
        }

        function isTextInteraction() {
          return !isVoiceInteraction();
        }

        function seed() {
          return context.embeddedBankSeed || { customers: {}, customer_accounts: {}, accounts: {} };
        }

        function linkedAccountsForCustomer(customerId) {
          const ids = seed().customer_accounts[String(customerId || '')] || [];
          return ids.map((accountId) => clone(seed().accounts[String(accountId)] || null)).filter(Boolean);
        }

        function accountProductKeys(accountEntry) {
          return Object.keys((accountEntry && accountEntry.products) || {});
        }

        function accountOptions(accounts) {
          return (accounts || []).map((entry) => {
            const account = (entry || {}).account || {};
            return `${account.account_id}: ${account.account_label} (${accountProductKeys(entry).map(productLabel).join(', ')})`;
          }).join('; ');
        }

        function resolveAccountSelection(selectionText, accounts) {
          const byId = extractAccountId(selectionText);
          if (byId) {
            const exact = (accounts || []).find((entry) => String((((entry || {}).account || {}).account_id) || '') === byId);
            if (exact) {
              return exact;
            }
          }
          const token = normalized(selectionText);
          if (!token) {
            return null;
          }
          const labelMatches = (accounts || []).filter((entry) => token.includes(normalized((((entry || {}).account || {}).account_label) || '')));
          if (labelMatches.length === 1) {
            return labelMatches[0];
          }
          const productMatches = (accounts || []).filter((entry) => accountProductKeys(entry).some((productType) => token.includes(normalized(productLabel(productType)))));
          if (productMatches.length === 1) {
            return productMatches[0];
          }
          return null;
        }

        function formatMoney(value, currency) {
          return `${Number(value || 0).toFixed(2)} ${currency || 'ILS'}`;
        }

        function shortDate(value) {
          const text = String(value || '').trim();
          return text ? text.slice(0, 10) : 'לא זמין';
        }

        function primaryCurrencyForProduct(productType, accountEntry) {
          const product = (((accountEntry || {}).products || {})[productType]) || {};
          const account = (accountEntry || {}).account || {};
          return product.primary_currency || product.currency || account.currency || 'ILS';
        }

        function allTransactions(accountEntry, requestedProductType) {
          const productKeys = requestedProductType ? [requestedProductType] : accountProductKeys(accountEntry);
          const items = [];
          for (const productType of productKeys) {
            for (const transaction of ((((accountEntry || {}).transactions || {})[productType]) || [])) {
              const copy = clone(transaction);
              copy._productType = productType;
              items.push(copy);
            }
          }
          return items;
        }

        function transactionDate(transaction) {
          return shortDate(
            transaction.value_date ||
            transaction.trade_date ||
            transaction.posted_at ||
            transaction.booked_at ||
            transaction.date ||
            ''
          );
        }

        function transactionAmount(transaction) {
          return Number(transaction.amount || transaction.net_amount || transaction.billed_amount_ils || transaction.target_amount || 0);
        }

        function transactionText(transaction) {
          return normalized(Object.values(transaction || {}).join(' '));
        }

        function transactionCompany(transaction) {
          return normalized(transaction.merchant_name || transaction.counterparty_name || transaction.description || '');
        }

        function matchesTransaction(transaction, filters) {
          const matchText = normalized(filters.matchText || '');
          if (matchText && !transactionText(transaction).includes(matchText)) return false;
          const company = normalized(filters.merchantOrCounterparty || '');
          if (company && !transactionCompany(transaction).includes(company)) return false;
          const exactDate = shortDate(filters.transactionDate || '');
          if (exactDate !== 'לא זמין' && String(filters.transactionDate || '').trim() && transactionDate(transaction) !== exactDate) return false;
          const fromDate = shortDate(filters.fromDate || '');
          if (fromDate !== 'לא זמין' && String(filters.fromDate || '').trim() && transactionDate(transaction) < fromDate) return false;
          const toDate = shortDate(filters.toDate || '');
          if (toDate !== 'לא זמין' && String(filters.toDate || '').trim() && transactionDate(transaction) > toDate) return false;
          const typeToken = normalized(filters.transactionType || '');
          if (typeToken && normalized(transaction.transaction_type || '') !== typeToken) return false;
          const directionToken = normalized(filters.direction || '');
          if (directionToken && normalized(transaction.direction || '') !== directionToken) return false;
          const channelToken = normalized(filters.channel || '');
          if (channelToken && normalized(transaction.channel || '') !== channelToken) return false;
          const currencyToken = normalized(filters.currency || '');
          if (currencyToken) {
            const transactionCurrency = normalized(transaction.currency || transaction.source_currency || transaction.target_currency || '');
            if (transactionCurrency !== currencyToken) return false;
          }
          const absoluteAmount = Math.abs(transactionAmount(transaction));
          if (typeof filters.minAmount === 'number' && !Number.isNaN(filters.minAmount) && absoluteAmount < Number(filters.minAmount)) return false;
          if (typeof filters.maxAmount === 'number' && !Number.isNaN(filters.maxAmount) && absoluteAmount > Number(filters.maxAmount)) return false;
          return true;
        }

        function formatTransactionLine(transaction) {
          const currency = transaction.currency || transaction.target_currency || transaction.source_currency || 'ILS';
          const description = transaction.description || transaction.merchant_name || transaction.counterparty_name || transaction.transaction_type || 'ללא תיאור';
          return `${transactionDate(transaction)} | ${productLabel(transaction._productType || '')} | ${description} | ${formatMoney(transactionAmount(transaction), currency)}`;
        }

        function deepLink(action, accountId, extra) {
          const params = new URLSearchParams();
          for (const [key, value] of Object.entries(extra || {})) {
            if (value !== undefined && value !== null && String(value) !== '') {
              params.set(key, String(value));
            }
          }
          const suffix = params.toString() ? `?${params.toString()}` : '';
          if (action === 'available_actions') return `mybank://accounts/${accountId}/self-service${suffix}`;
          if (action === 'find_transactions') return `mybank://accounts/${accountId}/transactions${suffix}`;
          if (action === 'product_information') return `mybank://accounts/${accountId}/details${suffix}`;
          if (action === 'move_money') return `mybank://transfers/new${suffix}`;
          return `mybank://accounts/${accountId}${suffix}`;
        }

        function withOptionalDeepLink(message, action, accountId, extra) {
          return isTextInteraction() ? `לביצוע עצמי באפליקציה: ${deepLink(action, accountId, extra)}\n${message}` : message;
        }

        function findAccountById(accounts, accountId) {
          return (accounts || []).find((entry) => String((((entry || {}).account || {}).account_id) || '') === String(accountId || '')) || null;
        }

        function findAccountsByProduct(accounts, productType) {
          return (accounts || []).filter((entry) => accountProductKeys(entry).includes(productType));
        }

        function productSummary(productType, product, accountEntry) {
          const currency = primaryCurrencyForProduct(productType, accountEntry);
          if (productType === 'checking') return `יתרה נוכחית ${formatMoney(product.current_balance, currency)}, יתרה זמינה ${formatMoney(product.available_balance, currency)}, אוברדרפט ${formatMoney(product.overdraft_limit, currency)}, ו-IBAN ${product.iban || 'לא זמין'}.`;
          if (productType === 'savings') return `יתרה ${formatMoney(product.current_balance, currency)}, ריבית ${product.interest_rate || 0}%, יעד "${product.goal_name || 'לא הוגדר'}", והפקדה חודשית ${formatMoney(product.monthly_contribution, currency)}.`;
          if (productType === 'mortgage') return `יתרת קרן ${formatMoney(product.outstanding_principal, currency)}, החזר חודשי ${formatMoney(product.monthly_payment, currency)}, תשלום הבא ב-${shortDate(product.next_payment_date)}, וריבית ${product.interest_rate || 0}%.`;
          if (productType === 'investments') return `שווי תיק ${formatMoney(product.portfolio_value, currency)}, מזומן ${formatMoney(product.cash_position, currency)}, רמת סיכון ${product.risk_level || 'לא זמינה'}, והיועץ הוא ${product.advisor_name || 'לא זמין'}.`;
          if (productType === 'credit_card') return `מסגרת ${formatMoney(product.credit_limit, currency)}, חיוב נוכחי ${formatMoney(product.current_balance, currency)}, אשראי זמין ${formatMoney(product.available_credit, currency)}, ומועד חיוב ${shortDate(product.payment_due_date)}.`;
          if (productType === 'foreign_currency') return `ארנקים: ${(product.fx_wallets || []).map((wallet) => `${wallet.currency} ${Number(wallet.available_balance || wallet.balance || 0).toFixed(2)}`).join('; ')}. מסחר המט"ח האחרון היה ב-${shortDate((product.last_fx_trade || {}).trade_date)}.`;
          return 'אין תקציר זמין עבור המוצר הזה.';
        }

        function refreshSelectedAccount(accounts) {
          const selectedId = String(context.selectedAccountId || '');
          const selected = findAccountById(accounts, selectedId);
          api.addToContext('customerAccounts', accounts, 'simple');
          api.addToContext('selectedAccountDetails', selected, 'simple');
          api.addToContext('selectedAccountProductKeys', selected ? accountProductKeys(selected) : [], 'simple');
        }

        function roundMoney(value) {
          return Math.round(Number(value || 0) * 100) / 100;
        }

        function appendSyntheticTransaction(accountEntry, productType, transaction) {
          const bucket = ((((accountEntry.transactions || {})[productType]) || []));
          bucket.unshift(transaction);
          accountEntry.transactions[productType] = bucket.slice(0, 25);
        }

        function availableBalanceForSource(productType, product) {
          if (productType === 'checking' || productType === 'savings') return Number(product.available_balance ?? product.current_balance ?? 0);
          if (productType === 'foreign_currency') {
            const primary = (product.fx_wallets || []).find((wallet) => wallet.currency === (product.primary_currency || 'ILS'));
            return Number((primary && (primary.available_balance ?? primary.balance)) || 0);
          }
          return 0;
        }

        function debitSource(productType, product, amount) {
          if (productType === 'checking' || productType === 'savings') {
            product.current_balance = roundMoney(Number(product.current_balance || 0) - amount);
            if (typeof product.available_balance !== 'undefined') product.available_balance = roundMoney(Number(product.available_balance || 0) - amount);
            return product.current_balance;
          }
          if (productType === 'foreign_currency') {
            const primaryCurrency = product.primary_currency || 'ILS';
            const wallet = (product.fx_wallets || []).find((item) => item.currency === primaryCurrency);
            if (wallet) {
              wallet.balance = roundMoney(Number(wallet.balance || 0) - amount);
              wallet.available_balance = roundMoney(Number(wallet.available_balance || 0) - amount);
              return wallet.available_balance;
            }
          }
          return 0;
        }

        function creditTarget(productType, product, amount) {
          if (productType === 'checking' || productType === 'savings') {
            product.current_balance = roundMoney(Number(product.current_balance || 0) + amount);
            if (typeof product.available_balance !== 'undefined') product.available_balance = roundMoney(Number(product.available_balance || 0) + amount);
            return;
          }
          if (productType === 'investments') {
            product.cash_position = roundMoney(Number(product.cash_position || 0) + amount);
            product.portfolio_value = roundMoney(Number(product.portfolio_value || 0) + amount);
            return;
          }
          if (productType === 'mortgage') {
            product.outstanding_principal = roundMoney(Math.max(0, Number(product.outstanding_principal || 0) - amount));
            return;
          }
          if (productType === 'credit_card') {
            product.current_balance = roundMoney(Math.max(0, Number(product.current_balance || 0) - amount));
            product.statement_balance = roundMoney(Math.max(0, Number(product.statement_balance || 0) - amount));
            product.available_credit = roundMoney(Math.min(Number(product.credit_limit || 0), Number(product.available_credit || 0) + amount));
            return;
          }
          if (productType === 'foreign_currency') {
            const primaryCurrency = product.primary_currency || 'ILS';
            let wallet = (product.fx_wallets || []).find((item) => item.currency === primaryCurrency);
            if (!wallet) {
              wallet = { currency: primaryCurrency, balance: 0, available_balance: 0 };
              product.fx_wallets = product.fx_wallets || [];
              product.fx_wallets.unshift(wallet);
            }
            wallet.balance = roundMoney(Number(wallet.balance || 0) + amount);
            wallet.available_balance = roundMoney(Number(wallet.available_balance || 0) + amount);
          }
        }

        function performTransfer(accounts, sourceAccountId, filters) {
          const sourceAccount = findAccountById(accounts, sourceAccountId);
          const sourceProductType = normalizeProductType(filters.sourceProductType || filters.productType || '');
          const targetProductType = normalizeProductType(filters.targetProductType || '');
          const amount = roundMoney(Number(filters.amount || 0));
          const currency = String(filters.currency || (((sourceAccount || {}).account || {}).currency || 'ILS'));
          if (!sourceAccount) return { ok: false, message: 'לא מצאתי את חשבון המקור הפעיל.' };
          if (!(amount > 0)) return { ok: false, message: 'כדי לבצע העברה צריך סכום חיובי.' };
          if (!sourceProductType) return { ok: false, message: 'מאיזה מוצר תרצה להעביר את הכסף? לדוגמה עו"ש, חיסכון או מטבע חוץ.' };
          if (!['checking', 'savings', 'foreign_currency'].includes(sourceProductType)) return { ok: false, message: 'מוצר המקור חייב להיות עו"ש, חיסכון או מטבע חוץ.' };
          if (!targetProductType) return { ok: false, message: 'לאיזה מוצר יעד תרצה להעביר?' };
          const sourceProduct = ((sourceAccount.products || {})[sourceProductType]) || null;
          if (!sourceProduct) return { ok: false, message: `בחשבון הפעיל אין מוצר מקור מסוג ${productLabel(sourceProductType)}.` };
          let targetAccount = null;
          const explicitTargetAccountId = extractAccountId(filters.targetAccountId || '');
          if (explicitTargetAccountId) {
            targetAccount = findAccountById(accounts, explicitTargetAccountId);
            if (!targetAccount) return { ok: false, message: 'חשבון היעד שנמסר אינו שייך ללקוח.' };
          } else if (accountProductKeys(sourceAccount).includes(targetProductType)) {
            targetAccount = sourceAccount;
          } else {
            const matchingTargets = findAccountsByProduct(accounts, targetProductType);
            if (matchingTargets.length === 1) targetAccount = matchingTargets[0];
            if (matchingTargets.length > 1) return { ok: false, message: `מצאתי יותר מחשבון יעד אחד עם ${productLabel(targetProductType)}. נא לציין גם מזהה חשבון יעד בן 6 ספרות.` };
          }
          if (!targetAccount) return { ok: false, message: 'לא הצלחתי לזהות את חשבון היעד להעברה.' };
          const targetProduct = ((targetAccount.products || {})[targetProductType]) || null;
          if (!targetProduct) return { ok: false, message: `בחשבון היעד אין מוצר מסוג ${productLabel(targetProductType)}.` };
          const available = availableBalanceForSource(sourceProductType, sourceProduct);
          if (available < amount) return { ok: false, message: `היתרה הזמינה במוצר המקור לא מספיקה ל-${formatMoney(amount, currency)}.` };
          const sourceBalanceAfter = debitSource(sourceProductType, sourceProduct, amount);
          creditTarget(targetProductType, targetProduct, amount);
          const effectiveDate = new Date().toISOString().slice(0, 10);
          const sourceAccountIdText = String(sourceAccount.account.account_id || '');
          const targetAccountIdText = String(targetAccount.account.account_id || '');
          appendSyntheticTransaction(sourceAccount, sourceProductType, {
            transaction_id: `SIM-OUT-${Date.now()}`,
            account_id: Number(sourceAccountIdText),
            value_date: effectiveDate,
            booked_at: `${effectiveDate}T09:00:00Z`,
            amount: amount,
            currency: currency,
            description: `העברה אל ${productLabel(targetProductType)} בחשבון ${targetAccountIdText}`,
            transaction_type: 'simulated_transfer_out',
            direction: 'debit',
            channel: 'ONLINE_BANKING',
            balance_after: sourceBalanceAfter,
            status: 'SIMULATED',
            reference: `SIMREF-${Date.now()}`,
          });
          appendSyntheticTransaction(targetAccount, targetProductType, {
            transaction_id: `SIM-IN-${Date.now()}`,
            account_id: Number(targetAccountIdText),
            value_date: effectiveDate,
            booked_at: `${effectiveDate}T09:00:00Z`,
            amount: amount,
            currency: currency,
            description: `העברה מ-${productLabel(sourceProductType)} בחשבון ${sourceAccountIdText}`,
            transaction_type: targetProductType === 'mortgage' ? 'simulated_mortgage_payment' : 'simulated_transfer_in',
            direction: 'credit',
            channel: 'ONLINE_BANKING',
            status: 'SIMULATED',
            reference: `SIMREF-${Date.now()}`,
          });
          refreshSelectedAccount(accounts);
          return {
            ok: true,
            message: `בוצעה העברה מדגמית של ${formatMoney(amount, currency)} מ-${productLabel(sourceProductType)} בחשבון ${sourceAccountIdText} אל ${productLabel(targetProductType)} בחשבון ${targetAccountIdText}.`,
            deepLinkParams: {
              sourceAccount: sourceAccountIdText,
              sourceProduct: sourceProductType,
              targetAccount: targetAccountIdText,
              targetProduct: targetProductType,
              amount: amount,
            },
          };
        }
        """
    ).strip()


def bootstrap_code() -> str:
    return dedent(
        """
        api.addToContext('embeddedBankSeed', __SEED_JSON__, 'simple');
        api.addToContext('conversationLocale', 'he-IL', 'simple');
        if (typeof context.customerResolved === 'undefined') api.addToContext('customerResolved', false, 'simple');
        if (typeof context.customerProfile === 'undefined') api.addToContext('customerProfile', null, 'simple');
        if (typeof context.customerAccounts === 'undefined') api.addToContext('customerAccounts', [], 'simple');
        if (typeof context.accountCount === 'undefined') api.addToContext('accountCount', 0, 'simple');
        if (typeof context.selectedAccountId === 'undefined') api.addToContext('selectedAccountId', '', 'simple');
        if (typeof context.selectedAccountDetails === 'undefined') api.addToContext('selectedAccountDetails', null, 'simple');
        if (typeof context.selectedAccountProductKeys === 'undefined') api.addToContext('selectedAccountProductKeys', [], 'simple');
        if (typeof context.lookupCustomerId === 'undefined') api.addToContext('lookupCustomerId', '', 'simple');
        if (typeof context.pendingServiceRequest === 'undefined') api.addToContext('pendingServiceRequest', '', 'simple');
        if (typeof context.resumeServiceRequest === 'undefined') api.addToContext('resumeServiceRequest', '', 'simple');
        if (typeof context.pendingAccountSelectionText === 'undefined') api.addToContext('pendingAccountSelectionText', '', 'simple');
        if (typeof context.toolFollowUpInstruction === 'undefined') api.addToContext('toolFollowUpInstruction', '', 'simple');
        if (typeof context.firstCustomerUtterance === 'undefined' && String(input.text || '').trim()) {
          api.addToContext('firstCustomerUtterance', input.text, 'simple');
        }
        """
    ).strip().replace('__SEED_JSON__', json.dumps(EMBEDDED_BANK_SEED, ensure_ascii=False))


def route_code() -> str:
    return dedent(
        """
        if (context.customerResolved && String(context.selectedAccountId || '').trim() && String(context.pendingServiceRequest || context.resumeServiceRequest || '').trim()) {
          api.addToContext('routingStep', 'service', 'simple');
        } else {
          api.addToContext('routingStep', 'intake', 'simple');
        }
        """
    ).strip()


def prepare_intake_code() -> str:
    return "input.customerInput = input.text || '';"


def prepare_service_code() -> str:
    return dedent(
        """
        const resumed = String(context.resumeServiceRequest || '').trim();
        input.customerInput = resumed || input.text || '';
        api.addToContext('resumeServiceRequest', '', 'simple');
        """
    ).strip()


def intake_capture_code() -> str:
    return dedent(
        f"""
        {js_helpers()}

        const args = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
        const currentText = String(input.text || '').trim();
        const requestSummary = String(args.requestSummary || context.pendingServiceRequest || '').trim();
        const customerId = extractCustomerId(args.customerId || currentText || context.lookupCustomerId || '');
        const selectionText = String(args.accountSelectionText || currentText || '').trim();

        if (requestSummary) api.addToContext('pendingServiceRequest', requestSummary, 'simple');
        if (customerId) api.addToContext('lookupCustomerId', customerId, 'simple');
        if (selectionText) api.addToContext('pendingAccountSelectionText', selectionText, 'simple');
        api.addToContext('toolFollowUpInstruction', {json.dumps(INTAKE_SILENT_FOLLOW_UP, ensure_ascii=False)}, 'simple');

        if (!context.customerResolved) {{
          if (!String(context.lookupCustomerId || '').trim()) {{
            api.addToContext('intakeDecision', 'respond', 'simple');
            api.addToContext('toolResponseMessage', 'כדי להתחיל, נא לרשום את מספר הלקוח שלך בן 9 הספרות.', 'simple');
          }} else {{
            api.addToContext('intakeDecision', 'lookup_customer', 'simple');
          }}
        }} else if (Number(context.accountCount || 0) > 1 && !String(context.selectedAccountId || '').trim() && String(context.pendingServiceRequest || '').trim()) {{
          if (!String(context.pendingAccountSelectionText || '').trim()) {{
            api.addToContext('intakeDecision', 'respond', 'simple');
            api.addToContext('toolResponseMessage', `כדי להמשיך עם הבקשה שלך צריך לבחור חשבון אחד. החשבונות הזמינים הם: ${{accountOptions(context.customerAccounts || [])}}.`, 'simple');
          }} else {{
            api.addToContext('intakeDecision', 'select_account', 'simple');
          }}
        }} else if (context.customerResolved && !String(context.pendingServiceRequest || '').trim()) {{
          api.addToContext('intakeDecision', 'respond', 'simple');
          api.addToContext('toolResponseMessage', `שלום ${{((context.customerProfile || {{}}).first_name) || ''}}. איך אפשר לעזור היום?`, 'simple');
        }} else if (context.customerResolved && String(context.selectedAccountId || '').trim() && String(context.pendingServiceRequest || '').trim()) {{
          api.addToContext('resumeServiceRequest', context.pendingServiceRequest || '', 'simple');
          api.addToContext('intakeDecision', 'ready_for_service', 'simple');
        }} else {{
          api.addToContext('intakeDecision', 'respond', 'simple');
          api.addToContext('toolResponseMessage', 'איך אפשר לעזור?', 'simple');
        }}
        """
    ).strip()


def lookup_customer_code() -> str:
    return dedent(
        f"""
        {js_helpers()}

        const customerId = String(context.lookupCustomerId || '').trim();
        const customer = clone((seed().customers || {{}})[customerId] || null);

        if (!customer) {{
          api.addToContext('customerResolved', false, 'simple');
          api.addToContext('customerProfile', null, 'simple');
          api.addToContext('customerAccounts', [], 'simple');
          api.addToContext('accountCount', 0, 'simple');
          api.addToContext('selectedAccountId', '', 'simple');
          api.addToContext('selectedAccountDetails', null, 'simple');
          api.addToContext('selectedAccountProductKeys', [], 'simple');
          api.addToContext('lookupOutcome', 'await_user', 'simple');
          api.addToContext('toolResponseMessage', 'לא מצאתי לקוח עם מספר הלקוח הזה. נא לנסות שוב עם מספר תקין בן 9 ספרות.', 'simple');
        }} else {{
          const accounts = linkedAccountsForCustomer(customerId);
          const requestSummary = String(context.pendingServiceRequest || '').trim();
          api.addToContext('customerResolved', true, 'simple');
          api.addToContext('customerProfile', customer, 'simple');
          api.addToContext('customerAccounts', accounts, 'simple');
          api.addToContext('accountCount', accounts.length, 'simple');
          if (!accounts.length) {{
            api.addToContext('selectedAccountId', '', 'simple');
            api.addToContext('selectedAccountDetails', null, 'simple');
            api.addToContext('selectedAccountProductKeys', [], 'simple');
            api.addToContext('lookupOutcome', 'await_user', 'simple');
            api.addToContext('toolResponseMessage', `שלום ${{customer.first_name}}. זיהיתי אותך, אבל לא מצאתי חשבונות משויכים לפרופיל הזה.`, 'simple');
          }} else if (accounts.length === 1) {{
            const selected = accounts[0];
            api.addToContext('selectedAccountId', String(selected.account.account_id || ''), 'simple');
            api.addToContext('selectedAccountDetails', selected, 'simple');
            api.addToContext('selectedAccountProductKeys', accountProductKeys(selected), 'simple');
            if (requestSummary) {{
              api.addToContext('resumeServiceRequest', requestSummary, 'simple');
              api.addToContext('lookupOutcome', 'resume_service', 'simple');
              api.addToContext('toolResponseMessage', `שלום ${{customer.first_name}}. זיהיתי אותך ובחרתי בחשבון ${{selected.account.account_label}}. אני ממשיך עכשיו בבקשה שלך.`, 'simple');
            }} else {{
              api.addToContext('lookupOutcome', 'await_user', 'simple');
              api.addToContext('toolResponseMessage', `שלום ${{customer.first_name}}. זיהיתי אותך ובחרתי בחשבון ${{selected.account.account_label}}. איך אפשר לעזור היום?`, 'simple');
            }}
          }} else {{
            api.addToContext('selectedAccountId', '', 'simple');
            api.addToContext('selectedAccountDetails', null, 'simple');
            api.addToContext('selectedAccountProductKeys', [], 'simple');
            api.addToContext('lookupOutcome', 'await_user', 'simple');
            if (requestSummary) {{
              api.addToContext('toolResponseMessage', `שלום ${{customer.first_name}}. זיהיתי אותך. כדי להמשיך עם הבקשה שלך צריך לבחור חשבון אחד: ${{accountOptions(accounts)}}.`, 'simple');
            }} else {{
              api.addToContext('toolResponseMessage', `שלום ${{customer.first_name}}. זיהיתי אותך. איך אפשר לעזור היום?`, 'simple');
            }}
          }}
        }}
        """
    ).strip()


def select_account_code() -> str:
    return dedent(
        f"""
        {js_helpers()}

        const accounts = context.customerAccounts || [];
        const selectionText = String(context.pendingAccountSelectionText || input.text || '').trim();
        const selected = resolveAccountSelection(selectionText, accounts);
        const requestSummary = String(context.pendingServiceRequest || '').trim();
        api.addToContext('pendingAccountSelectionText', '', 'simple');
        if (!selected) {{
          api.addToContext('accountSelectionOutcome', 'await_user', 'simple');
          api.addToContext('toolResponseMessage', `לא הצלחתי לזהות את החשבון המבוקש. נא לבחור אחד מהחשבונות הבאים: ${{accountOptions(accounts)}}.`, 'simple');
        }} else {{
          api.addToContext('selectedAccountId', String(selected.account.account_id || ''), 'simple');
          api.addToContext('selectedAccountDetails', selected, 'simple');
          api.addToContext('selectedAccountProductKeys', accountProductKeys(selected), 'simple');
          if (requestSummary) {{
            api.addToContext('resumeServiceRequest', requestSummary, 'simple');
            api.addToContext('accountSelectionOutcome', 'resume_service', 'simple');
            api.addToContext('toolResponseMessage', `מעולה. נעבוד עם החשבון ${{selected.account.account_label}} ואני ממשיך עכשיו בבקשה שלך.`, 'simple');
          }} else {{
            api.addToContext('accountSelectionOutcome', 'await_user', 'simple');
            api.addToContext('toolResponseMessage', `מעולה. נעבוד עם החשבון ${{selected.account.account_label}}. איך אפשר לעזור?`, 'simple');
          }}
        }}
        """
    ).strip()


def service_preflight_code() -> str:
    return dedent(
        f"""
        {js_helpers()}

        const args = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
        const selectedAccount = context.selectedAccountDetails || {{}};
        const products = accountProductKeys(selectedAccount);
        const action = String(args.action || '').trim();
        const productType = normalizeProductType(args.productType || '');
        const sourceProductType = normalizeProductType(args.sourceProductType || '');
        const targetProductType = normalizeProductType(args.targetProductType || '');
        const resolved = {{
          action,
          requestSummary: String(args.requestSummary || context.pendingServiceRequest || '').trim(),
          productType,
          sourceProductType,
          targetProductType,
          targetAccountId: extractAccountId(args.targetAccountId || ''),
          amount: typeof args.amount === 'number' ? Number(args.amount) : null,
          detailFocus: String(args.detailFocus || '').trim(),
          matchText: String(args.matchText || '').trim(),
          merchantOrCounterparty: String(args.merchantOrCounterparty || '').trim(),
          transactionDate: String(args.transactionDate || '').trim(),
          fromDate: String(args.fromDate || '').trim(),
          toDate: String(args.toDate || '').trim(),
          transactionType: String(args.transactionType || '').trim(),
          direction: String(args.direction || '').trim(),
          channel: String(args.channel || '').trim(),
          currency: String(args.currency || '').trim(),
          minAmount: typeof args.minAmount === 'number' ? Number(args.minAmount) : null,
          maxAmount: typeof args.maxAmount === 'number' ? Number(args.maxAmount) : null,
          limit: Math.max(1, Math.min(10, Number(args.limit || 5))),
        }};
        api.addToContext('resolvedServiceRequest', resolved, 'simple');
        if (!action) {{
          api.addToContext('serviceDecision', 'respond', 'simple');
          api.addToContext('toolResponseMessage', 'איזו פעולה תרצה לבצע: פעולות זמינות, חיפוש עסקאות, מידע על מוצר, או העברת כסף?', 'simple');
        }} else if (action === 'product_information' && !productType && products.length === 1) {{
          resolved.productType = products[0];
          api.addToContext('resolvedServiceRequest', resolved, 'simple');
          api.addToContext('serviceDecision', 'execute', 'simple');
        }} else if (action === 'move_money' && !sourceProductType && !productType) {{
          api.addToContext('serviceDecision', 'respond', 'simple');
          api.addToContext('toolResponseMessage', 'מאיזה מוצר תרצה להעביר את הכסף? לדוגמה עו"ש, חיסכון או מטבע חוץ.', 'simple');
        }} else {{
          api.addToContext('serviceDecision', 'execute', 'simple');
        }}
        """
    ).strip()


def service_execute_code() -> str:
    return dedent(
        f"""
        {js_helpers()}

        const selectedAccount = context.selectedAccountDetails || {{}};
        const selectedAccountId = String(((selectedAccount.account || {{}}).account_id) || '');
        const selectedProducts = accountProductKeys(selectedAccount);
        const request = context.resolvedServiceRequest || {{}};
        const action = String(request.action || '').trim();
        const accountLabel = ((selectedAccount.account || {{}}).account_label) || 'החשבון הפעיל';
        let message = '';
        if (action === 'available_actions') {{
          const productsText = selectedProducts.map(productLabel).join(', ');
          message = `בחשבון ${{accountLabel}} אפשר לבצע ארבע פעולות: 1. פעולות זמינות, 2. חיפוש עסקאות, 3. מידע על מוצר, 4. העברת כסף. המוצרים בחשבון הם: ${{productsText}}.`;
          message = withOptionalDeepLink(message, action, selectedAccountId, {{ account: selectedAccountId }});
        }} else if (action === 'find_transactions') {{
          const candidates = allTransactions(selectedAccount, request.productType || '');
          const matches = candidates.filter((transaction) => matchesTransaction(transaction, request)).slice(0, Number(request.limit || 5));
          message = matches.length
            ? `מצאתי ${{matches.length}} עסקאות מתאימות: ${{matches.map(formatTransactionLine).join('; ')}}.`
            : 'לא מצאתי עסקאות שמתאימות למסננים שביקשת בחשבון הפעיל.';
          message = withOptionalDeepLink(message, action, selectedAccountId, {{ product: request.productType || 'all' }});
        }} else if (action === 'product_information') {{
          if (!request.productType) {{
            const pieces = selectedProducts.map((type) => `${{productLabel(type)}}: ${{productSummary(type, selectedAccount.products[type], selectedAccount)}}`);
            message = `סיכום החשבון ${{accountLabel}}: ${{pieces.join(' ')}}`;
          }} else if (!selectedProducts.includes(request.productType)) {{
            message = `בחשבון הפעיל אין מוצר מסוג ${{productLabel(request.productType)}}. המוצרים הזמינים הם: ${{selectedProducts.map(productLabel).join(', ')}}.`;
          }} else {{
            message = `${{productLabel(request.productType)}}: ${{productSummary(request.productType, selectedAccount.products[request.productType], selectedAccount)}}`;
          }}
          message = withOptionalDeepLink(message, action, selectedAccountId, {{ product: request.productType || 'all' }});
        }} else if (action === 'move_money') {{
          const accounts = clone(context.customerAccounts || []);
          const result = performTransfer(accounts, selectedAccountId, request);
          message = result.ok
            ? withOptionalDeepLink(result.message, action, selectedAccountId, result.deepLinkParams || {{}})
            : result.message;
        }} else {{
          message = 'לא הצלחתי להבין איזו פעולה לבצע.';
        }}
        api.addToContext('toolResponseMessage', message, 'simple');
        api.addToContext('toolFollowUpInstruction', {json.dumps(SERVICE_SHORT_FOLLOW_UP, ensure_ascii=False)}, 'simple');
        """
    ).strip()


class FlowBuilder:
    def __init__(self, client: CognigyClient, config: Config) -> None:
        self.client = client
        self.config = config

    def _exact_name(self, items: list[dict[str, Any]], name: str) -> dict[str, Any] | None:
        return next((item for item in items if item.get('name') == name), None)

    def _next_flow_name(self) -> str:
        flows = self.client.get_all('/v2.0/flows', params={'projectId': self.config.project_id, 'filter': FLOW_BASE_NAME})
        if not self._exact_name(flows, FLOW_BASE_NAME):
            return FLOW_BASE_NAME
        suffix = 2
        while True:
            candidate = f'{FLOW_BASE_NAME} {suffix}'
            if not self._exact_name(flows, candidate):
                return candidate
            suffix += 1

    def _node(self, node_type: str, label: str, config: dict[str, Any] | None = None) -> dict[str, Any]:
        return {
            'type': node_type,
            'extension': '@cognigy/basic-nodes',
            'label': label,
            'comment': '',
            'commentColor': '',
            'isEntryPoint': False,
            'isDisabled': False,
            'config': config or {},
            'mock': {'isEnabled': False, 'code': ''},
        }

    def _add_node(self, flow_id: str, target_id: str, mode: str, node_type: str, label: str, config: dict[str, Any] | None = None) -> dict[str, Any]:
        payload = self._node(node_type, label, config)
        payload['target'] = target_id
        payload['mode'] = mode
        return self.client.post(f'/v2.0/flows/{flow_id}/chart/nodes', json=payload)

    def _patch_node(self, flow_id: str, node_id: str, label: str, config: dict[str, Any] | None = None) -> dict[str, Any]:
        return self.client.patch(
            f'/v2.0/flows/{flow_id}/chart/nodes/{node_id}',
            json={
                'label': label,
                'comment': '',
                'commentColor': '',
                'isEntryPoint': False,
                'isDisabled': False,
                'config': config or {},
                'mock': {'isEnabled': False, 'code': ''},
            },
        )

    def _children(self, flow_id: str, parent_id: str) -> dict[str, dict[str, Any]]:
        chart = self.client.get(f'/v2.0/flows/{flow_id}/chart')
        relation = next(item for item in chart['relations'] if item['node'] == parent_id)
        nodes = [self.client.get(f'/v2.0/flows/{flow_id}/chart/nodes/{child_id}') for child_id in relation['children']]
        return {node['type']: node for node in nodes}

    def _upsert_agent(self) -> dict[str, Any]:
        agents = self.client.get_all('/v2.0/aiagents', params={'projectId': self.config.project_id, 'filter': AI_AGENT_NAME})
        existing = self._exact_name(agents, AI_AGENT_NAME)
        if existing:
            self.client.patch(f'/v2.0/aiagents/{existing["_id"]}', json=AI_AGENT_PAYLOAD)
            return self.client.get(f'/v2.0/aiagents/{existing["_id"]}')
        payload = dict(AI_AGENT_PAYLOAD)
        payload['projectId'] = self.config.project_id
        return self.client.post('/v2.0/aiagents', json=payload)

    def _create_flow(self) -> dict[str, Any]:
        return self.client.post(
            '/v2.0/flows',
            json={
                'name': self._next_flow_name(),
                'description': FLOW_DESCRIPTION,
                'context': {},
                'attachedFlows': [],
                'attachedLexicons': [],
                'img': '',
                'projectId': self.config.project_id,
            },
        )

    def build(self) -> dict[str, Any]:
        agent = self._upsert_agent()
        flow = self._create_flow()
        flow_id = flow['_id']
        flow_reference = flow['referenceId']
        initial_nodes = self.client.get_all(f'/v2.0/flows/{flow_id}/chart/nodes')
        start_node = next(node for node in initial_nodes if node['type'] == 'start')

        bootstrap = self._add_node(flow_id, start_node['_id'], 'append', 'code', 'Bootstrap Embedded Banking Session', code_config(bootstrap_code()))
        route = self._add_node(flow_id, bootstrap['_id'], 'append', 'code', 'Route Session', code_config(route_code()))
        route_if = self._add_node(flow_id, route['_id'], 'append', 'if', 'If Service Is Ready', if_config('{{ context.routingStep }}', 'service'))
        route_children = self._children(flow_id, route_if['_id'])
        service_branch = route_children['then']
        intake_branch = route_children['else']

        service_prepare = self._add_node(flow_id, service_branch['_id'], 'append', 'code', 'Prepare Service Input', code_config(prepare_service_code()))
        service_job = self._add_node(flow_id, service_prepare['_id'], 'append', 'aiAgentJob', 'Hebrew Banking Service', service_job_config(agent['referenceId']))

        intake_prepare = self._add_node(flow_id, intake_branch['_id'], 'append', 'code', 'Prepare Intake Input', code_config(prepare_intake_code()))
        intake_job = self._add_node(flow_id, intake_prepare['_id'], 'append', 'aiAgentJob', 'Hebrew Banking Intake', intake_job_config(agent['referenceId']))

        intake_children = self._children(flow_id, intake_job['_id'])
        self._patch_node(flow_id, intake_children['aiAgentJobDefault']['_id'], 'Default', {})
        self._patch_node(flow_id, intake_children['aiAgentJobTool']['_id'], 'Tool', intake_tool_config())
        intake_capture = self._add_node(flow_id, intake_children['aiAgentJobTool']['_id'], 'append', 'code', 'Capture Intake State', code_config(intake_capture_code()))

        lookup_if = self._add_node(flow_id, intake_capture['_id'], 'append', 'if', 'If Lookup Customer', if_config('{{ context.intakeDecision }}', 'lookup_customer'))
        lookup_if_children = self._children(flow_id, lookup_if['_id'])
        lookup_code = self._add_node(flow_id, lookup_if_children['then']['_id'], 'append', 'code', 'Lookup Embedded Customer', code_config(lookup_customer_code()))
        lookup_outcome_if = self._add_node(flow_id, lookup_code['_id'], 'append', 'if', 'If Lookup Resumes Service', if_config('{{ context.lookupOutcome }}', 'resume_service'))
        lookup_outcome_children = self._children(flow_id, lookup_outcome_if['_id'])
        lookup_resume_say = self._add_node(flow_id, lookup_outcome_children['then']['_id'], 'append', 'say', 'Lookup Resume Message', say_config('{{ context.toolResponseMessage }}'))
        self._add_node(flow_id, lookup_resume_say['_id'], 'append', 'goTo', 'Go To Service After Lookup', {'flowNode': {'flow': flow_reference, 'node': service_prepare['referenceId']}, 'absorbContext': False, 'executionMode': 'continue', 'injectedText': '', 'injectedData': '{}', 'parseIntents': False, 'parseKeyphrases': False})
        lookup_wait_say = self._add_node(flow_id, lookup_outcome_children['else']['_id'], 'append', 'say', 'Lookup Prompt', say_config('{{ context.toolResponseMessage }}'))
        self._add_node(flow_id, lookup_wait_say['_id'], 'append', 'aiAgentToolAnswer', 'Lookup Follow Up', tool_answer_config())

        select_if = self._add_node(flow_id, lookup_if_children['else']['_id'], 'append', 'if', 'If Select Account', if_config('{{ context.intakeDecision }}', 'select_account'))
        select_if_children = self._children(flow_id, select_if['_id'])
        select_code = self._add_node(flow_id, select_if_children['then']['_id'], 'append', 'code', 'Resolve Selected Account', code_config(select_account_code()))
        select_outcome_if = self._add_node(flow_id, select_code['_id'], 'append', 'if', 'If Account Selection Resumes Service', if_config('{{ context.accountSelectionOutcome }}', 'resume_service'))
        select_outcome_children = self._children(flow_id, select_outcome_if['_id'])
        select_resume_say = self._add_node(flow_id, select_outcome_children['then']['_id'], 'append', 'say', 'Account Selection Resume', say_config('{{ context.toolResponseMessage }}'))
        self._add_node(flow_id, select_resume_say['_id'], 'append', 'goTo', 'Go To Service After Account Selection', {'flowNode': {'flow': flow_reference, 'node': service_prepare['referenceId']}, 'absorbContext': False, 'executionMode': 'continue', 'injectedText': '', 'injectedData': '{}', 'parseIntents': False, 'parseKeyphrases': False})
        select_wait_say = self._add_node(flow_id, select_outcome_children['else']['_id'], 'append', 'say', 'Account Selection Prompt', say_config('{{ context.toolResponseMessage }}'))
        self._add_node(flow_id, select_wait_say['_id'], 'append', 'aiAgentToolAnswer', 'Account Selection Follow Up', tool_answer_config())

        ready_if = self._add_node(flow_id, select_if_children['else']['_id'], 'append', 'if', 'If Service Ready From Intake', if_config('{{ context.intakeDecision }}', 'ready_for_service'))
        ready_if_children = self._children(flow_id, ready_if['_id'])
        self._add_node(flow_id, ready_if_children['then']['_id'], 'append', 'goTo', 'Go To Service From Intake', {'flowNode': {'flow': flow_reference, 'node': service_prepare['referenceId']}, 'absorbContext': False, 'executionMode': 'continue', 'injectedText': '', 'injectedData': '{}', 'parseIntents': False, 'parseKeyphrases': False})
        intake_prompt_say = self._add_node(flow_id, ready_if_children['else']['_id'], 'append', 'say', 'Intake Prompt', say_config('{{ context.toolResponseMessage }}'))
        self._add_node(flow_id, intake_prompt_say['_id'], 'append', 'aiAgentToolAnswer', 'Intake Prompt Follow Up', tool_answer_config())

        service_children = self._children(flow_id, service_job['_id'])
        self._patch_node(flow_id, service_children['aiAgentJobDefault']['_id'], 'Default', {})
        self._patch_node(flow_id, service_children['aiAgentJobTool']['_id'], 'Tool', service_tool_config())
        service_preflight = self._add_node(flow_id, service_children['aiAgentJobTool']['_id'], 'append', 'code', 'Preflight Service Request', code_config(service_preflight_code()))
        service_if = self._add_node(flow_id, service_preflight['_id'], 'append', 'if', 'If Execute Service', if_config('{{ context.serviceDecision }}', 'execute'))
        service_if_children = self._children(flow_id, service_if['_id'])
        service_execute = self._add_node(flow_id, service_if_children['then']['_id'], 'append', 'code', 'Execute Service Request', code_config(service_execute_code()))
        service_say = self._add_node(flow_id, service_execute['_id'], 'append', 'say', 'Service Result', say_config('{{ context.toolResponseMessage }}'))
        self._add_node(flow_id, service_say['_id'], 'append', 'aiAgentToolAnswer', 'Service Result Follow Up', tool_answer_config())
        service_prompt_say = self._add_node(flow_id, service_if_children['else']['_id'], 'append', 'say', 'Service Clarification', say_config('{{ context.toolResponseMessage }}'))
        self._add_node(flow_id, service_prompt_say['_id'], 'append', 'aiAgentToolAnswer', 'Service Clarification Follow Up', tool_answer_config())
        return {'flow': flow, 'ai_agent': agent, 'intake_job': intake_job, 'service_job': service_job}


def main() -> None:
    config = Config.from_env()
    client = CognigyClient(config)
    backup = create_snapshot_backup(client, config, BACKUP_LABEL)
    result = FlowBuilder(client, config).build()
    Exporter(client, config).export_all(include_packages=EXPORT_PACKAGES_AFTER_BUILD)
    print(f'Backup snapshot: {backup["zip_path"]}')
    print(f'AI Agent: {result["ai_agent"]["name"]} ({result["ai_agent"]["_id"]})')
    print(f'Flow: {result["flow"]["name"]} ({result["flow"]["_id"]})')
    print(f'Flow referenceId: {result["flow"]["referenceId"]}')
    print(f'Intake AI node: {result["intake_job"]["referenceId"]}')
    print(f'Service AI node: {result["service_job"]["referenceId"]}')
    print(f'Packages exported after build: {EXPORT_PACKAGES_AFTER_BUILD}')


if __name__ == '__main__':
    main()
