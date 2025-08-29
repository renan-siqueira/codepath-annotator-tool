# Codepath Annotator

📖 Read this document in other languages: [Português](./README-ptbr.md)

A simple and flexible support tool to **annotate code files** with their relative path on the first line.  
Useful for traceability, auditing, and quickly understanding where each file is located within a project.

---

## 🔮 Why this approach?

Each file in this repository starts with a comment line containing its **relative path**.  
This simple convention makes it easier to pass context to Large Language Models (LLMs) when sharing code snippets.  

Instead of manually explaining *"this is from src/frontend/pages/Chat.tsx"*, the path is already there, embedded in the file.  
It creates a lightweight form of **self-documentation of project structure**, and when you paste the code into an AI assistant,  
the model instantly knows *where* that piece belongs in the bigger picture.

This project was born from that idea: a tiny script that generates a big productivity boost.

---

## 📌 Features

- Recursively scans all subdirectories starting from a base path (`input_path`).
- Supports multiple file extensions (`extensions`).
- Different comment styles per extension (`comment_styles`).
- Fallback to a default comment style (`default_comment`) when the extension is not mapped.
- Prevents duplicate annotations in already processed files.
- Includes a reset utility to restore example files for repeated testing.

---

## 📂 Project Structure

```
codepath-annotator/
├── README.md
├── README-ptbr.md
├── params.json   # Configuration file
├── main.py       # Orchestrator
├── reset.py      # Reset example files
├── examples/
│   └── app/
│       ├── backend/example.py
│       └── frontend/{example.ts, example.tsx}
└── src/
    └── annotator/
        └── module.py
```

---

## ⚙️ Configuration (`params.json`)

```json
{
  "input_path": "examples/app",
  "extensions": [".ts", ".tsx", ".py"],
  "comment_styles": {
    ".ts": "//",
    ".tsx": "//",
    ".py": "#"
  },
  "default_comment": "//"
}
```

- `input_path`: base directory to scan.
- `extensions`: file extensions to process.
- `comment_styles`: mapping from extension to comment prefix.
- `default_comment`: default comment style if the extension is not mapped.

---

## ▶️ Usage

Annotate files:

```bash
python main.py --params-path params.json
```

Reset example files:

```bash
python reset.py
```

Example output in `example.tsx`:

```tsx
// examples/app/frontend/example.tsx

import React from "react";

export default function App() {
    return <h1>Hello from TSX example</h1>;
}
```

---

## 💡 Notes

- The script does not alter the original content, it only adds a comment line with the relative path at the top + one blank line.
- Files already annotated are ignored to prevent duplicates.
- Works for multiple project types (TS, JS, Python, Java, etc.).
