# 🟢 Leapy CS Assistant

> Assistente local de Customer Success com busca semântica sobre documentos da empresa.  
> 100% offline · Sem APIs externas · Leve e rápido.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.24+-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Funcional-brightgreen)

---

## 📋 Sobre o Projeto

O **Leapy CS Assistant** é uma solução desenvolvida para o desafio do **Fellowship da Leapy**. Ele permite que o time de **Customer Success (CS)** consulte rapidamente políticas e procedimentos da empresa por meio de uma interface de chat inteligente.

### Diferenciais

- **🔒 100% Local**: Nenhum dado sai da máquina. Zero APIs externas.
- **🪶 Ultra-Leve**: Sem dependências pesadas (sem Ollama, sem LLMs, sem GPUs).
- **🧠 PLN Nativo**: Motor de busca TF-IDF construído do zero com Python puro.
- **🎨 Interface Profissional**: UI moderna com Streamlit, pronta para demonstração em vídeo.
- **📊 Transparência Total**: Cada resposta cita **Fonte** e **Raciocínio** detalhado.

---

## 🏗️ Arquitetura: Busca Semântica Local de Baixo Custo

```
┌─────────────────────────────────────────────────────────────┐
│                    LEAPY CS ASSISTANT                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐  │
│  │  📁 Camada   │    │  🧠 Camada   │    │  🎨 Camada   │  │
│  │   de Dados   │───▶│   de PLN     │───▶│   Visual     │  │
│  │              │    │              │    │              │  │
│  │ leapy_docs/  │    │ TF-IDF +     │    │ Streamlit    │  │
│  │ *.txt files  │    │ Cosseno      │    │ UI/UX        │  │
│  └──────────────┘    └──────────────┘    └──────────────┘  │
│                                                             │
│  Fluxo: Pergunta → Tokenização → TF-IDF → Ranking → UI    │
└─────────────────────────────────────────────────────────────┘
```

### Como funciona o motor de busca?

1. **Ingestão**: Lê todos os `.txt` da pasta `leapy_docs/`.
2. **Segmentação**: Divide cada documento em frases (sentenças).
3. **Tokenização**: Normaliza o texto (lowercase, remove acentos, filtra stop-words PT-BR).
4. **TF-IDF**: Calcula o peso de cada termo usando **Term Frequency × Inverse Document Frequency**.
5. **Similaridade Cosseno**: Compara o vetor da pergunta do usuário com cada vetor de frase.
6. **Ranking**: Retorna as frases com maior score de similaridade.
7. **Formatação**: Estrutura a resposta com os 3 pilares obrigatórios.

### Os 3 Pilares da Resposta

| Pilar | Descrição |
|-------|-----------|
| ✅ **Resposta** | A informação exata extraída do documento |
| 📁 **Fonte** | O nome do arquivo `.txt` de onde o dado foi extraído |
| 🧠 **Raciocínio** | Explicação detalhada de quais palavras-chave deram match e por quê |

---

## 📂 Estrutura do Projeto

```
leapy_cs_assistant/
├── app.py               # Interface Streamlit (ponto de entrada)
├── engine.py            # Motor de busca TF-IDF (PLN nativo)
├── generate_docs.py     # Gerador de documentos fictícios
├── requirements.txt     # Dependências do projeto
├── README.md            # Este arquivo
└── leapy_docs/          # 📁 Gerada automaticamente
    ├── politica_reembolso.txt
    ├── alteracao_cadastro.txt
    ├── integracoes_ativas.txt
    └── planos_precos.txt
```

---

## 🚀 Instalação e Execução

### Pré-requisitos

- **Python 3.10+** instalado
- **pip** (gerenciador de pacotes Python)

### Passo a passo

```bash
# 1. Clone o repositório (ou copie os arquivos)
git clone https://github.com/seu-usuario/leapy-cs-assistant.git
cd leapy-cs-assistant

# 2. (Opcional) Crie um ambiente virtual
python -m venv venv
source venv/bin/activate        # Linux/Mac
# OU
venv\Scripts\activate           # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute a aplicação
streamlit run app.py
```

A aplicação será aberta automaticamente no navegador em `http://localhost:8501`.

> **💡 Nota**: Os documentos da pasta `leapy_docs/` são gerados automaticamente na primeira execução. Não é necessário criá-los manualmente.

---

## 🖥️ Interface do Usuário

### Sidebar (Barra Lateral)
- Status do sistema (online/offline)
- Estatísticas do motor (documentos, segmentos, termos indexados)
- Lista dos documentos indexados com ícones
- Detalhes da tecnologia utilizada
- Perguntas sugeridas (clicáveis)

### Área Principal
- Campo de busca com placeholder contextual
- Resultado principal com os 3 pilares formatados
- Barra visual de relevância (score)
- Tags de palavras-chave que deram match
- Resultados adicionais em accordions expansíveis
- Histórico de consultas da sessão

---

## 💡 Exemplos de Perguntas

| Pergunta | Documento Esperado |
|----------|--------------------|
| "Qual a política de reembolso?" | `politica_reembolso.txt` |
| "Como alterar meu e-mail?" | `alteracao_cadastro.txt` |
| "Quais integrações estão ativas?" | `integracoes_ativas.txt` |
| "Quanto custa o plano profissional?" | `planos_precos.txt` |
| "Como funciona o período de teste?" | `planos_precos.txt` |
| "É possível trocar a titularidade da conta?" | `alteracao_cadastro.txt` |

---

## 🔧 Personalização

### Adicionar novos documentos

Basta criar novos arquivos `.txt` na pasta `leapy_docs/`. O motor reindexará automaticamente ao reiniciar a aplicação.

### Ajustar stop-words

Edite a constante `STOP_WORDS_PT` em `engine.py` para adicionar ou remover palavras que devem ser ignoradas na busca.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Versão | Propósito |
|------------|--------|-----------|
| Python | 3.10+ | Linguagem principal |
| Streamlit | 1.24+ | Interface web |
| TF-IDF | Custom | Motor de busca semântica |
| Cosine Similarity | Custom | Ranking de relevância |

> **Zero dependências pesadas**: O motor de PLN usa apenas a biblioteca padrão do Python (`math`, `re`, `collections`, `unicodedata`). A única dependência externa é o Streamlit para a interface.

---

## 📝 Licença

Este projeto foi desenvolvido como parte do processo seletivo do **Fellowship da Leapy**.

---

<p align="center">
  Feito com 🐍 Python + ❤️ por um candidato ao Fellowship Leapy
</p>
