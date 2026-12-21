# Threat Landscape / CTI

Estudo pessoal de Threat Intelligence: levantamento do panorama de ameaças
relevante para empresas brasileiras, com mapeamento no MITRE ATT&CK,
indicadores (IOCs) e sugestões de detecção para SOC.

> No CPQD eu ajudava no Threat Landscape mensal apresentado pra gestores.
> Esse repo é a minha versão pessoal desse estudo, feita só com fontes
> públicas (MITRE ATT&CK, CISA, relatórios públicos de segurança), sem
> dado de empregador nenhum. Os IOCs de exemplo são históricos e públicos,
> e estão identificados como tal.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `docs/panorama-ameacas.md` | Panorama: as ameaças mais relevantes, com TTPs mapeadas no MITRE ATT&CK |
| `docs/ransomware-brasil-2026.md` | Ransomware no Brasil em 2026: números públicos do relatório Brandefense e leitura defensiva para SOC (atualizado em 14/12/2026) |
| `docs/metodologia.md` | Como o levantamento é feito: fontes, coleta, análise e priorização |
| `iocs/iocs-exemplo.csv` | Indicadores de exemplo (históricos e públicos) em formato CSV |
| `scripts/mitre_tecnicas.py` | Lista técnicas do MITRE ATT&CK Enterprise por tática |

## Ameaças cobertas

- **Ransomware**: dupla extorsão, acesso inicial por phishing e serviços remotos expostos
- **Phishing / BEC**: roubo de credenciais e fraude por e-mail corporativo
- **Infostealers**: roubo de credenciais e sessões de navegador
- **Exploração de vulnerabilidades**: serviços expostos e falhas sem correção
- **Acesso inicial via credenciais válidas**: brute force, credential stuffing e vazamentos

Cada ameaça está mapeada com as técnicas do MITRE ATT&CK correspondentes
em `docs/panorama-ameacas.md`.

## Como usar

1. Leia `docs/metodologia.md` para entender as fontes e o método.
2. Use `scripts/mitre_tecnicas.py` para consultar técnicas por tática:

```bash
pip install requests
python3 scripts/mitre_tecnicas.py --tatica initial-access
```

3. Adapte os IOCs e as sugestões de detecção ao seu ambiente: o arquivo
   `iocs/iocs-exemplo.csv` é um ponto de partida, não uma lista de bloqueio
   pronta para produção.

## Fontes

- MITRE ATT&CK: https://attack.mitre.org
- CISA: https://www.cisa.gov
- Relatórios públicos de fornecedores de segurança e de comunidades de CTI
  (ver `docs/metodologia.md`)
