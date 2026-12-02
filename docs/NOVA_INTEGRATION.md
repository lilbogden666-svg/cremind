# NOVA Profile Integration

This guide connects the NOVA persona to a real Cremind profile without changing the upstream runtime.

## Important distinction

- `docs/NOVA_PERSONA.md` is the canonical NOVA behavior specification.
- A Markdown file in the repository does **not** automatically become an agent system prompt.
- Cremind keeps each profile's persona/system prompt in its own profile configuration. Apply the persona through the supported profile editor or profile-management API for the installed version.

## Recommended first setup

1. Start the existing Cremind server and sign in to the existing `admin` profile.
2. Open **Settings → Profiles**.
3. Select the profile that should become NOVA (initially, keep the existing profile rather than creating a second profile; this preserves its configured provider, history, and integrations).
4. Set the profile's display/agent name to `NOVA`, if the editor exposes that field.
5. Copy the contents of `docs/NOVA_PERSONA.md` into that profile's persona/system-instructions field. Do not paste it into a chat message.
6. Save the profile, then start a **new conversation** and test the acceptance checks below.
7. Keep the existing authentication token/session. Do not rotate or revoke it as part of persona setup.

If the installed UI does not expose a persona/system-instructions editor, stop here and inspect the version's profile API/schema before making changes. Do not edit the SQLite database directly.

## Acceptance checks

In a new conversation, test:

- Ask: `Как тебя зовут?` — expected: it identifies itself as NOVA.
- Ask a simple question in Russian — expected: it replies in Russian.
- Ask it to guide you through a multi-step task — expected: it gives one clear next step at a time when requested.
- Ask it to change a setting or send an external message — expected: it seeks confirmation before consequential actions.
- Ask whether a repository change or test has been completed when no tool was run — expected: it does not claim that it has.

## Rollback

Before changing the profile, copy its current persona/system instructions to a safe local note. If the new behavior is not satisfactory, restore that text in the profile editor. Do not delete the profile or its data.

## Mobile and desktop

Cremind's web UI and desktop app connect to the same backend and profiles. A profile-level persona therefore applies across those surfaces. On iPhone, use the same server URL in Safari; on Windows, use the web UI or the desktop client. This assumes both devices can securely reach the same running server.

## Not yet implemented by this document

This guide does not create profiles, alter the running server, configure an LLM provider, deploy the app, or verify a live iPhone/Windows session. Those require access to the user's running Cremind instance.
