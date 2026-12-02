# Security Baseline

Never commit credentials, API keys, user uploads, model weights or private assets. Validate file size/type/signature; store outside static web roots under generated IDs. Enforce project ownership. Use HTTPS and certificate validation. Rate-limit generation and uploads. Run model inference, Blender and conversion in isolated workers. Treat prompts/files as untrusted. Copilot uses allow-listed typed tools, never arbitrary shell/Python execution. Destructive actions require approval and version/undo support. Provide retention and deletion controls.
