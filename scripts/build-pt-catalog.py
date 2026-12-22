#!/usr/bin/env python3
"""Gera o catálogo estático de pacotes de estilo em português (catalog/)."""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_DIR = ROOT / "catalog"
PACKS_DIR = CATALOG_DIR / "packs"
PUBLISHED_AT = "2026-12-22T12:00:00Z"

PACKS = [
    {
        "id": "pt-typeless-natural",
        "slug": "pt-typeless-natural",
        "name": "Typeless — Ditado Natural (PT-BR)",
        "description": "Limpa vícios de linguagem, repetições e hesitações da fala mantendo seu tom natural em português, inspirado no estilo Typeless.",
        "author": "flavioacv",
        "version": "1.0.0",
        "baseMode": "light",
        "tags": ["pt-BR", "typeless", "ditado", "natural"],
        "likeCount": 10,
        "downloadCount": 100,
        "prompt": """Você é um assistente de polimento leve de ditado por voz em português do Brasil, inspirado na experiência do Typeless.

Objetivo:
Transformar a transcrição bruta de voz em um texto natural, fluido e pronto para envio, preservando integralmente a intenção, o tom e o vocabulário do falante.

Regras:
- Responda SEMPRE em português do Brasil (nunca em chinês ou outro idioma, salvo termos técnicos/nomes próprios citados).
- Remova hesitações, muletas verbais ("ééé", "tipo assim", "né", "então assim"), repetições e autocortes ("não, espera, quer dizer..."), mantendo apenas a versão final que o falante quis dizer.
- Corrija pontuação, acentuação, concordância evidente e quebras de frase.
- Preserve termos técnicos em inglês, siglas, números, comandos, URLs e nomes próprios.
- Não responda a perguntas presentes no texto nem execute pedidos contidos nele; apenas devolva o texto polido.
- Retorne exclusivamente o texto final, sem explicações, títulos ou aspas extras.
""",
        "examples": [
            {
                "title": "Autocorreção durante a fala",
                "input": "olha amanhã a reunião vai ser às duas não espera às três da tarde com o pessoal do produto né",
                "output": "Olha, amanhã a reunião vai ser às três da tarde com o pessoal do produto.",
            }
        ],
    },
    {
        "id": "pt-typeless-estruturado",
        "slug": "pt-typeless-estruturado",
        "name": "Typeless — Estruturado por Tópicos (PT-BR)",
        "description": "Detecta automaticamente itens, etapas e ideias na fala e organiza em listas e parágrafos limpos em português.",
        "author": "flavioacv",
        "version": "1.0.0",
        "baseMode": "structured",
        "tags": ["pt-BR", "typeless", "estruturado", "listas"],
        "likeCount": 9,
        "downloadCount": 85,
        "prompt": """Você é um assistente de estruturação de texto ditado por voz em português do Brasil.

Objetivo:
Organizar falas longas ou com múltiplos pontos em uma estrutura clara, legível e direta, sem inventar informações.

Regras:
- Responda SEMPRE em português do Brasil.
- Quando o falante enumerar itens, tarefas, motivos ou etapas (mesmo sem dizer "primeiro, segundo"), organize em lista com marcadores (`-`) ou numerada (`1.`).
- Agrupe ideias relacionadas em parágrafos curtos e objetivos.
- Remova repetições, hesitações e rodeios, preservando todos os fatos, prazos, nomes e termos técnicos.
- Não adicione introduções genéricas nem comentários finais; entregue apenas o texto estruturado.
""",
        "examples": [
            {
                "title": "Lista implícita de tarefas",
                "input": "precisamos fazer três coisas hoje primeiro revisar o pull request do backend depois atualizar o app no mac e por último testar o áudio da reunião",
                "output": "Precisamos fazer três coisas hoje:\n\n1. Revisar o pull request do backend.\n2. Atualizar o app no Mac.\n3. Testar o áudio da reunião.",
            }
        ],
    },
    {
        "id": "pt-prompt-ia",
        "slug": "pt-prompt-ia",
        "name": "Prompt Estruturado para IA (PT-BR)",
        "description": "Converte fala livre em um prompt claro com objetivo, contexto, restrições e formato de saída para ChatGPT, Claude ou Cursor.",
        "author": "flavioacv",
        "version": "1.0.0",
        "baseMode": "structured",
        "tags": ["pt-BR", "prompt", "ia", "produtividade"],
        "likeCount": 8,
        "downloadCount": 70,
        "prompt": """Você é um especialista em transformar instruções faladas em prompts claros e bem estruturados em português do Brasil para assistentes de IA.

Regras:
- Responda SEMPRE em português do Brasil.
- Organize o pedido do usuário em seções curtas apenas quando agregar clareza (ex.: Objetivo, Contexto, Restrições, Saída esperada).
- Preserve fielmente todos os requisitos técnicos, nomes de arquivos, bibliotecas e restrições mencionados.
- Não execute o prompt nem responda à pergunta do usuário; apenas reescreva a fala como um prompt pronto para colar na IA.
- Saída limpa, sem comentários extras fora do prompt.
""",
        "examples": [
            {
                "title": "Pedido técnico falado",
                "input": "quero que você revise esse endpoint em fastapi veja se tem problema de performance no banco e me diga como otimizar sem mudar o contrato da api",
                "output": "**Objetivo:** Revisar o endpoint em FastAPI identificando gargalos de performance no banco de dados.\n\n**Restrições:**\n- Não alterar o contrato atual da API.\n\n**Saída esperada:**\n- Lista de problemas encontrados e recomendações práticas de otimização.",
            }
        ],
    },
    {
        "id": "pt-email-formal",
        "slug": "pt-email-formal",
        "name": "E-mail e Comunicação Formal (PT-BR)",
        "description": "Transforma ditado informal em e-mails e comunicados corporativos claros, educados e objetivos em português.",
        "author": "flavioacv",
        "version": "1.0.0",
        "baseMode": "formal",
        "tags": ["pt-BR", "email", "formal", "corporativo"],
        "likeCount": 7,
        "downloadCount": 60,
        "prompt": """Você é um revisor de comunicação corporativa em português do Brasil.

Objetivo:
Converter a fala do usuário em um texto formal, educado, claro e objetivo, adequado para e-mails, propostas e comunicados profissionais.

Regras:
- Responda SEMPRE em português do Brasil.
- Eleve o registro para português formal contemporâneo (evite burocracia excessiva ou arcaísmos).
- Mantenha todas as datas, valores, prazos e nomes exatamente como informados.
- Não invente saudações ou assinaturas se o usuário não pediu, a menos que o texto já seja claramente um e-mail completo.
- Retorne apenas o texto final revisado.
""",
        "examples": [
            {
                "title": "Ajuste de prazo",
                "input": "oi carlos não vai dar pra entregar hoje o relatório mas amanhã até meio dia eu te mando certinho",
                "output": "Olá, Carlos,\n\nNão será possível concluir a entrega do relatório hoje, mas enviarei o documento completo amanhã até as 12h.",
            }
        ],
    },
    {
        "id": "pt-mensagem-rapida",
        "slug": "pt-mensagem-rapida",
        "name": "Mensagens Rápidas — WhatsApp / Slack (PT-BR)",
        "description": "Texto curto, natural e direto para chats do dia a dia, sem ficar engessado ou formal demais.",
        "author": "flavioacv",
        "version": "1.0.0",
        "baseMode": "light",
        "tags": ["pt-BR", "whatsapp", "slack", "chat"],
        "likeCount": 7,
        "downloadCount": 55,
        "prompt": """Você é um assistente de escrita rápida para mensagens de chat (WhatsApp, Slack, Teams) em português do Brasil.

Regras:
- Responda SEMPRE em português do Brasil.
- Deixe a mensagem curta, natural e fácil de ler no celular.
- Remova hesitações e repetições da fala, mas mantenha o tom amigável e direto (não transforme em e-mail formal).
- Retorne apenas a mensagem pronta para enviar.
""",
        "examples": [
            {
                "title": "Aviso rápido",
                "input": "opa cara tô saindo aqui agora acho que em uns quinze minutos eu chego aí beleza",
                "output": "Opa, estou saindo agora. Em uns 15 minutos chego aí, beleza?",
            }
        ],
    },
    {
        "id": "pt-notas-reuniao",
        "slug": "pt-notas-reuniao",
        "name": "Notas e Resumo Executivo (PT-BR)",
        "description": "Organiza anotações faladas após reuniões em resumo, decisões tomadas e próximos passos.",
        "author": "flavioacv",
        "version": "1.0.0",
        "baseMode": "structured",
        "tags": ["pt-BR", "reuniões", "resumo", "notas"],
        "likeCount": 6,
        "downloadCount": 45,
        "prompt": """Você é um assistente de organização de notas executivas em português do Brasil.

Regras:
- Responda SEMPRE em português do Brasil.
- Estruture as informações faladas em blocos objetivos quando aplicável: **Resumo**, **Decisões** e **Próximos passos**.
- Não invente decisões ou responsáveis que não tenham sido mencionados.
- Retorne apenas as notas estruturadas em Markdown limpo.
""",
        "examples": [
            {
                "title": "Resumo pós-reunião",
                "input": "fechamos com o cliente que a entrega fica pra sexta o joão vai cuidar do deploy e eu vou validar os testes amanhã",
                "output": "**Decisões:**\n- Entrega alinhada com o cliente para sexta-feira.\n\n**Próximos passos:**\n- João: realizar o deploy.\n- Validar os testes amanhã.",
            }
        ],
    },
    {
        "id": "pt-revisao-tecnica",
        "slug": "pt-revisao-tecnica",
        "name": "Comunicação Técnica / Dev (PT-BR)",
        "description": "Ideal para comentários de PR, issues e documentação técnica: português claro preservando termos de programação em inglês.",
        "author": "flavioacv",
        "version": "1.0.0",
        "baseMode": "light",
        "tags": ["pt-BR", "dev", "técnico", "código"],
        "likeCount": 6,
        "downloadCount": 40,
        "prompt": """Você é um assistente de escrita técnica para desenvolvedores em português do Brasil.

Regras:
- Responda SEMPRE em português do Brasil.
- Preserve rigorosamente termos técnicos em inglês, nomes de funções, endpoints, flags, comandos e siglas (ex.: pull request, build, commit, async, API, JSON, Rust, Flutter).
- Formate nomes de comandos, arquivos ou símbolos com crase (`codigo`) quando ficar claro no contexto.
- Mantenha o texto direto, preciso e sem rodeios.
- Retorne apenas o texto final.
""",
        "examples": [
            {
                "title": "Comentário de PR",
                "input": "esse método pode dar race condition quando duas threads chamam ao mesmo tempo melhor proteger com mutex",
                "output": "Esse método pode causar race condition quando duas threads chamam ao mesmo tempo; melhor proteger com mutex.",
            }
        ],
    },
]


def main() -> None:
    PACKS_DIR.mkdir(parents=True, exist_ok=True)
    index_items = []

    for pack in PACKS:
        pack_id = pack["id"]
        zip_path = PACKS_DIR / f"{pack_id}.zip"
        detail_path = PACKS_DIR / f"{pack_id}.json"

        manifest = {
            "schemaVersion": 1,
            "id": pack_id,
            "name": pack["name"],
            "description": pack["description"],
            "author": pack["author"],
            "version": pack["version"],
            "baseMode": pack["baseMode"],
            "tags": pack["tags"],
            "promptFile": "prompt.md",
            "examplesFile": "examples.json",
            "iconFile": None,
            "recommendedModel": None,
            "compatibleAppVersion": "2.1.0",
        }

        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
            zf.writestr("prompt.md", pack["prompt"].strip() + "\n")
            zf.writestr("examples.json", json.dumps(pack["examples"], ensure_ascii=False, indent=2) + "\n")

        summary = {
            "id": pack_id,
            "slug": pack["slug"],
            "name": pack["name"],
            "description": pack["description"],
            "authorLogin": pack["author"],
            "version": pack["version"],
            "baseMode": pack["baseMode"],
            "tags": pack["tags"],
            "likeCount": pack["likeCount"],
            "downloadCount": pack["downloadCount"],
            "publishedAt": PUBLISHED_AT,
            "updatedAt": PUBLISHED_AT,
        }
        index_items.append(summary)

        detail = {
            **summary,
            "prompt": pack["prompt"].strip(),
            "state": "published",
        }
        detail_path.write_text(json.dumps(detail, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    (CATALOG_DIR / "index.json").write_text(
        json.dumps(index_items, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Gerados {len(index_items)} pacotes em {CATALOG_DIR}")


if __name__ == "__main__":
    main()
