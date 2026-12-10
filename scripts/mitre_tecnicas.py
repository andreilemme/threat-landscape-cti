#!/usr/bin/env python3
"""Consulta tecnicas do MITRE ATT&CK Enterprise por tatica.

Baixa o bundle STIX publico do MITRE (repositorio mitre/cti, no GitHub)
e lista as tecnicas de uma tatica, com ID, nome e descricao curta.

Uso:
    python3 mitre_tecnicas.py --tatica initial-access
    python3 mitre_tecnicas.py --tatica credential-access --limite 10
    python3 mitre_tecnicas.py --listar-taticas

Requer: requests (pip install requests).
"""

import argparse
import sys

try:
    import requests
except ImportError:
    print("[!] Instale o requests: pip install requests")
    sys.exit(1)

URL = ("https://raw.githubusercontent.com/mitre/cti/master/"
       "enterprise-attack/enterprise-attack.json")


def carregar_bundle():
    resposta = requests.get(URL, timeout=60)
    resposta.raise_for_status()
    return resposta.json()


def listar_taticas(bundle):
    taticas = {}
    for obj in bundle["objects"]:
        if obj.get("type") != "x-mitre-tactic":
            continue
        nome = obj["name"]
        curto = obj.get("x_mitre_shortname", nome)
        taticas[curto] = nome
    return taticas


def listar_tecnicas(bundle, tatica, limite):
    taticas = listar_taticas(bundle)
    if tatica not in taticas:
        print(f"[!] Tatica desconhecida: {tatica}")
        print("Taticas disponiveis:")
        for curto, nome in sorted(taticas.items()):
            print(f"  {curto:22s} {nome}")
        sys.exit(1)

    encontradas = []
    for obj in bundle["objects"]:
        if obj.get("type") != "attack-pattern":
            continue
        if obj.get("revoked") or obj.get("x_mitre_deprecated"):
            continue
        for fase in obj.get("kill_chain_phases", []):
            if fase.get("phase_name") == tatica:
                refs = [r for r in obj.get("external_references", [])
                        if r.get("source_name") == "mitre-attack"]
                codigo = refs[0]["external_id"] if refs else "?"
                encontradas.append((codigo, obj["name"],
                                    obj.get("description", "")[:160]))
                break

    encontradas.sort()
    print(f"\nTatica: {taticas[tatica]} ({tatica}) — "
          f"{len(encontradas)} tecnicas\n")
    for codigo, nome, descricao in encontradas[:limite]:
        print(f"{codigo:10s} {nome}")
        print(f"{'':10s} {descricao}...\n")


def main():
    parser = argparse.ArgumentParser(
        description="Lista tecnicas do MITRE ATT&CK por tatica.")
    parser.add_argument("--tatica", default="initial-access",
                        help="nome curto da tatica (ex.: initial-access)")
    parser.add_argument("--limite", type=int, default=20,
                        help="maximo de tecnicas exibidas")
    parser.add_argument("--listar-taticas", action="store_true",
                        help="lista todas as taticas")
    args = parser.parse_args()

    bundle = carregar_bundle()
    if args.listar_taticas:
        for curto, nome in sorted(listar_taticas(bundle).items()):
            print(f"{curto:22s} {nome}")
        return
    listar_tecnicas(bundle, args.tatica, args.limite)


if __name__ == "__main__":
    main()
