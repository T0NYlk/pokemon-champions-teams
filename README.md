# Pokémon Champions: base para montar times (Ranked Doubles)

*[English version](README.en.md)*

Base de dados completa e sempre atualizada do **Pokémon Champions** (regulação atual do VGC/ranked Doubles), feita para montar times com o Claude sem erros do tipo "Incineroar tem Knock Off".

## O que tem aqui

| Pasta/arquivo | Conteúdo | Como atualiza |
|---|---|---|
| `data/pokemon/` | Uma ficha por Pokémon legal: tipos, stats, velocidades no nível 50, habilidades, Megas, **todos** os golpes (com poder, precisão, PP do Champions) e os golpes de Doubles que ele **não** aprende | Automático, toda segunda |
| `data/learnsets-compact.md` | Todos os golpes de todos os Pokémon, uma linha cada | Automático |
| `data/move-learners.md` | Quem aprende cada golpe | Automático |
| `data/pokemon-index.md` | Lista de Pokémon e Megas legais | Automático |
| `data/moves.md`, `items.md`, `abilities.md` | Valores e textos do Champions | Automático |
| `data/champions-changes.md` | O que é diferente de Scarlet/Violet | Automático |
| `data/speed-tiers.md` | Velocidades no nível 50 | Automático |
| `meta/uso-showdown.md` | Uso, itens, golpes, spreads e parceiros mais comuns no Showdown | Automático, mensal |
| `meta/meta-atual.md`, `meta/patches.md` | Análise do meta e histórico de patches | Claude, mensal |
| `meta/torneios-limitless.md` | Uso e vitória em torneios online MD3 (`scripts/meta_limitless.py`) | Claude, antes de torneio |
| `torneios/` | Filtros, matriz de avaliação de torneio e plano | Claude, quando algo muda |
| `times/` | Um documento completo (estilo Cybertron) para cada time finalizado | Claude, quando o time fica pronto |
| `calc/` | Calculadora de dano, otimizador de spread e conferência de set (`checar`: o Pokémon aprende o golpe? aceita o time colado do Showdown ou PokéSynergy), counters do meta (`respostas`), com o motor oficial do Smogon/Showdown em modo Champions | Automático, toda segunda |
| `docs/` | Regras, mecânicas, modelo de apresentação de time, tipos de pedido, fundamentos | Manual |
| `INSTRUCOES-DO-PROJETO.md` | Texto das instruções do Projeto no claude.ai | Manual |

## De onde vêm os dados

- **Pokémon Showdown** (módulo `champions`): learnsets, legalidade por regulação, golpes e habilidades alterados no Champions. É o mesmo motor usado pelas calculadoras e pelo Showdown. Os arquivos são lidos como dados; nenhum código é executado.
- **Smogon stats** (smogon.com/stats): uso mensal no Showdown.
- **Serebii, Pikalytics e notas oficiais**: conferência e análise do meta (revisão mensal).

Conferência feita em 05/12/2026: os learnsets bateram 100% com o Champions Pokédex do Serebii nos Pokémon testados.

## Atualização

- **Toda segunda-feira** o GitHub Actions baixa o Showdown, regenera `data/` e `meta/uso-showdown.md`, faz commit se algo mudou e reconfere todos os times de `times/`. Se um time deixou de valer, a execução falha e o GitHub avisa por e-mail. Não gasta nada do Claude. Para rodar na hora: aba **Actions** → *Atualizar dados do Champions* → **Run workflow**.
- **Uma vez por mês** uma tarefa do Claude revisa `meta/meta-atual.md`, `meta/patches.md` e `meta/nucleos.json`, seguindo a seção *Revisão mensal do meta* do `CLAUDE.md`.

O jogo muda de regulação a cada ~3 meses (patch grande x.y.0) e tem patches de correção entre elas. O Showdown costuma aplicar as mudanças em horas, então a base fica atualizada em até uma semana.

## Licença

Projeto de fã, gratuito e sem fins lucrativos. O código está sob a [PolyForm Noncommercial 1.0.0](LICENSE) e os textos e times sob a [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br): pode usar, estudar e adaptar para uso próprio, citando a fonte, mas não vender nem usar em produto ou serviço pago. Os dados de `data/` vêm do Pokémon Showdown e a calculadora usa o motor do Smogon, ambos sob licença MIT. Detalhes em [NOTICE.md](NOTICE.md).
