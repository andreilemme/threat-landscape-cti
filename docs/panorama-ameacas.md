# Panorama de ameaças

Panorama das ameaças mais relevantes para empresas brasileiras, com foco no
que um SOC precisa detectar. As técnicas usam os IDs do MITRE ATT&CK
Enterprise. Revisar periodicamente conforme `docs/metodologia.md`.

## 1. Ransomware (dupla extorsão)

Grupos de ransomware operam com o modelo de dupla extorsão: criptografam os
dados e ameaçam vazar o que foi exfiltrado. O acesso inicial costuma vir de
phishing, serviços remotos expostos ou exploração de vulnerabilidades.

| Fase | Técnicas MITRE ATT&CK |
|---|---|
| Acesso inicial | T1566 Phishing, T1133 External Remote Services, T1190 Exploit Public-Facing Application |
| Execução | T1059 Command and Scripting Interpreter |
| Persistência | T1078 Valid Accounts, T1136 Create Account |
| Exfiltração | T1041 Exfiltration Over C2 Channel, T1567 Exfiltration Over Web Service |
| Impacto | T1486 Data Encrypted for Impact, T1490 Inhibit System Recovery |

**Detecção (exemplos):** alerta de volume anormal de escrita/renomeação de
arquivos; `vssadmin delete shadows` ou `bcdedit` em endpoint; conexões para
domínios recém-registrados; exfiltração de volume alto para destino externo.

## 2. Phishing e BEC (Business Email Compromise)

E-mails falsos para roubo de credenciais ou fraude financeira, muitas vezes
com páginas de login clonadas e domínios parecidos com os legítimos
(typosquatting).

| Fase | Técnicas MITRE ATT&CK |
|---|---|
| Acesso inicial | T1566.001 Spearphishing Attachment, T1566.002 Spearphishing Link |
| Roubo de credenciais | T1110 Brute Force, T1555 Credentials from Password Stores |
| Uso da conta | T1078 Valid Accounts |

**Detecção (exemplos):** login de local ou dispositivo incomum após
phishing; regra de caixa de entrada criada no e-mail; encaminhamento
automático para endereço externo; MFA fatigue (várias aprovações em sequência).

## 3. Infostealers

Malwares que roubam credenciais, cookies de sessão e dados de navegador e
enviam para o atacante. As credenciais roubadas alimentam acessos posteriores
e vazamentos.

| Fase | Técnicas MITRE ATT&CK |
|---|---|
| Acesso inicial | T1566 Phishing, T1204 User Execution |
| Coleta | T1555 Credentials from Password Stores, T1539 Steal Web Session Cookie |
| Exfiltração | T1041 Exfiltration Over C2 Channel |

**Detecção (exemplos):** processo desconhecido acessando bancos de dados de
credenciais do navegador; POST para domínio suspeito logo após execução;
credenciais da empresa aparecendo em vazamentos públicos.

## 4. Exploração de vulnerabilidades

Serviços expostos à internet (VPN, e-mail, RDP, aplicações web) com falhas
conhecidas e sem correção são porta de entrada recorrente.

| Fase | Técnicas MITRE ATT&CK |
|---|---|
| Acesso inicial | T1190 Exploit Public-Facing Application, T1133 External Remote Services |
| Escalação | T1068 Exploitation for Privilege Escalation |

**Detecção (exemplos):** monitorar CVEs com exploração ativa (CISA KEV) nos
ativos expostos; alerta de requisições anômalas em serviços públicos;
processo-filho suspeito de serviço web.

## 5. Acesso por credenciais válidas

Credenciais fracas, reutilizadas ou vazadas permitem acesso sem malware —
o atacante simplesmente entra com login e senha válidos.

| Fase | Técnicas MITRE ATT&CK |
|---|---|
| Acesso inicial | T1078 Valid Accounts, T1110.004 Credential Stuffing |
| Persistência | T1136 Create Account |

**Detecção (exemplos):** logins fora do horário padrão; primeiro acesso de
um usuário em um ativo novo; falha seguida de sucesso (spraying); conta
dormente que volta a ser usada.
