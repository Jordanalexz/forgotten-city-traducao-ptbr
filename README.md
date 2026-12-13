# The Forgotten City — Tradução PT-BR (não oficial)

Tradução de fã, em **português do Brasil**, dos textos de **The Forgotten City** (PC).

> [!NOTE]
> Projeto independente, sem vínculo com a Modern Storyteller ou a Dear Villagers. Você precisa ter o jogo original. Esta página não distribui nenhum arquivo do jogo além da tradução.

## O que está traduzido

Todos os **6.845 textos** do arquivo de textos do jogo: diálogos, legendas, menus, opções, notas, inscrições, dicas e conquistas.

Ficam como no original os nomes de pessoas, os números e as falas em latim (são em latim também no jogo em inglês).

### O que não está traduzido

- **Dublagem:** as vozes continuam em inglês.
- **Texto desenhado em texturas**, como placas e letreiros que fazem parte da imagem.

## Instalação

1. Baixe o arquivo `zzz_TraducaoPTBR_P.pak` mais recente em [**Releases**](../../releases).
2. Coloque o arquivo na pasta `Paks` do jogo:
   ```text
   <pasta do jogo>\ModernStoryteller01\Content\Paks\
   ```
   A pasta já tem os arquivos `pakchunk0-WindowsNoEditor.pak` e `pakchunk1-WindowsNoEditor.pak`. **Não substitua nenhum deles.**
3. Abra o jogo com o idioma em **English**. A tradução ocupa o lugar do inglês.

### Desinstalar

Apague o `zzz_TraducaoPTBR_P.pak` da pasta `Paks`. Nenhum arquivo original do jogo é alterado.

## Decisões de tradução

- O tratamento é "você".
- O jogador escolhe o gênero do personagem, então as falas evitam concordância de gênero com o jogador sempre que possível.
- Nomes de pessoas ficam no original (Sentius, Galerius, Al...). Deuses, mitologia e figuras históricas usam a forma usual em português (Plutão, Júpiter, Caronte, Sêneca...).
- "The Golden Rule" virou **a Regra de Ouro**, e "The many shall suffer for the sins of the one", **"Muitos sofrerão pelos pecados de um só."**

O guia de estilo e o glossário completos estão em [`docs/GLOSSARIO.md`](docs/GLOSSARIO.md).

## Encontrou um erro?

Abra uma [Issue](../../issues) com:
- o texto como aparece no jogo, de preferência com uma captura de tela
- onde ele aparece (diálogo, menu, nota...)
- a correção sugerida

## Para quem quer gerar ou corrigir a tradução

As traduções ficam em [`traducao/ptbr.json`](traducao/ptbr.json): cada número identifica um texto do jogo, e o valor é o texto em português. O texto original em inglês não está no repositório. Ele é lido do seu próprio jogo.

Requisito: Python 3.10+, sem bibliotecas extras.

```bash
python scripts/build.py "<pasta do jogo>"
```

O script lê o arquivo de textos em inglês de dentro do `pakchunk0-WindowsNoEditor.pak`, aplica as traduções e grava `zzz_TraducaoPTBR_P.pak` na raiz do repositório.

Ao corrigir uma tradução, preserve as tags (`<gold>…</>`, `<latin>…</>`, `<input id="…"/>`), as variáveis (`{player}`, `{0}`...) e as quebras de linha (`\r\n`).

## Licença

O código em `scripts/` está sob a licença MIT (veja [LICENSE](LICENSE)). The Forgotten City é marca de seus respectivos donos. Todos os direitos sobre o jogo e seu conteúdo original pertencem a eles.
