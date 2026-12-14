# Ransomware no Brasil em 2026

Seção datada, adicionada em 14/12/2026, com dados públicos do relatório
Brandefense Brazil: Cyber Threat Landscape Report 2026 e leitura defensiva
para SOC. Nenhum dado interno de empregador é usado aqui.

## Os números

- **206 listings** de ransomware associados ao Brasil registrados pela
  Ransompedia na janela de 2026 (1 de janeiro a 22 de novembro de 2026),
  distribuídos em 55 rótulos de grupos.
- **160 listings** em todo o ano de 2025, para comparação.
- Os três grupos mais citados, **Thegentlemen, Lockbit5 e INC Ransom**,
  somam **72 listings, ou 35,0%** do total da janela de 2026. As outras
  134 listings pertencem a 52 rótulos.

## Como ler esses números

- Cada listing registra uma alegação de extorsão publicada pelo grupo. Não
  é confirmação de invasão, de criptografia ou de pagamento.
- A janela de 2026 é parcial (até 22 de novembro) e a de 2025 cobre o ano
  inteiro. Não é uma taxa de crescimento anual em períodos equivalentes.
- A visibilidade está espalhada: nenhum grupo domina sozinho, e mais de
  60% das listings vêm de fora dos três mais citados. Para defesa, isso
  significa que acompanhar só os grupos famosos deixa a maior parte do
  ruído de fora.

## Leitura defensiva para SOC

O que esse cenário pede de uma operação de detecção e resposta:

1. **Identidade primeiro.** Com extorsão em alta, credencial válida virou
   a porta de entrada mais barata. MFA em tudo que é remoto, alerta para
   login impossível e revisão de contas dormentes valem mais que qualquer
   IOC isolado.
2. **Serviços remotos expostos sob vigilância.** VPN, RDP e painéis de
   gestão sem MFA continuam sendo alvo direto. Inventário do que está
   exposto e patch em dia reduzem a superfície que os grupos exploram.
3. **Detecção de comportamento, não só de assinatura.** Com 55 rótulos
   ativos, hash e domínio mudam rápido. Regras por comportamento, como
   deleção de shadow copies, criptografia em massa de arquivos e
   exfiltração incomum, sobrevivem à troca de grupo.
4. **Backup testado e isolado.** A dupla extorsão aposta que a vítima não
   consegue restaurar. Backup offline ou imutável, com restauração
   testada, muda a negociação e a continuidade.
5. **Triagem rápida de alegações.** Quando um nome aparece em site de
   vazamento, o relógio já está correndo. Ter um roteiro de validação,
   contenção e comunicação pronto antes do incidente encurta a resposta.

## Fonte

Brandefense, Brazil: Cyber Threat Landscape Report 2026, edição pública
(TLP:CLEAR), dados da Ransompedia com corte em 22/11/2026.
https://brandefense.io/odin-research/country-reports/brazil-2026/
Edição em português:
https://brandefense.io/odin-research/country-reports/brazil-2026-pt/
Consulta realizada em 14/12/2026.
