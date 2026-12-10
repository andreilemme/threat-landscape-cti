# Indicadores (IOCs)

Os IOCs deste repositório são **exemplos históricos e públicos**, incluídos
apenas para demonstrar o formato e o fluxo de trabalho. Não use esta lista
como bloqueio em produção — ela é pequena, desatualizada por definição, e
domínios/IPs podem ser reutilizados por terceiros com o tempo.

## Formato

`iocs-exemplo.csv` segue o padrão: `tipo,valor,ameaca,fonte,observacao`.

| Tipo | Descrição |
|---|---|
| `domain` | Domínio associado a campanha conhecida |
| `ip` | Endereço IP de C2 ou exfiltração |
| `hash_sha256` | Hash de amostra conhecida |
| `url` | URL de distribuição ou C2 |

## Exemplo incluído

O arquivo traz um único indicador histórico e público, o domínio
kill-switch do WannaCry (2017) — `iuqerfsodp9ifjaposdfjhgosurijfaewrwergwea.com`.
Ele ficou famoso porque registrar esse domínio interrompeu a propagação do
ransomware. Está aqui como exemplo documentado, não como indicador ativo.

## Coletando IOCs reais

Para alimentar um SOC de verdade, use feeds públicos (AbuseIPDB, VirusTotal,
AlienVault OTX, CISA) e valide cada indicador antes de bloquear: confirme a
fonte, a data da observação e se o indicador ainda é malicioso. Um IOC sem
contexto e sem data é ruído.
