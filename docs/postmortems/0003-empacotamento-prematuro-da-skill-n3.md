# Postmortem 0003 — Empacotamento prematuro da skill N3

**Data:** 2026-08-13

Esperávamos tornar a skill v0.2 portátil. A tentativa copiou a spec inteira, adicionou manifesto de hashes e criou um script de sincronização antes de existir uma necessidade determinística comprovada.

A causa foi tratar portabilidade como requisito de implementação, embora o objetivo atual fosse semântico: orientar um agente a construir e entregar o N3. Isso aumentou o mecanismo sem melhorar o comportamento esperado da skill.

A correção foi remover o pacote, o manifesto e o script. A v0.2 passa a conter apenas objetivo, entradas, etapas, métodos injetados e validações.

Regra daqui em diante: recurso auxiliar só entra quando uma bancada demonstrar que instrução semântica é insuficiente ou inconsistente.
