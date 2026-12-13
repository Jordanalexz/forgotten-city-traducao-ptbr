# Tradução PT-BR — The Forgotten City (guia comum)

Jogo: mistério com viagem no tempo. O protagonista (o jogador) é um viajante dos dias atuais que
cai numa cidade romana subterrânea presa num loop temporal. Todos ali obedecem à "Regra de Ouro":
se uma pessoa pecar, todos morrem ("os muitos sofrerão pelos pecados de um"). O jogador escolhe
nome e tipo de corpo (gênero) — portanto o gênero do jogador é DESCONHECIDO.

## Estilo
- Português brasileiro natural, fluido, como legenda profissional de jogo. Não traduza palavra por
  palavra; mantenha tom, humor, ironia, nível de formalidade e intensidade de palavrões.
- Tratamento: "você" (padrão em todo o jogo). Deuses e textos solenes/inscrições podem soar mais
  elevados, mas mantenha "você" salvo em fórmulas religiosas óbvias.
- Gênero do JOGADOR: evite concordância de gênero ao falar com/sobre o jogador (reformule:
  "Que bom que você chegou" em vez de "Que bom que você está vivo"; "pessoa estranha", "forasteiro" só
  se inevitável). Se for realmente impossível, use masculino.
- Mantenha comprimento parecido (são legendas e botões).
- Falas que começam/terminam com espaço, reticências ou travessão: preserve essas bordas.

## Marcação — preservar EXATAMENTE
- Tags: `<gold>…</>`, `<golddimmed>…</>`, `<goldlarge>…</>`, `<latin>…</>`, `<Latin>…</>`,
  `<input id="…"/>`, `<mask=…>…</mask=…>`. Traduza o texto dentro das tags (menos `<latin>`).
- Variáveis `{player}`, `{name}`, `{0}`, `{SaveGame}`, etc.: manter idênticas. Exceção: `{pronoun}`
  (vira him/her em inglês) pode ser removida reformulando a frase
  (ex.: "Melhor tentar falar com {name} mais tarde.").
- Quebras de linha: mesma quantidade de `\r\n` que o original, nas mesmas posições lógicas.
- Espaços não separáveis ( ) mantidos.
- Texto dentro de `<latin>…</>` FICA em latim. "Salve" (saudação) fica "Salve".

## Termos fixos
| Inglês | PT-BR |
|---|---|
| The Golden Rule | A Regra de Ouro (minúscula "a" no meio da frase: "quebrar a Regra de Ouro") |
| "The many shall suffer for the sins of the one." | "Muitos sofrerão pelos pecados de um só." |
| Magistrate | Magistrado |
| Underworld | Submundo |
| (Lie) / (Bluff) / (Threaten) / (Persuade) | (Mentira) / (Blefe) / (Ameaçar) / (Persuadir) |
| Archaeologist insight: | Conhecimento de arqueólogo: |
| Tip: | Dica: |
| Great Temple / Temple / Shrine | Grande Templo / Templo / Santuário |
| Forum / Slum / Villa / Tavern / Palace / Baths | Fórum / Cortiço / Villa / Taverna / Palácio / Termas |
| Class / Duty / Quarters / Notes | Classe / Função / Moradia / Notas |
| Commoner / Patrician / Foreigner | Plebeu (Plebeia) / Patrício (Patrícia) / Estrangeiro (Estrangeira) |
| Vestal Priestess / Priestess / Oracle | Sacerdotisa Vestal / Sacerdotisa / Oráculo |
| Emperor / Empire / Legion / Legionary / Decurion | Imperador / Império / Legião / Legionário / Decurião |
| Statue / Golden statue / Plaque / Obelisk / Mosaic | Estátua / Estátua dourada / Placa / Obelisco / Mosaico |
| Portal | Portal |
| Stranger (nome padrão) | Forasteiro |
| Goose | Ganso |
| PRESENT DAY / ONE YEAR LATER | DIAS ATUAIS / UM ANO DEPOIS |

Nomes de PESSOAS do jogo NÃO se traduzem: Sentius, Sentilla, Sentia, Galerius, Malleolus, Duli,
Duilius, Ulpius, Iulia, Khabash, Equitia, Domitius, Al, Al Worth, Quinctius, Aurelia, Desius,
Lucretia, Naevia, Rufius, Horatius, Georgius, Livia, Claudia, Kherty, Fabia, Octavia, Karen, Tabal,
Vergil, Hannibal, Pompeius, Decius, Galatea, Kharon, Gabriella, Philemon/Baucis (personagens).

Deuses, mitologia, lugares e figuras históricas: forma portuguesa usual.
Pluto→Plutão, Proserpina→Prosérpina, Jupiter→Júpiter, Apollo→Apolo, Mars→Marte, Venus→Vênus,
Mercury→Mercúrio, Hercules→Hércules, Charon→Caronte, Persephone→Perséfone, Demeter→Deméter,
Hades→Hades, Osiris→Osíris, Isis→Ísis, Anubis→Anúbis, Elysium→Elísio (Campos Elísios),
Tartarus→Tártaro, Styx→Estige, Sisyphus→Sísifo, Tantalus→Tântalo, Ixion→Íxion, Orpheus→Orfeu,
Prometheus→Prometeu, Theseus→Teseu, Aeneas→Eneias, Furies→Fúrias, Fates→Parcas, Nemesis→Nêmesis,
Pygmalion→Pigmalião, Medusa, Minerva, Diana, Vesta, Fortuna, Dis, Duat, Ammit, Nergal, Ereshkigal.
Rome→Roma, Tiber→Tibre, Egypt→Egito, Greece→Grécia, Sumer→Suméria, Seneca→Sêneca, Ovid→Ovídio,
Herodotus→Heródoto, Nero→Nero, Rotterdam→Roterdã, The Netherlands→Holanda.
