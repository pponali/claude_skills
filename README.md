# Claude Skills

A collection of automation scripts and skills for Claude Cowork mode.

## Skills

### `/resolve-conflicts` — Automated Merge Conflict Resolution

> Automates the entire Git merge-conflict workflow using per-file-type heuristics. One command handles stashing, merging, resolving, staging, committing, pushing, and PR status checks.

**Script location:** `.claude/scripts/resolve-conflicts.sh`

#### Quick start

```bash
# 1. Add the script to your project
mkdir -p .claude/scripts
chmod +x .claude/scripts/resolve-conflicts.sh

# 2. Dry run — preview what will happen
.claude/scripts/resolve-conflicts.sh origin/main true

# 3. Run for real
.claude/scripts/resolve-conflicts.sh origin/main false
```

#### Resolution heuristics

| File pattern | Strategy | Rationale |
|---|---|---|
| `pom.xml` | Keep branch (`--ours`) | Feature branch holds WIP dependencies |
| `*.properties` | Keep branch | Feature-specific config values |
| `*.yaml` / `*.yml` | Keep branch | Feature-specific config |
| `docker-compose.*` | Keep branch | Preserves feature service topology |
| `*.md` | Keep both (union) | Docs are additive — keep both sides |
| `*.java` | Keep branch | Active feature work lives on the branch |
| `*.js` / `*.ts` / `*.tsx` | Keep branch | Same as Java |
| anything else | Keep branch + warning | Safe default; flagged for review |

#### Usage with Claude (Cowork mode)

Just tell Claude what you want:
- *"Merge main into my branch and resolve conflicts"*
- *"My PR shows conflicts — fix them"*
- *"Sync my feature branch with origin/main"*

---

### `devto-publisher` — Dev.to Draft Publisher

Uploads a markdown file as a draft article to dev.to via the Forem v1 API.

**Script location:** `skills/devto-publisher/scripts/devto_publish.py`

```bash
export DEVTO_API_KEY="your_key_here"

python3 skills/devto-publisher/scripts/devto_publish.py \
  --title "Your Post Title" \
  --tags "webdev,tutorial" \
  --description "Short description" \
  --body-file path/to/post.md
```

---

## Structure

```
.
├── .claude/
│   └── scripts/
│       └── resolve-conflicts.sh   # Merge conflict automation script
├── skills/
│   └── devto-publisher/
│       └── scripts/
│           └── devto_publish.py   # Dev.to API publisher
└── README.md
```
