from __future__ import annotations

from pathlib import Path
from typing import Any

from cognigy_repo.client import CognigyClient
from cognigy_repo.config import Config, REPO_ROOT
from cognigy_repo.utils import ensure_dir, file_key, pick_fields, slugify, timestamp, write_json


AI_AGENT_FIELDS = [
    "name",
    "image",
    "imageOptimizedFormat",
    "knowledgeReferenceId",
    "description",
    "speakingStyle",
    "voiceConfigs",
    "enableVoiceConfigs",
    "enableAutoLanguageDetection",
    "safetySettings",
    "contactProfilesOption",
    "contactProfilesSelected",
    "instructions",
]

FLOW_FIELDS = [
    "name",
    "description",
    "context",
    "attachedFlows",
    "attachedLexicons",
    "img",
    "localeId",
]

INTENT_FIELDS = [
    "name",
    "description",
    "condition",
    "rules",
    "isRejectIntent",
    "isDisabled",
    "tags",
    "confirmationSentences",
    "disambiguationSentence",
    "data",
    "localeReference",
    "childFeatures",
    "biasTowardsParentOrChildIntents",
    "parentIntentId",
    "analyticsLabel",
    "overrideIntentDefaultRepliesAsExamples",
]

EXAMPLE_SENTENCE_FIELDS = [
    "text",
    "slots",
]

LEXICON_FIELDS = [
    "name",
    "description",
]

LEXICON_ENTRY_FIELDS = [
    "mainKeyphrase",
    "data",
    "slotReferences",
]


def _package_name(resource_type: str, name: str) -> str:
    return f"{resource_type}-{slugify(name, 32)}-{timestamp()}"


def _build_resource_document(resource_type: str, detail: dict[str, Any], upload_payload: dict[str, Any]) -> dict[str, Any]:
    return {
        "resourceType": resource_type,
        "resourceId": detail.get("_id"),
        "resourceName": detail.get("name"),
        "referenceId": detail.get("referenceId"),
        "resource": detail,
        "uploadPayload": upload_payload,
    }


def _download_package(
    client: CognigyClient,
    config: Config,
    resource_type: str,
    resource_id: str,
    resource_name: str,
    output_path: Path,
) -> dict[str, Any]:
    package_name = _package_name(resource_type, resource_name)

    task = client.post(
        "/v2.0/packages",
        json={
            "name": package_name,
            "description": f"Automated export for {resource_type} {resource_name}",
            "resourceIds": [resource_id],
            "projectId": config.project_id,
        },
    )
    client.wait_for_task(task["_id"])

    packages = client.get_all(
        "/v2.0/packages",
        params={"projectId": config.project_id, "filter": package_name},
    )
    exact = [package for package in packages if package.get("name") == package_name]
    if not exact:
        raise RuntimeError(f"Could not find package '{package_name}' after export.")

    package = max(exact, key=lambda item: item.get("createdAt", 0))
    download_link = client.post(f"/v2.0/packages/{package['_id']}/downloadlink")
    client.download_file(download_link["downloadLink"], output_path)

    manifest = {
        "resourceType": resource_type,
        "resourceId": resource_id,
        "resourceName": resource_name,
        "packageId": package["_id"],
        "packageName": package_name,
        "rootResourceIds": [resource_id],
        "sourceProjectId": config.project_id,
    }
    write_json(output_path.with_suffix(".manifest.json"), manifest)
    return manifest


class Exporter:
    def __init__(self, client: CognigyClient, config: Config) -> None:
        self.client = client
        self.config = config

    def export_all(self, include_packages: bool = True) -> None:
        self._export_project_metadata()
        self._export_ai_agents(include_packages=include_packages)
        self._export_ai_agent_jobs()
        self._export_flows(include_packages=include_packages)
        self._export_endpoints(include_packages=include_packages)
        self._export_lexicons(include_packages=include_packages)

    def _export_project_metadata(self) -> None:
        project = self.client.get(f"/v2.0/projects/{self.config.project_id}")
        write_json(
            REPO_ROOT / "project_metadata" / "project.json",
            {
                "resourceType": "project_metadata",
                "projectId": self.config.project_id,
                "resource": project,
            },
        )

    def _export_ai_agents(self, include_packages: bool) -> None:
        target_dir = ensure_dir(REPO_ROOT / "ai_agents")
        package_dir = ensure_dir(REPO_ROOT / "packages" / "ai_agents")
        index: list[dict[str, Any]] = []

        ai_agents = self.client.get_all("/v2.0/aiagents", params={"projectId": self.config.project_id})
        for summary in ai_agents:
            detail = self.client.get(f"/v2.0/aiagents/{summary['_id']}")
            key = file_key(detail["name"], detail["_id"])
            payload = pick_fields(detail, AI_AGENT_FIELDS)
            path = target_dir / f"{key}.json"

            write_json(path, _build_resource_document("ai_agent", detail, payload))
            entry = {
                "name": detail["name"],
                "resourceId": detail["_id"],
                "file": path.name,
            }

            if include_packages:
                package_path = package_dir / f"{key}.zip"
                manifest = _download_package(
                    self.client,
                    self.config,
                    "ai-agent",
                    detail["_id"],
                    detail["name"],
                    package_path,
                )
                entry["package"] = package_path.relative_to(REPO_ROOT).as_posix()
                entry["packageManifest"] = package_path.with_suffix(".manifest.json").relative_to(REPO_ROOT).as_posix()
                entry["packageName"] = manifest["packageName"]

            index.append(entry)

        write_json(target_dir / "index.json", index)

    def _export_ai_agent_jobs(self) -> None:
        target_dir = ensure_dir(REPO_ROOT / "ai_agent_jobs")
        index: list[dict[str, Any]] = []

        ai_agents = self.client.get_all("/v2.0/aiagents", params={"projectId": self.config.project_id})
        for summary in ai_agents:
            jobs = self.client.get(f"/v2.0/aiagents/{summary['_id']}/jobs")
            key = file_key(summary["name"], summary["_id"])
            path = target_dir / f"{key}.json"

            write_json(
                path,
                {
                    "resourceType": "ai_agent_jobs",
                    "aiAgent": {
                        "_id": summary["_id"],
                        "name": summary["name"],
                    },
                    "jobs": jobs,
                },
            )
            index.append(
                {
                    "aiAgentName": summary["name"],
                    "aiAgentId": summary["_id"],
                    "file": path.name,
                    "jobCount": len(jobs),
                }
            )

        write_json(target_dir / "index.json", index)

    def _export_flows(self, include_packages: bool) -> None:
        flow_dir = ensure_dir(REPO_ROOT / "flows")
        chart_dir = ensure_dir(REPO_ROOT / "flow_charts")
        intents_root = ensure_dir(REPO_ROOT / "intents")
        sentences_root = ensure_dir(REPO_ROOT / "example_sentences")
        package_dir = ensure_dir(REPO_ROOT / "packages" / "flows")
        index: list[dict[str, Any]] = []

        flows = self.client.get_all(
            "/v2.0/flows",
            params={"projectId": self.config.project_id, "withAiAgents": "true"},
        )

        for summary in flows:
            detail = self.client.get(f"/v2.0/flows/{summary['_id']}")
            chart = self.client.get(f"/v2.0/flows/{summary['_id']}/chart")
            key = file_key(detail["name"], detail["_id"])
            payload = pick_fields(detail, FLOW_FIELDS)

            flow_path = flow_dir / f"{key}.json"
            chart_path = chart_dir / f"{key}.json"
            write_json(flow_path, _build_resource_document("flow", detail, payload))
            write_json(
                chart_path,
                {
                    "resourceType": "flow_chart",
                    "flow": {
                        "_id": detail["_id"],
                        "name": detail["name"],
                    },
                    "chart": chart,
                },
            )

            intents_dir = ensure_dir(intents_root / key)
            sentences_dir = ensure_dir(sentences_root / key)
            intent_index: list[dict[str, Any]] = []

            intents = self.client.get_all(f"/v2.0/flows/{detail['_id']}/intents")
            for intent in intents:
                intent_key = file_key(intent["name"], intent["_id"])
                intent_path = intents_dir / f"{intent_key}.json"
                write_json(
                    intent_path,
                    {
                        "resourceType": "intent",
                        "flow": {
                            "_id": detail["_id"],
                            "name": detail["name"],
                        },
                        "resourceId": intent["_id"],
                        "resourceName": intent["name"],
                        "resource": intent,
                        "uploadPayload": pick_fields(intent, INTENT_FIELDS),
                    },
                )

                sentences = self.client.get_all(
                    f"/v2.0/flows/{detail['_id']}/intents/{intent['_id']}/sentences"
                )
                sentences_path = sentences_dir / f"{intent_key}.json"
                write_json(
                    sentences_path,
                    {
                        "resourceType": "example_sentences",
                        "flow": {
                            "_id": detail["_id"],
                            "name": detail["name"],
                        },
                        "intent": {
                            "_id": intent["_id"],
                            "name": intent["name"],
                        },
                        "sentences": [
                            {
                                "resourceId": sentence.get("_id"),
                                "resource": sentence,
                                "uploadPayload": pick_fields(sentence, EXAMPLE_SENTENCE_FIELDS),
                            }
                            for sentence in sentences
                        ],
                    },
                )

                intent_index.append(
                    {
                        "name": intent["name"],
                        "resourceId": intent["_id"],
                        "intentFile": intent_path.relative_to(REPO_ROOT).as_posix(),
                        "sentencesFile": sentences_path.relative_to(REPO_ROOT).as_posix(),
                    }
                )

            write_json(intents_dir / "index.json", intent_index)

            entry: dict[str, Any] = {
                "name": detail["name"],
                "resourceId": detail["_id"],
                "flowFile": flow_path.name,
                "chartFile": chart_path.name,
                "intentsDirectory": intents_dir.relative_to(REPO_ROOT).as_posix(),
                "sentencesDirectory": sentences_dir.relative_to(REPO_ROOT).as_posix(),
            }

            if include_packages:
                package_path = package_dir / f"{key}.zip"
                manifest = _download_package(
                    self.client,
                    self.config,
                    "flow",
                    detail["_id"],
                    detail["name"],
                    package_path,
                )
                entry["package"] = package_path.relative_to(REPO_ROOT).as_posix()
                entry["packageManifest"] = package_path.with_suffix(".manifest.json").relative_to(REPO_ROOT).as_posix()
                entry["packageName"] = manifest["packageName"]

            index.append(entry)

        write_json(flow_dir / "index.json", index)

    def _export_endpoints(self, include_packages: bool) -> None:
        target_dir = ensure_dir(REPO_ROOT / "endpoints")
        package_dir = ensure_dir(REPO_ROOT / "packages" / "endpoints")
        index: list[dict[str, Any]] = []

        endpoints = self.client.get_all("/v2.0/endpoints", params={"projectId": self.config.project_id})
        for summary in endpoints:
            detail = self.client.get(f"/v2.0/endpoints/{summary['_id']}")
            key = file_key(detail["name"], detail["_id"])
            payload = {k: v for k, v in detail.items() if k not in {"_id", "createdAt", "lastChanged", "createdBy", "lastChangedBy"}}
            path = target_dir / f"{key}.json"

            write_json(path, _build_resource_document("endpoint", detail, payload))
            entry = {
                "name": detail["name"],
                "resourceId": detail["_id"],
                "file": path.name,
            }

            if include_packages:
                package_path = package_dir / f"{key}.zip"
                manifest = _download_package(
                    self.client,
                    self.config,
                    "endpoint",
                    detail["_id"],
                    detail["name"],
                    package_path,
                )
                entry["package"] = package_path.relative_to(REPO_ROOT).as_posix()
                entry["packageManifest"] = package_path.with_suffix(".manifest.json").relative_to(REPO_ROOT).as_posix()
                entry["packageName"] = manifest["packageName"]

            index.append(entry)

        write_json(target_dir / "index.json", index)

    def _export_lexicons(self, include_packages: bool) -> None:
        target_dir = ensure_dir(REPO_ROOT / "lexicons")
        package_dir = ensure_dir(REPO_ROOT / "packages" / "lexicons")
        index: list[dict[str, Any]] = []

        lexicons = self.client.get_all("/v2.0/lexicons", params={"projectId": self.config.project_id})
        for summary in lexicons:
            detail = self.client.get(f"/v2.0/lexicons/{summary['_id']}")
            entries = self.client.get_all(
                f"/v2.0/lexicons/{summary['_id']}/entries",
                params={"projectId": self.config.project_id},
            )
            key = file_key(detail["name"], detail["_id"])
            path = target_dir / f"{key}.json"

            write_json(
                path,
                {
                    **_build_resource_document("lexicon", detail, pick_fields(detail, LEXICON_FIELDS)),
                    "entries": [
                        {
                            "resourceId": entry.get("_id"),
                            "resource": entry,
                            "uploadPayload": pick_fields(entry, LEXICON_ENTRY_FIELDS),
                        }
                        for entry in entries
                    ],
                },
            )

            entry = {
                "name": detail["name"],
                "resourceId": detail["_id"],
                "file": path.name,
            }

            if include_packages:
                package_path = package_dir / f"{key}.zip"
                manifest = _download_package(
                    self.client,
                    self.config,
                    "lexicon",
                    detail["_id"],
                    detail["name"],
                    package_path,
                )
                entry["package"] = package_path.relative_to(REPO_ROOT).as_posix()
                entry["packageManifest"] = package_path.with_suffix(".manifest.json").relative_to(REPO_ROOT).as_posix()
                entry["packageName"] = manifest["packageName"]

            index.append(entry)

        write_json(target_dir / "index.json", index)
