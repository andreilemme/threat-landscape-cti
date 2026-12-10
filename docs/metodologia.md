# Metodologia

## Objetivo

Manter um panorama atualizado das ameaças mais relevantes para empresas
brasileiras, com foco no que um SOC júnior precisa detectar e priorizar.

## Fontes

Fontes públicas, consultadas regularmente:

| Fonte | O que entrega |
|---|---|
| MITRE ATT&CK | Técnicas, táticas e procedimentos (TTPs) de adversários |
| CISA (alertas e advisories) | Vulnerabilidades exploradas e campanhas ativas |
| Relatórios públicos de segurança | Tendências de ransomware, phishing e infostealers |
| Feeds públicos de IOCs | Indicadores (domínios, IPs, hashes) de campanhas conhecidas |
| CVE / NVD | Vulnerabilidades e severidade (CVSS) |

Nenhuma fonte paga e nenhum dado interno é usado.

## Ciclo de CTI aplicado

1. **Coleta** — buscar nas fontes acima o que mudou desde a última revisão
   (novas campanhas, CVEs exploradas, técnicas em alta).
2. **Análise** — mapear cada achado em táticas e técnicas do MITRE ATT&CK e
   avaliar a relevância para o ambiente (o que se aplica a empresas com
   e-mail corporativo, VPN, AD e endpoints Windows, por exemplo).
3. **Priorização** — ordenar por probabilidade × impacto. Um ransomware com
   acesso inicial por phishing tem prioridade alta; uma técnica exótica sem
   casos no Brasil, baixa.
4. **Produção** — atualizar `docs/panorama-ameacas.md` e os IOCs, e derivar
   sugestões de detecção (regras de SIEM, alertas de EDR, bloqueios).
5. **Disseminação** — o relatório final é o próprio repositório: qualquer
   analista pode ler o panorama e aplicar as detecções.

## Critérios de qualidade

- Toda afirmação de campanha ou técnica tem fonte pública citada.
- IOCs de exemplo são históricos e identificados como tal — nunca inventar
  hash, domínio ou IP e apresentar como real.
- O panorama é revisado periodicamente; informações desatualizadas são
  removidas, não mantidas como se fossem atuais.
