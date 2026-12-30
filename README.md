# giovanipm.github.io

Site pessoal de Giovani Perotto Mesquita, publicado pelo GitHub Pages em **<https://giovanipm.github.io/>**.

Reúne tutoriais, artigos, entrevistas, ferramentas e jogos que rodam direto no navegador. O padrão do site é oferecer cada página em quatro idiomas: português, inglês, italiano e espanhol.

## O que há no site

| Página | Conteúdo |
|---|---|
| [Início](https://giovanipm.github.io/) | Apresentação |
| [Sobre](https://giovanipm.github.io/about.html) | Quem sou |
| [Currículo](https://giovanipm.github.io/resume.html) | Experiência e formação |
| [Projetos](https://giovanipm.github.io/projects.html) | Índice de todo o conteúdo, com filtro por área |
| [Contato](https://giovanipm.github.io/contact.html) | Como falar comigo |

Áreas do índice: projetos, TKE, agilidade, qualidade, análise, modelagem, dados, JD Edwards, InterSystems IRIS, ferramentas, finanças, artigos, jogos e entrevistas.

O idioma é escolhido pelo menu ou pelo final do endereço: sem nada para português, `#en`, `#it` ou `#es`.

## Como é feito

- HTML, CSS e JavaScript puros, sem build e sem framework.
- Cada página carrega o próprio CSS e JavaScript.
- Os diagramas são SVG, um arquivo por idioma, em `rc_images/`.
- Tema claro e escuro.
- Revisado e formatado usando Anthropic Claude.

As convenções de estrutura, idiomas, visual e testes estão em [CLAUDE.md](CLAUDE.md).

## Organização

| Caminho | Conteúdo |
|---|---|
| `PascalCase.html` | Tutoriais, artigos, entrevistas e jogos |
| `kebab-case.html` | Aplicativos de ferramenta |
| `rc_images/` | Figuras e capturas de tela |
| `ciclo-sprint/` | Arquivos de exemplo do tutorial de ciclo de sprint |
| `proxy-jira.py`, `proxy-jira.bat` | Proxy local do app que leva a planilha ao Jira |

## Rodar no computador

Clone o repositório e sirva a pasta:

```bash
git clone https://github.com/GiovaniPM/giovanipm.github.io.git
cd giovanipm.github.io
python -m http.server 8000
```

Depois abra <http://localhost:8000/>. A maioria das páginas também abre direto do arquivo.

## Outros projetos de código

- [JDMn](https://github.com/GiovaniPM/JDMn): implementação leve do padrão DMN para regras de decisão.
- [Steganografy](https://github.com/GiovaniPM/Steganografy): esconde mensagens de texto em imagens bitmap.
- [Dona Areia](https://github.com/GiovaniPM/DonaAreia): assistente de voz em português para Windows.
- [Batalha Naval Delphi](https://github.com/GiovaniPM/BatalhaNavalDelphi): porte do jogo Batalha Naval para Delphi 12.
