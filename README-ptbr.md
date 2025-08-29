# Codepath Annotator

📖 Leia este documento em outros idiomas: [English](./README.md)

Uma ferramenta de apoio simples e flexível para **anotar arquivos de código** com seu path relativo na primeira linha.  
Útil para rastreabilidade, auditoria e para entender rapidamente onde cada arquivo está localizado dentro de um projeto.

---

## 🔮 Por que essa abordagem?

Cada arquivo neste repositório começa com uma linha de comentário contendo seu **path relativo**.  
Essa convenção simples facilita passar contexto para Modelos de Linguagem (LLMs) ao compartilhar trechos de código.  

Em vez de precisar explicar manualmente *"esse arquivo está em src/frontend/pages/Chat.tsx"*,  
o path já está no próprio arquivo.  
Isso cria uma forma leve de **autodocumentação da estrutura do projeto** e, ao colar o código em uma IA,  
o modelo já entende imediatamente *onde* aquele trecho se encaixa no todo.

Este projeto nasceu dessa ideia: um script pequeno que gera um ganho enorme de produtividade.

---

## 📌 Funcionalidades

- Varre recursivamente todos os subdiretórios a partir de um path base (`input_path`).
- Suporta múltiplas extensões de arquivos (`extensions`).
- Diferentes estilos de comentário por extensão (`comment_styles`).
- Fallback para um estilo de comentário padrão (`default_comment`) quando a extensão não estiver mapeada.
- Evita duplicar anotações em arquivos já processados.
- Inclui um utilitário de reset para restaurar arquivos de exemplo para testes repetidos.

---

## 📂 Estrutura do Projeto

```
codepath-annotator/
├── README.md
├── README-ptbr.md
├── params.json   # Arquivo de configuração
├── main.py       # Orquestrador
├── reset.py      # Reset dos arquivos de exemplo
├── examples/
│   └── app/
│       ├── backend/example.py
│       └── frontend/{example.ts, example.tsx}
└── src/
    └── annotator/
        └── module.py
```

---

## ⚙️ Configuração (`params.json`)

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

- `input_path`: diretório base a ser percorrido.
- `extensions`: extensões de arquivos a processar.
- `comment_styles`: mapeamento de extensão para prefixo de comentário.
- `default_comment`: estilo de comentário padrão se a extensão não estiver mapeada.

---

## ▶️ Uso

Anotar arquivos:

```bash
python main.py --params-path params.json
```

Resetar arquivos de exemplo:

```bash
python reset.py
```

Exemplo de saída em `example.tsx`:

```tsx
// examples/app/frontend/example.tsx

import React from "react";

export default function App() {
    return <h1>Hello from TSX example</h1>;
}
```

---

## 💡 Observações

- O script não altera o conteúdo original, apenas adiciona uma linha de comentário com o path relativo no topo + uma linha em branco.
- Arquivos já anotados são ignorados para evitar duplicações.
- Funciona para múltiplos tipos de projeto (TS, JS, Python, Java, etc.).
