from datetime import date, timedelta, datetime
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'schedule.json'

# Starting date: 22/05/2026
start = date(2026,5,22)
end = date(2026,12,31)

# Build a daily sequence (weekdays only) following the user's plan in order.
# Each inner list represents Mon-Fri tasks for that week, but we simply flatten
# them into a weekday sequence starting at start date.
weeks = [
    # Semana 1 (22/05 - 30/05) — adjusted
    [
        'Revisão rápida: Lambdas Parte 1 (aula 19.2 e 19.3)',
        'Lambdas Parte 1 completa + exercício (19.4 + 19.5)',
        'Lambdas Parte 2 — aulas 20.2 e 20.3',
        'Exercício Lambdas Parte 2 (20.4)',
        'Streams — aulas 21.1, 21.2, 21.3'
    ],
    # Semana 2 (02/06 - 06/06)
    [
        'Testes unitários + JUnit (22.1, 22.2)',
        'Cobertura de testes + exercício (22.3, 22.4)',
        'Mocks + TDD (23.1, 23.2)',
        'Exercício TDD (23.3)',
        'PROJETO 2 — Parte 1 (24.1, 24.2)'
    ],
    # Semana 3 (09/06 - 13/06)
    [
        'Finaliza Projeto 2 (24.3, 24.4)',
        'Banco de dados: PostgreSQL (25.1, 25.2, 25.3)',
        'SQL Parte 1 — DDL, DML, DQL (26.1, 26.2, 26.3)',
        'Exercício SQL Parte 1 (26.4)',
        'SQL Parte 2 — Indexes, FK, Joins (27.1, 27.2, 27.3, 27.4)'
    ],
    # Semana 4 (16/06 - 20/06)
    [
        'Exercício SQL Parte 2 (27.5)',
        'PROJETO 3 Parte 1 — Conexão Java/BD (28.1 a 28.3)',
        'PROJETO 3 — Testes com SQL (28.4, 28.5)',
        'Exercício Projeto 3 P1 (28.6)',
        'PROJETO 3 Parte 2 — (29.1, 29.2)'
    ],
    # Semana 5 (23/06 - 27/06)
    [
        'Testes de integração (29.3, 29.4, 29.5)',
        'ORM e JPA — conceito + Hibernate (30.1, 30.2, 30.3)',
        'Exercício ORM (30.4)',
        'Modelagem de entidades (31.1, 31.2, 31.3)',
        'Exercício Modelagem (31.4)'
    ],
    # Semana 6 (30/06 - 04/07)
    [
        'JPA Avançado — relacionamentos (32.1, 32.2)',
        'JPQL e Criteria (32.3, 32.4, 32.5)',
        'MongoDB — intro + exemplos (33.1, 33.2, 33.3)',
        'Exercício MongoDB (33.4)',
        'PROJETO 4 — Parte 1 (34.1, 34.2)'
    ],
    # Semana 7 (07/07 - 11/07)
    [
        'PROJETO 4 — Parte 2 (34.3, 34.4)',
        'Testes Parte 3 — multi-banco (35.1 a 35.4)',
        'Maven completo (36.1 a 36.5) + exercício',
        'Spring Boot — o que é + exemplos (39.1 a 39.4)',
        'Exercício Spring Boot (39.5)'
    ],
    # Semana 8 (14/07 - 18/07)
    [
        'Microserviços — teoria + código (40.1 a 40.4)',
        'Exercício microserviços (40.5)',
        'Criando microserviços (41.1, 41.2, 41.3)',
        'Exercício (41.4)',
        'Docker nos microserviços (42.2, 42.3, 42.4)'
    ],
    # Fase 2 — Semana 9 (21/07 - 25/07)
    [
        'BigO + Estruturas de dados P1 (1.1 a 1.3)',
        'Estruturas de dados P2 e P3 (1.4 a 1.6)',
        'Exercício + Recursividade (2.1)',
        'Programação dinâmica (2.2, 2.3)',
        'Backtracking + Algoritmos gulosos (3.1 a 3.4)'
    ],
    # Semana 10 (28/07 - 01/08)
    [
        'Código limpo (4.1, 4.2)',
        'Como e por que testar (5.1, 5.2)',
        'TDD avançado + Documentação (5.3, 5.4)',
        'Arquitetura: monólito vs microserviços (6.1 a 6.4)',
        'Exercício arquitetura (6.5)'
    ],
    # Semana 11 (04/08 - 08/08)
    [
        'Containers + Docker (7.1, 7.2)',
        'CI/CD — integração e entrega contínua (7.3, 7.4)',
        'Os 12 fatores (8.1 a 8.4)',
        'Construindo primeiro serviço — requisitos (9.1 a 9.5)',
        'Construindo serviço de animais (9.6 a 9.8)'
    ],
    # Semana 12 (11/08 - 15/08)
    [
        'Mensageria assíncrona — Filas (10.1, 10.2)',
        'Mensageria — Eventos (10.3, 10.4)',
        'Feature flags (10.5, 10.6)',
        'Observabilidade — logs e métricas (11.1, 11.2)',
        'Descoberta de serviços (11.3, 11.4)'
    ],
    # Semana 13 (18/08 - 22/08)
    [
        'API Gateways (11.5, 11.6)',
        'Consistência eventual P1 e P2 (12.1, 12.2)',
        'Consistência eventual P3 + CDN (12.3, 12.4)',
        'Domínios e contextos (13.1 a 13.3)',
        'Padrão de estrangulamento (13.4 a 13.6)'
    ],
    # Semana 14 (25/08 - 29/08)
    [
        'Estrangulamento P4 e P5 (13.7, 13.8)',
        '4 fases do design + Instagram (14.1, 14.2)',
        'System Design do Twitter (14.3)',
        'Projeto final — explicação (15.1)',
        'Projeto final — mão na massa (15.2)'
    ],
    # Semana 15 (01/09 - 05/09)
    [
        'Processo seletivo + entrevista de código (16.1, 16.2)',
        'Entrevista comportamental (16.3)',
        'Entrevista de arquitetura (16.4)',
        'Revisão geral Back-End',
        'DIA LIVRE — comemorar a fase back-end!'
    ],
    # Semana 16 (08/09 - 12/09) Fase 3
    [
        'Git: terminal, commits, logs (2.1, 2.2, 2.3)',
        'Git: branches, merge, GitHub (2.4, 2.5, 2.6, 2.7)',
        'HTML: estrutura, textos, containers (3.1, 3.2, 3.3)',
        'HTML: tabelas, formulários, mídias (3.4 a 3.8)',
        'Exercício HTML'
    ],
    # Semana 17 (15/09 - 19/09)
    [
        'CSS: sintaxe, seletores, box model (4.1, 4.2, 4.3)',
        'CSS: display, position, cores (4.4, 4.5, 4.6, 4.7)',
        'CSS: textos + exercício (4.8)',
        'PROJETO 1 — cabeçalho + seção sobre (5.1, 5.2, 5.3)',
        'Projeto 1 — formulário + deploy (5.4, 5.5)'
    ],
    # Semana 18 (22/09 - 26/09)
    [
        'JS: variáveis, tipos, arrays (6.1, 6.2, 6.3, 6.4)',
        'JS: laços, condicionais, funções (6.5, 6.6, 6.7)',
        'JS: escopo e closures + exercício (6.8)',
        'DOM: seleção de elementos (7.1, 7.2)',
        'DOM: formulários, eventos, estilos (7.3, 7.4, 7.5)'
    ],
    # Semana 19 (29/09 - 03/10)
    [
        'PROJETO 2 completo (8.1 a 8.5)',
        'CSS Responsivo: viewport, unidades, breakpoints (11.1 a 11.3)',
        'CSS Responsivo: Grid + layout fixo para responsivo (11.6, 11.7)',
        'Bootstrap: grid, tipografia, tabelas (12.1 a 12.4)',
        'Bootstrap: botões, forms, acordeão (12.5 a 12.9)'
    ],
    # Semana 20 (06/10 - 10/10)
    [
        'Bootstrap Avançado: cards, carousel, modal (13.1 a 13.4)',
        'Bootstrap: navbar, abas, toasts (13.5, 13.6, 13.7)',
        'PROJETO 3 — menu responsivo + carousel (14.1 a 14.3)',
        'Projeto 3 — seções cardápio + contato (14.4, 14.5, 14.6)',
        'SASS: sintaxe, variáveis, módulos (15.1 a 15.4)'
    ],
    # Semana 21 (13/10 - 17/10)
    [
        'SASS: mixins, funções (15.5, 15.6)',
        'ES6+: métodos de arrays + arrow functions (25.2, 25.3)',
        'ES6+: spread/rest + map/set (25.4, 25.5)',
        'ES6+: assíncrono + POO (25.6, 25.7)',
        'AJAX: fetch API + exceções (23.1, 23.2, 23.3, 23.4)'
    ],
    # Semana 22 (20/10 - 24/10)
    [
        'TypeScript: tipos básicos + funções (26.1, 26.2, 26.3)',
        'TypeScript: casting, tipos customizados (26.4, 26.5)',
        'TypeScript: POO + interfaces (26.6, 26.7)',
        'TypeScript: DOM + exercício (26.8)',
        'OOP com JavaScript (24.1 a 24.7)'
    ],
    # Semana 23 (27/10 - 31/10)
    [
        'React: JSX + componentes (28.1, 28.2)',
        'React: estado, eventos, useEffect (28.3, 28.4)',
        'React: listas + CSS Modules (28.5, 28.6)',
        'CSS in JS: Styled Components (29.1, 29.2, 29.3)',
        'Atomic Design + portfólio base (29.4 a 29.7)'
    ],
    # Semana 24 (03/11 - 07/11)
    [
        'Redux: conceito + toolkit (30.1 a 30.5)',
        'Redux: seletores, estado, RTK Query (30.6 a 30.8)',
        'PROJETO 5 Parte 1 — filtros + cards (31.1 a 31.5)',
        'Projeto 5 P1 — Redux configurado (31.6 a 31.9)',
        'PROJETO 5 Parte 2 — CRUD completo (32.1 a 32.5)'
    ],
    # Semana 25 (10/11 - 14/11)
    [
        'React Router + navegação (32.6, 32.7)',
        'Projeto 5 finalização (32.8, 32.9)',
        'Testes: React Testing Library (33.1, 33.2, 33.3)',
        'Testes com Redux + Mock Service Worker (33.4, 33.5, 33.6)',
        'Cypress E2E (34.1, 34.2, 34.3)'
    ],
    # Semana 26 (17/11 - 21/11)
    [
        'Projeto 6 P1 — estrutura + header (35.1, 35.2, 35.3)',
        'Projeto 6 P1 — componentização (35.4 a 35.7)',
        'Projeto 6 P2 — página de detalhes (36.1 a 36.3)',
        'Projeto 6 P2 — galeria + API (36.4, 36.8)',
        'Projeto 6 P3 — Redux + RTK Query (37.1, 37.2)'
    ],
    # Semana 27 (24/11 - 28/11) Fase 4
    [
        'Setup projeto + modelagem banco (To-Do API)',
        'Endpoints CRUD (POST, GET, PUT, DELETE)',
        'Validações + tratamento de exceções',
        'Testes unitários',
        'Deploy + README profissional'
    ],
    # Semana 28 (01/12 - 05/12)
    [
        'Setup React + TypeScript + estrutura',
        'Tela de listagem + criação de tarefas',
        'Integração com sua API (fetch/axios)',
        'Redux + filtros + responsividade',
        'Deploy no Vercel + README'
    ],
    # Semana 29 (08/12 - 12/12)
    [
        'Spring Security + JWT no back-end',
        'Endpoint de login + registro',
        'Proteção de rotas no React',
        'Tela de admin vs user',
        'Testes + deploy'
    ],
    # Semana 30 (15/12 - 19/12)
    [
        'Organizar repos do GitHub + README',
        'Criar/atualizar perfil do LinkedIn',
        'Escrever descrição dos projetos no LinkedIn',
        'Revisar os 3 projetos, corrigir bugs',
        'Simular entrevista (me manda as perguntas)'
    ],
    # Semana 31 (22/12 - 26/12)
    [
        'Revisão de algoritmos (BigO, estruturas de dados)',
        'Praticar 2-3 exercícios no LeetCode (easy)',
        '🎄 Natal — descansado é programador melhor',
        '🎄 Natal',
        'Planejamento 2027 — próximos passos'
    ],
    # Semana 32 (29/12 - 31/12) — partial week
    [
        'Review completo — o que aprendi, o que falta',
        'Atualizar currículo com as tecnologias aprendidas',
        '🎉 Virada do ano — você não é mais o mesmo programador de maio'
    ]
]

# Flatten weeks into a weekday sequence
daily_sequence = []
for wk in weeks:
    for t in wk:
        daily_sequence.append(t)

# Assign to weekdays from start to end
schedule = {}
cur = start
seq_i = 0
while cur <= end:
    if cur.weekday() < 5:  # Mon-Fri
        if seq_i < len(daily_sequence):
            schedule[cur.isoformat()] = [daily_sequence[seq_i]]
            seq_i += 1
        else:
            schedule[cur.isoformat()] = ["Revisão / Livre"]
    cur = cur + timedelta(days=1)

OUT.write_text(json.dumps(schedule, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'Gerado {OUT}')
