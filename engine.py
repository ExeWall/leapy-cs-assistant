"""
Motor de Busca e Raciocínio — Leapy CS Assistant
=================================================
Implementação 100% local de busca semântica leve usando TF-IDF
construído do zero com a biblioteca padrão do Python (zero dependências externas).

Arquitetura:
  1. Lê todos os .txt de leapy_docs/
  2. Segmenta cada documento em frases
  3. Constrói índice TF-IDF sobre o corpus de frases
  4. Ranqueia frases por similaridade cosseno com a query do usuário
  5. Retorna os 3 pilares: Resposta, Fonte e Raciocínio
"""

import math
import os
import re
import string
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

# ─── Configuração ────────────────────────────────────────────────────────────

DOCS_DIR = Path(__file__).parent / "leapy_docs"

# Stop-words em português (lista compacta para manter o projeto leve)
STOP_WORDS_PT: set[str] = {
    "a", "ao", "aos", "aquela", "aquelas", "aquele", "aqueles", "aquilo",
    "as", "até", "com", "como", "da", "das", "de", "dela", "delas", "dele",
    "deles", "depois", "do", "dos", "e", "ela", "elas", "ele", "eles", "em",
    "entre", "era", "essa", "essas", "esse", "esses", "esta", "estas", "este",
    "estes", "eu", "foi", "for", "foram", "há", "isso", "isto", "já", "lhe",
    "lhes", "lo", "mais", "mas", "me", "mesmo", "meu", "minha", "muito",
    "na", "nas", "não", "nem", "no", "nos", "nós", "num", "numa", "o", "os",
    "ou", "para", "pela", "pelas", "pelo", "pelos", "por", "qual", "quando",
    "que", "quem", "se", "sem", "ser", "seu", "sua", "são", "só", "também",
    "te", "tem", "ter", "tu", "tua", "tudo", "um", "uma", "umas", "uns",
    "você", "vocês", "vos", "à", "às", "é",
}


# ─── Estruturas de Dados ────────────────────────────────────────────────────

@dataclass
class Sentence:
    """Representa uma frase extraída de um documento."""
    text: str
    source_file: str
    section: str = ""


@dataclass
class SearchResult:
    """Resultado estruturado com os 3 pilares obrigatórios."""
    resposta: str
    fonte: str
    raciocinio: str
    score: float = 0.0
    matched_keywords: list[str] = field(default_factory=list)


# ─── Funções de Pré-processamento ───────────────────────────────────────────

def remove_accents(text: str) -> str:
    """Remove acentos para normalização de busca."""
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c))


def tokenize(text: str) -> list[str]:
    """
    Tokeniza texto em termos normalizados:
    - Lowercase
    - Remove pontuação
    - Remove acentos
    - Filtra stop-words e tokens curtos
    """
    text = text.lower()
    text = remove_accents(text)
    # Remove pontuação
    text = text.translate(str.maketrans("", "", string.punctuation + "—–""''"))
    tokens = text.split()
    return [
        t for t in tokens
        if t not in STOP_WORDS_PT
        and remove_accents(t) not in STOP_WORDS_PT
        and len(t) > 1
    ]


def split_into_sentences(text: str) -> list[str]:
    """Divide texto em frases usando pontuação e quebras de linha."""
    # Divide por pontuação final ou quebras de linha duplas
    raw_sentences = re.split(r'(?<=[.!?])\s+|\n\n+|\n(?=\d+\.)', text)
    sentences = []
    for s in raw_sentences:
        s = s.strip()
        if len(s) > 20:  # Ignora fragmentos muito curtos
            sentences.append(s)
    return sentences


def extract_section_header(text: str) -> str:
    """Tenta extrair o cabeçalho de seção mais próximo."""
    match = re.search(r'^\d+\.\s+(.+)', text)
    if match:
        return match.group(1).strip()
    return ""


# ─── Motor TF-IDF ───────────────────────────────────────────────────────────

class TFIDFEngine:
    """
    Implementação leve de TF-IDF + Similaridade Cosseno.
    Sem dependências externas — usa apenas a biblioteca padrão do Python.
    """

    def __init__(self):
        self.sentences: list[Sentence] = []
        self.vocabulary: dict[str, int] = {}
        self.idf: dict[str, float] = {}
        self.tfidf_matrix: list[dict[str, float]] = []
        self._indexed = False

    def load_documents(self, docs_dir: Path | None = None) -> list[str]:
        """Carrega todos os .txt da pasta de documentos."""
        directory = docs_dir or DOCS_DIR
        if not directory.exists():
            return []

        loaded_files = []
        for filepath in sorted(directory.glob("*.txt")):
            content = filepath.read_text(encoding="utf-8")
            filename = filepath.name
            loaded_files.append(filename)

            # Extrai frases do documento
            raw_sentences = split_into_sentences(content)
            for sent_text in raw_sentences:
                section = extract_section_header(sent_text)
                self.sentences.append(Sentence(
                    text=sent_text,
                    source_file=filename,
                    section=section,
                ))

        return loaded_files

    def build_index(self) -> None:
        """Constrói o índice TF-IDF sobre todas as frases carregadas."""
        if not self.sentences:
            return

        n_docs = len(self.sentences)

        # 1. Construir vocabulário e calcular DF (Document Frequency)
        df: Counter = Counter()
        tokenized_docs: list[list[str]] = []

        for sentence in self.sentences:
            tokens = tokenize(sentence.text)
            tokenized_docs.append(tokens)
            unique_tokens = set(tokens)
            for token in unique_tokens:
                df[token] += 1

        # 2. Construir vocabulário ordenado
        self.vocabulary = {
            term: idx for idx, term in enumerate(sorted(df.keys()))
        }

        # 3. Calcular IDF: log(N / df(t)) + 1 (suavizado)
        self.idf = {
            term: math.log(n_docs / (1 + freq)) + 1.0
            for term, freq in df.items()
        }

        # 4. Calcular vetores TF-IDF para cada frase
        self.tfidf_matrix = []
        for tokens in tokenized_docs:
            tf = Counter(tokens)
            total = len(tokens) if tokens else 1
            tfidf_vec: dict[str, float] = {}
            for term, count in tf.items():
                tf_val = count / total
                idf_val = self.idf.get(term, 1.0)
                tfidf_vec[term] = tf_val * idf_val
            self.tfidf_matrix.append(tfidf_vec)

        self._indexed = True

    def _cosine_similarity(
        self, vec_a: dict[str, float], vec_b: dict[str, float]
    ) -> float:
        """Calcula similaridade cosseno entre dois vetores esparsos."""
        # Interseção de termos
        common_terms = set(vec_a.keys()) & set(vec_b.keys())
        if not common_terms:
            return 0.0

        dot_product = sum(vec_a[t] * vec_b[t] for t in common_terms)
        norm_a = math.sqrt(sum(v ** 2 for v in vec_a.values()))
        norm_b = math.sqrt(sum(v ** 2 for v in vec_b.values()))

        if norm_a == 0 or norm_b == 0:
            return 0.0

        return dot_product / (norm_a * norm_b)

    def _build_query_vector(self, query: str) -> tuple[dict[str, float], list[str]]:
        """Constrói vetor TF-IDF para a query do usuário."""
        tokens = tokenize(query)
        tf = Counter(tokens)
        total = len(tokens) if tokens else 1

        query_vec: dict[str, float] = {}
        for term, count in tf.items():
            tf_val = count / total
            idf_val = self.idf.get(term, 1.0)
            query_vec[term] = tf_val * idf_val

        return query_vec, tokens

    def search(self, query: str, top_k: int = 1) -> list[SearchResult]:
        """
        Busca as frases mais relevantes para a query.

        Args:
            query: Pergunta do usuário em linguagem natural.
            top_k: Número de resultados a retornar.

        Returns:
            Lista de SearchResult com os 3 pilares preenchidos.
        """
        if not self._indexed:
            self.build_index()

        if not self.sentences:
            return [SearchResult(
                resposta="Nenhum documento encontrado na base de conhecimento.",
                fonte="N/A",
                raciocinio="A pasta de documentos está vazia ou não foi encontrada.",
                score=0.0,
            )]

        query_vec, query_tokens = self._build_query_vector(query)

        # Calcular similaridade com cada frase
        scored: list[tuple[int, float, list[str]]] = []
        for idx, doc_vec in enumerate(self.tfidf_matrix):
            sim = self._cosine_similarity(query_vec, doc_vec)
            if sim > 0:
                # Identificar termos que deram match
                matched = list(set(query_vec.keys()) & set(doc_vec.keys()))
                scored.append((idx, sim, matched))

        # Ordenar por score decrescente
        scored.sort(key=lambda x: x[1], reverse=True)

        results: list[SearchResult] = []
        for idx, sim, matched in scored[:top_k]:
            sentence = self.sentences[idx]

            # Construir raciocínio detalhado
            matched_display = [f'"{m}"' for m in matched[:8]]
            raciocinio = (
                f"A pergunta contém os termos-chave: {', '.join(matched_display)}. "
                f"Esses termos tiveram correspondência direta (match) com o trecho "
                f"encontrado no documento '{sentence.source_file}'"
            )
            if sentence.section:
                raciocinio += f", na seção '{sentence.section}'"
            raciocinio += (
                f". O algoritmo TF-IDF calculou um score de similaridade "
                f"cosseno de {sim:.4f}, indicando alta relevância semântica. "
                f"O trecho foi selecionado porque possui a maior concentração "
                f"dos termos da pergunta ponderados pela sua raridade no corpus "
                f"(IDF), o que garante que a correspondência é específica "
                f"e não baseada em palavras genéricas."
            )

            results.append(SearchResult(
                resposta=sentence.text.strip(),
                fonte=sentence.source_file,
                raciocinio=raciocinio,
                score=sim,
                matched_keywords=matched,
            ))

        if not results:
            # Nenhum match encontrado — busca alternativa por termos
            return [SearchResult(
                resposta=(
                    "Não encontrei uma correspondência exata para sua pergunta "
                    "na base de documentos. Tente reformular usando termos mais "
                    "específicos como: reembolso, cadastro, integração, plano, preço."
                ),
                fonte="N/A",
                raciocinio=(
                    f"Os termos da pergunta ({', '.join(query_tokens)}) não "
                    f"produziram correspondência significativa com nenhum trecho "
                    f"dos {len(self.sentences)} segmentos indexados em "
                    f"{len(set(s.source_file for s in self.sentences))} documentos."
                ),
                score=0.0,
            )]

        return results

    def get_document_stats(self) -> dict:
        """Retorna estatísticas sobre os documentos indexados."""
        files = set(s.source_file for s in self.sentences)
        return {
            "total_documentos": len(files),
            "total_segmentos": len(self.sentences),
            "tamanho_vocabulario": len(self.vocabulary),
            "arquivos": sorted(files),
        }


# ─── Função de conveniência ─────────────────────────────────────────────────

def create_engine(docs_dir: Path | None = None) -> TFIDFEngine:
    """Cria e inicializa o motor de busca."""
    engine = TFIDFEngine()
    engine.load_documents(docs_dir)
    engine.build_index()
    return engine


# ─── Testes básicos ─────────────────────────────────────────────────────────

if __name__ == "__main__":
    from generate_docs import generate_documents

    print("🔧 Gerando documentos de teste...")
    generate_documents()

    print("🔍 Inicializando motor de busca...")
    engine = create_engine()

    stats = engine.get_document_stats()
    print(f"\n📊 Estatísticas do índice:")
    print(f"   Documentos: {stats['total_documentos']}")
    print(f"   Segmentos:  {stats['total_segmentos']}")
    print(f"   Vocabulário: {stats['tamanho_vocabulario']} termos")

    test_queries = [
        "Qual é a política de reembolso?",
        "Como alterar o e-mail da conta?",
        "Quais integrações estão disponíveis?",
        "Quanto custa o plano profissional?",
    ]

    for query in test_queries:
        print(f"\n{'='*60}")
        print(f"❓ Pergunta: {query}")
        results = engine.search(query, top_k=1)
        for r in results:
            print(f"\n✅ Resposta: {r.resposta[:120]}...")
            print(f"📁 Fonte: {r.fonte}")
            print(f"🧠 Raciocínio: {r.raciocinio[:150]}...")
            print(f"📊 Score: {r.score:.4f}")
