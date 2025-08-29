import os


def recreate_examples():
    """Reset the examples folder with original files (without annotations)."""
    base_dir = os.path.join("examples", "app")

    backend_dir = os.path.join(base_dir, "backend")
    frontend_dir = os.path.join(base_dir, "frontend")

    os.makedirs(backend_dir, exist_ok=True)
    os.makedirs(frontend_dir, exist_ok=True)

    files_content = {
        os.path.join(backend_dir, "example.py"): '''def hello():
    print("Hello from Python example")
''',

        os.path.join(frontend_dir, "example.ts"): '''function greet(): void {
    console.log("Hello from TypeScript example");
}

greet();
''',

        os.path.join(frontend_dir, "example.tsx"): '''import React from "react";

export default function App() {
    return <h1>Hello from TSX example</h1>;
}
'''
    }

    for path, content in files_content.items():
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)


if __name__ == "__main__":
    recreate_examples()
    print("Examples reset successfully.")
