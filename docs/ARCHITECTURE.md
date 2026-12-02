# 3DAI Architecture

## Topology
Legacy desktop / modern desktop / web / Android -> HTTPS API -> authentication, projects, assets, jobs -> PostgreSQL + private object storage -> Redis queue -> isolated CPU/GPU workers -> AI adapters and Blender processing -> durable assets and job events.

## Clients
- Legacy Windows: Python 3.8 + PySide2/Qt 5.15, Qt Widgets and Qt OpenGL widget.
- Web: React + TypeScript + Three.js / React Three Fiber.
- Android: React Native / Expo, touch-first.
- Modern Windows shell can be added separately; it must not replace legacy client.

## Backend
FastAPI, Pydantic, PostgreSQL, Redis queue, object storage. Local filesystem for development; private S3-compatible storage and signed URLs for production.

## Domain entities
Project: id, owner_id, name, description, created_at, updated_at.
Asset: id, project_id, display_name, storage_key, media_type, format, size_bytes, source_type, metadata.
Job: id, project_id, task_type, provider_id, model_id, status, progress, parameters, result_asset_ids, safe_error_code.
Scene: id, project_id, schema_version, scene_json, updated_at.

## Job states
queued -> running -> succeeded; queued/running -> failed or cancelled. Terminal states are immutable; retry creates a new job. Progress is 0–100 and ETA is never fabricated.

## Model adapters
Each adapter declares capabilities, accepted inputs, outputs, hardware requirements, immutable model version and license metadata. It supports validate, execute in worker, status, cancel and collect outputs. Never load weights in API routes.

## Storage
Validate extension, MIME, signature and size. Quarantine temporary uploads, inspect metadata, use generated UUID keys and store privately. Generated outputs go through same validation. Never trust client paths.

## Project format
Versioned JSON scene graph references asset IDs and stores transforms, visibility, materials and animation tracks. Binary assets stay separate. Provide schema migrations.

## Security
Authentication/ownership checks, signed URLs, quotas, rate limits, secrets management, isolated Blender/model workers, no arbitrary prompt-to-shell execution, audit Copilot actions and require approval for destructive edits.
