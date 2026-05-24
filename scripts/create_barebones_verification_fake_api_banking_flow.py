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

FLOW_BASE_NAME = "Banking - Fake API Verification Flow - Barebones"
FLOW_DESCRIPTION = (
    "Barebones AI-first verification flow with one AI job and two tools: "
    "customer lookup and passkey confirmation."
)
AI_AGENT_NAME = "Fake API Barebones Verification Bot"
BACKUP_LABEL = "before-barebones-verification-fake-api-banking-flow-create"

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

AI_AGENT_RESOURCE_PAYLOAD = {
    "name": AI_AGENT_NAME,
    "image": "default-avatar:6",
    "imageOptimizedFormat": True,
    "knowledgeReferenceId": None,
    "description": "A barebones fake banking verification agent.",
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
        "You are a banking verification agent.\n"
        "Your only job is to verify the customer.\n"
        "Before the customer profile is resolved, speak in Hebrew.\n"
        "Once the customer profile is resolved, use the customer's preferred language if it is available in context.conversationLocale.\n"
        "First ask the customer for a 9-digit customer ID or national ID.\n"
        "You are responsible for validating that the number looks like a 9-digit number before you call the customer lookup tool.\n"
        "After the customer lookup succeeds, ask the customer for the personal passkey.\n"
        "Then call the passkey confirmation tool.\n"
        "Do not provide any banking service before the passkey is confirmed.\n"
        "After successful verification, tell the customer that verification is complete and that we can continue.\n"
        "Use the customer's first name when it is available."
    ),
}


def code_config(source: str) -> dict[str, Any]:
    return {
        "code": source.strip(),
        "hasError": False,
        "transpiled": "",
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


def http_request_config(
    url: str,
    *,
    context_key: str,
    method: str = "GET",
) -> dict[str, Any]:
    headers = {
        "Accept": "application/json",
        "x-api-key": FAKE_BANKING_API_KEY,
    }
    return {
        "type": method,
        "url": url,
        "headers": json.dumps(headers, ensure_ascii=False, indent=2),
        "payloadType": "text",
        "payloadText": "",
        "payloadJSON": "{}",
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


def ai_job_config(ai_agent_reference_id: str) -> dict[str, Any]:
    return {
        "aiAgent": ai_agent_reference_id,
        "llmProviderReferenceId": "default",
        "name": "Barebones Verification AI",
        "description": "Single AI job that handles customer verification only.",
        "instructions": (
            "You are the banking verification agent.\n"
            "- Before the customer profile is resolved, speak in Hebrew.\n"
            "- After the customer profile is resolved, speak in {{ context.conversationLocale }}.\n"
            "- Current state: customerResolved={{ context.customerResolved }}, authenticated={{ context.authenticated }}.\n"
            "- If the customer is not yet resolved, ask for a 9-digit customer ID.\n"
            "- Validate yourself that it looks like 9 digits before calling retrieve_customer_profile.\n"
            "- After lookup succeeds, ask for the passkey.\n"
            "- Then call confirm_customer_passkey.\n"
            "- After verification succeeds, say verification is complete and we can continue.\n"
            "- Do not do anything else in this flow."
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
        "contextKey": "barebonesVerificationAiOutput",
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
            "Look up the customer profile from the fake banking API using the customer ID. "
            "This stores only the customer's ID, name, preferred language, and passkey."
        ),
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": {
                    "customerId": {
                        "type": "string",
                        "description": "The 9-digit customer ID or national ID.",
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
        "description": "Confirm that the customer-entered passkey matches the passkey retrieved from the API.",
        "useParameters": True,
        "parameters": json.dumps(
            {
                "type": "object",
                "properties": {
                    "passkey": {
                        "type": "string",
                        "description": "The passkey the customer entered.",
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


def js_runtime_helpers() -> str:
    return """
function normalizeLocale(value) {
  const raw = String(value || "").trim().toLowerCase();
  if (!raw) {
    return "he-IL";
  }
  if (raw === "he" || raw.startsWith("he-")) {
    return "he-IL";
  }
  if (raw === "en" || raw.startsWith("en-")) {
    return "en-US";
  }
  if (raw === "ar" || raw.startsWith("ar-")) {
    return "ar-IL";
  }
  if (raw === "ru" || raw.startsWith("ru-")) {
    return "ru-RU";
  }
  return "he-IL";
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

function minimalCustomerProfile(customer) {
  if (!customer || typeof customer !== "object") {
    return null;
  }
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
  if (!customerId) {
    return null;
  }
  return {
    customer_id: customerId,
    full_name: fullName,
    first_name: firstName,
    preferred_language: normalizeLocale(customer.preferred_language || "he-IL"),
    personal_passkey: String(customer.personal_passkey || "").trim(),
  };
}

function publicCustomerProfile(profile) {
  const item = profile || {};
  return {
    customer_id: String(item.customer_id || ""),
    full_name: String(item.full_name || ""),
    first_name: String(item.first_name || ""),
    preferred_language: normalizeLocale(item.preferred_language || "he-IL"),
  };
}

function buildAiToolInstruction(payload, guidance) {
  const locale = String((context.conversationLocale || "he-IL"));
  const lines = [
    `Respond to the customer in locale ${locale}.`,
  ];
  if (guidance) {
    lines.push(`Guidance: ${guidance}`);
  }
  lines.push("Tool result:");
  lines.push(JSON.stringify(payload, null, 2));
  return lines.join("\\n");
}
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
const candidateCustomerId = String(toolArgs.customerId || input.text || "").trim();

if (!candidateCustomerId) {{
  api.addToContext("lookupToolDecision", "respond", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_customer_id",
      }},
      "Ask the customer for the 9-digit customer ID in Hebrew."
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

const response = readHttpPayload(context.barebonesLookupResult);
const profile = minimalCustomerProfile(response.customer || null);
api.addToContext("barebonesLookupResult", null, "simple");

if (!profile) {{
  api.addToContext("customerResolved", false, "simple");
  api.addToContext("authenticated", false, "simple");
  api.addToContext("customerProfile", null, "simple");
  api.addToContext("conversationLocale", "he-IL", "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "customer_not_found",
        customerId: String(context.lookupCustomerId || ""),
      }},
      "Tell the customer you could not find that customer ID and ask again in Hebrew."
    ),
    "simple"
  );
}} else {{
  api.addToContext("customerResolved", true, "simple");
  api.addToContext("authenticated", false, "simple");
  api.addToContext("customerProfile", profile, "simple");
  api.addToContext("conversationLocale", profile.preferred_language, "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "customer_resolved",
        customer: publicCustomerProfile(profile),
      }},
      "Address the customer by first name if appropriate, switch to the preferred language, and ask for the passkey."
    ),
    "simple"
  );
}}
""".strip()


def passkey_tool_code() -> str:
    return f"""
{js_runtime_helpers()}

const toolArgs = (input.aiAgent && input.aiAgent.toolArgs) || {{}};
const enteredPasskey = String(toolArgs.passkey || input.text || "").trim();
const profile = context.customerProfile || null;

if (!context.customerResolved || !profile) {{
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_customer_profile",
      }},
      "Tell the customer that the customer ID must be resolved first, then ask for the 9-digit customer ID."
    ),
    "simple"
  );
}} else if (!enteredPasskey) {{
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "need_passkey",
        customer: publicCustomerProfile(profile),
      }},
      "Ask the customer for the passkey in the customer's preferred language."
    ),
    "simple"
  );
}} else if (enteredPasskey !== String(profile.personal_passkey || "").trim()) {{
  api.addToContext("authenticated", false, "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "passkey_mismatch",
        customer: publicCustomerProfile(profile),
      }},
      "Tell the customer the passkey does not match and ask for it again."
    ),
    "simple"
  );
}} else {{
  api.addToContext("authenticated", true, "simple");
  api.addToContext(
    "toolFollowUpInstruction",
    buildAiToolInstruction(
      {{
        status: "verified",
        customer: publicCustomerProfile(profile),
      }},
      "Tell the customer that verification is complete and we can continue."
    ),
    "simple"
  );
}}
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
            "Bootstrap Barebones Verification Session",
            code_config(bootstrap_code()),
        )
        prepare_ai_input = self.create_node(
            flow_id,
            bootstrap["_id"],
            "append",
            "code",
            "Prepare Barebones Verification AI Input",
            code_config(prepare_ai_input_code()),
        )
        ai_job = self.create_node(
            flow_id,
            prepare_ai_input["_id"],
            "append",
            "aiAgentJob",
            "Barebones Verification AI",
            ai_job_config(ai_agent["referenceId"]),
        )

        ai_job_children = {node["type"]: node for node in self.relation_children(flow_id, ai_job["_id"])}
        default_node = ai_job_children["aiAgentJobDefault"]
        lookup_tool_node = ai_job_children["aiAgentJobTool"]
        self.update_node(flow_id, default_node["_id"], "Default", {})
        self.update_node(flow_id, lookup_tool_node["_id"], "Tool", customer_lookup_tool_config())

        passkey_tool_node = self.create_node(
            flow_id,
            ai_job["_id"],
            "appendChild",
            "aiAgentJobTool",
            "Tool",
            passkey_tool_config(),
        )

        lookup_preflight = self.create_node(
            flow_id,
            lookup_tool_node["_id"],
            "append",
            "code",
            "Preflight Barebones Customer Lookup",
            code_config(lookup_tool_preflight_code()),
        )
        lookup_if = self.create_node(
            flow_id,
            lookup_preflight["_id"],
            "append",
            "if",
            "If Execute Barebones Customer Lookup",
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
            "Load Barebones Customer Profile",
            http_request_config(
                f"{FAKE_BANKING_API_BASE_URL}/customers?customer_id={{{{ context.lookupCustomerId }}}}&include_accounts=false",
                context_key="barebonesLookupResult",
            ),
        )
        lookup_process = self.create_node(
            flow_id,
            lookup_request["_id"],
            "append",
            "code",
            "Process Barebones Customer Lookup",
            code_config(lookup_tool_result_code()),
        )
        self.create_node(
            flow_id,
            lookup_process["_id"],
            "append",
            "aiAgentToolAnswer",
            "Barebones Customer Lookup Answer",
            tool_answer_config(),
        )
        self.create_node(
            flow_id,
            lookup_else["_id"],
            "append",
            "aiAgentToolAnswer",
            "Barebones Customer Lookup Immediate Answer",
            tool_answer_config(),
        )

        passkey_code = self.create_node(
            flow_id,
            passkey_tool_node["_id"],
            "append",
            "code",
            "Execute Barebones Passkey Confirmation",
            code_config(passkey_tool_code()),
        )
        self.create_node(
            flow_id,
            passkey_code["_id"],
            "append",
            "aiAgentToolAnswer",
            "Barebones Passkey Confirmation Answer",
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
