#!/usr/bin/env python3
"""
Conta linhas de código no diretório do Arcade Hub.
Uso:
  python contar-linhas.py
  python contar-linhas.py caminho/para/pasta
"""

from pathlib import Path
import sys

# Extensões consideradas "código" neste projeto
EXTENSOES_CODIGO = {".html", ".css", ".js", ".ts", ".py", ".json"}

# Pastas ignoradas
IGNORAR_PASTAS = {".git", "node_modules", "__pycache__", ".cursor"}


def contar_arquivo(caminho: Path) -> dict:
    """Retorna totais de linhas de um arquivo."""
    try:
        texto = caminho.read_text(encoding="utf-8", errors="ignore")
    except OSError as e:
        print(f"  ⚠ Não foi possível ler {caminho}: {e}")
        return {"total": 0, "nao_vazias": 0, "vazias": 0}

    linhas = texto.splitlines()
    nao_vazias = sum(1 for l in linhas if l.strip())
    total = len(linhas)

    return {
        "total": total,
        "nao_vazias": nao_vazias,
        "vazias": total - nao_vazias,
    }


def varrer_diretorio(raiz: Path) -> tuple[list[dict], dict]:
    """Percorre a árvore e acumula estatísticas."""
    arquivos = []
    totais = {"total": 0, "nao_vazias": 0, "vazias": 0, "arquivos": 0}

    for caminho in sorted(raiz.rglob("*")):
        if not caminho.is_file():
            continue
        if any(parte in IGNORAR_PASTAS for parte in caminho.parts):
            continue
        if caminho.suffix.lower() not in EXTENSOES_CODIGO:
            continue

        stats = contar_arquivo(caminho)
        rel = caminho.relative_to(raiz)

        arquivos.append({
            "caminho": str(rel),
            "ext": caminho.suffix.lower(),
            **stats,
        })

        totais["total"] += stats["total"]
        totais["nao_vazias"] += stats["nao_vazias"]
        totais["vazias"] += stats["vazias"]
        totais["arquivos"] += 1

    return arquivos, totais


def agrupar_por_extensao(arquivos: list[dict]) -> dict:
    """Soma linhas por extensão de arquivo."""
    por_ext = {}
    for arq in arquivos:
        ext = arq["ext"]
        if ext not in por_ext:
            por_ext[ext] = {"arquivos": 0, "total": 0, "nao_vazias": 0}
        por_ext[ext]["arquivos"] += 1
        por_ext[ext]["total"] += arq["total"]
        por_ext[ext]["nao_vazias"] += arq["nao_vazias"]
    return por_ext


def main():
    # Diretório alvo: argumento ou pasta onde o script está
    if len(sys.argv) > 1:
        raiz = Path(sys.argv[1]).resolve()
    else:
        raiz = Path(__file__).resolve().parent

    if not raiz.is_dir():
        print(f"Erro: '{raiz}' não é um diretório válido.")
        sys.exit(1)

    print("=" * 56)
    print("  📊 Contador de Linhas — Arcade Hub")
    print("=" * 56)
    print(f"  Diretório: {raiz}")
    print(f"  Extensões:  {', '.join(sorted(EXTENSOES_CODIGO))}")
    print("-" * 56)

    arquivos, totais = varrer_diretorio(raiz)

    if not arquivos:
        print("  Nenhum arquivo de código encontrado.")
        sys.exit(0)

    # Resumo por extensão
    por_ext = agrupar_por_extensao(arquivos)
    print("\n  Por tipo de arquivo:")
    for ext in sorted(por_ext):
        d = por_ext[ext]
        print(f"    {ext:6}  {d['arquivos']:3} arquivo(s)  →  {d['total']:>7,} linhas ({d['nao_vazias']:,} não vazias)")

    # Top 10 maiores arquivos
    print("\n  Maiores arquivos:")
    top = sorted(arquivos, key=lambda a: a["total"], reverse=True)[:10]
    for i, arq in enumerate(top, 1):
        print(f"    {i:2}. {arq['total']:>6,} linhas  {arq['caminho']}")

    # Total geral
    print("\n" + "=" * 56)
    print(f"  Arquivos analisados : {totais['arquivos']}")
    print(f"  Linhas totais       : {totais['total']:,}")
    print(f"  Linhas não vazias   : {totais['nao_vazias']:,}")
    print(f"  Linhas em branco    : {totais['vazias']:,}")
    print("=" * 56)


if __name__ == "__main__":
    main()