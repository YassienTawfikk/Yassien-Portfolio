"""Export a public, versioned portfolio snapshot for the read-only MCP server."""

import json
import re
from pathlib import Path
from mimetypes import guess_type
from urllib.parse import urljoin


PORTFOLIO_URL = "https://ytawfik-portfolio.vercel.app/"
SNAPSHOT_FILENAME = "portfolio-data.json"


def public_fields(record, *keys):
    return {key: record[key] for key in keys if record.get(key) is not None}


def project_records(projects):
    records = []
    ids = set()
    for project in projects:
        # The original MCP IDs are title slugs. An explicit id survives a rename.
        project_id = project.get("id") or re.sub(r"[^a-z0-9]+", "-", project["title"].lower()).strip("-")
        if not project_id or project_id in ids:
            raise ValueError(f"Missing or duplicate MCP project ID for {project['title']!r}: {project_id!r}")
        ids.add(project_id)
        records.append({
            "id": project_id,
            **public_fields(project, "title", "short_description", "category", "year",
                            "tech_stack", "tags", "highlights", "live_demo", "video_demo"),
            "domain": project["domain"]["name"],
            "github": project.get("github_link"),
        })
    return sorted(records, key=lambda record: record["id"])


def publication_records(sections):
    records = {}
    for section in sections:
        for paper in section["entries"]:
            paper_id = paper["id"]
            record = {
                **public_fields(paper, "id", "title", "authors", "venue", "status",
                                "note", "preprint", "source_code"),
                "url": urljoin(PORTFOLIO_URL, f"publications.html#{paper_id}"),
            }
            read_url = paper.get("preprint") or paper.get("pdf")
            if read_url:
                record["read_url"] = urljoin(PORTFOLIO_URL, read_url)
            records[paper_id] = record
    return records


def study_records(studies, publications):
    records = []
    for study in studies:
        record = {
            **public_fields(study, "id", "name", "title", "summary", "progress",
                            "status", "planned", "source_code"),
            "url": urljoin(PORTFOLIO_URL, f"research.html#{study['id']}"),
        }
        if study.get("paper"):
            paper = publications[study["paper"]]
            record.update(public_fields(paper, "status", "source_code"))
            record["publication_id"] = paper["id"]
            record["publication_url"] = paper["url"]
            record.update(public_fields(paper, "read_url"))
        records.append(record)
    return records


def education_records(education, credentials):
    degrees = [education["bsc"]]
    if education.get("showMasters") and education.get("msc"):
        degrees.append(education["msc"])
    return {
        "education": [
            {
                "institution": degree["university"],
                **public_fields(degree, "degree", "duration", "faculty", "status",
                                "gpa", "specialization", "key_courses"),
            }
            for degree in degrees
        ],
        "credentials": [
            credential_record(credential)
            for group in ("fieldExperience", "coursesAndCertificates")
            for credential in credentials[group]["items"]
        ],
        "url": urljoin(PORTFOLIO_URL, "education.html"),
    }


def credential_record(credential):
    record = public_fields(credential, "id", "title", "issuer", "issuerLink", "role",
                           "organization", "organizationLink", "type", "date", "description")
    if credential.get("certificateImage"):
        image = credential["certificateImage"]
        record["download_url"] = urljoin(PORTFOLIO_URL, image)
        record["mime_type"] = guess_type(image)[0]
    return record


def build_snapshot(site_data):
    education = education_records(site_data["education"], site_data["credentials"])
    publications = publication_records(site_data["publications"]["sections"])
    social_urls = {channel["platform"]: channel["url"] for channel in site_data["contact"]["social_channels"]}
    return {
        "schema_version": 1,
        "bio": {
            "name": site_data["home"]["name"],
            **public_fields(site_data["about"], "mission", "vision"),
            "education": [public_fields(degree, "institution", "degree", "duration", "status")
                          for degree in education["education"]],
            "portfolio": PORTFOLIO_URL,
            "cv": urljoin(PORTFOLIO_URL, site_data["home"]["cv"]),
            "github": social_urls.get("GitHub"),
            "contacts": social_urls.get("Linkhub"),
            "contact_form": urljoin(PORTFOLIO_URL, "contact.html"),
        },
        "projects": {"projects": project_records(site_data["projects"]["Projects"])},
        "skills": {
            "categories": [
                {
                    "name": category["category"],
                    **public_fields(category, "description"),
                    "skills": [public_fields(skill, "name", "details", "description")
                               for skill in category["skills"]],
                }
                for category in site_data["skills"]["skill_categories"]
            ],
            "url": urljoin(PORTFOLIO_URL, "skills.html"),
        },
        "education": education,
        "research": {
            "intro": site_data["research"]["intro"],
            "studies": study_records(site_data["research"]["studies"], publications),
            "url": urljoin(PORTFOLIO_URL, "research.html"),
        },
        "publications": {
            "publications": list(publications.values()),
            "url": urljoin(PORTFOLIO_URL, "publications.html"),
        },
    }


def write_snapshot(site_data, output_dir):
    path = Path(output_dir) / SNAPSHOT_FILENAME
    path.write_text(json.dumps(build_snapshot(site_data), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
