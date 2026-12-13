---
title: Mega Drive Audio Converter
subtitle: Manual de uso — versão 0.12.0
description: Extrai a música de jogos de Mega Drive, de arcade (Capcom CPS1, Irem, Capcom, Konami, Neo Geo) e de Game Boy Advance, converte para o som do Sega Mega Drive e gera os arquivos XGM v1 (para jogos feitos no SGDK), VGM, projetos do Furnace e efeitos sonoros em código C.
note: Este manual explica o que o programa faz e cada função da janela: o que cada campo, opção e botão faz, e quando usar.
footer: Mega Drive Audio Converter 0.12.0 — Manual de uso
toc: Sumário
pdf_title: Mega Drive Audio Converter — Manual de uso
subject: Versão 0.12.0
---
# 1. O que o programa faz

O Mega Drive toca música com um chip de síntese FM (YM2612), um chip de ondas quadradas (PSG) e um canal que toca samples (PCM). O programa pega a música de outro sistema e a reescreve para esses chips, tentando deixá-la o mais parecida possível com a original.

A janela tem três abas e uma subtela de ferramentas:

- **Extração** — tira a música direto da ROM do jogo. Nos **jogos de Mega Drive** (.md, .bin, .gen, .smd), o próprio driver de som do jogo roda no 68000 e no Z80 emulados, e a música sai pronta (XGM, VGM, Furnace e prévia), sem conversão de chip. Em arcades Capcom CPS1 (.zip do MAME) e jogos de Game Boy Advance (.gba) que usam o motor de som da Nintendo, gera o MIDI (as notas) e o SoundFont .sf2 (os instrumentos), que seguem para a aba Conversão. Em Moon Patrol, Kung-Fu Master, Lode Runner, Ghosts 'n Goblins, Nemesis, The King of Fighters '94 a '98 e Garou: Mark of the Wolves (Neo Geo), a música sai **pronta para o Mega Drive** (XGM, VGM, Furnace e prévia), e os efeitos sonoros saem em código C.
- **Conversão** — transforma o MIDI + SF2 na música do Mega Drive: um arquivo XGM pronto para o jogo no SGDK, um VGM para ouvir em players, um projeto do Furnace (.fur) para editar e uma prévia em WAV. Também aceita MIDI + SF2 extraídos pelo GBA Mus Ripper e MIDIs comuns (General MIDI) sem SoundFont.
- **Catálogo Mega Drive** — lista de jogos de Mega Drive em que você marca o que funcionou no conversor (verde) e o que não funcionou (vermelho), e exporta um CSV com o resultado. Veja a seção 4.
- **Ferramentas** (menu Ferramentas → Conversores e efeitos…, Ctrl+T) — conversão direta de VGM (AY-3-8910 e YM2203), efeitos de chip em código C, efeitos e vozes em WAV para o SGDK e o banco de patches .tfi. Veja a seção 6.

## O que ele decide por você — e o que fica com você

<!-- cols: 0.32,0.68 -->
| **Tarefa** | **Quem faz** |
|---|---|
| Extrair as notas e os instrumentos da ROM | O programa (aba Extração). Você escolhe a ROM e as músicas. |
| Ler notas, volumes, pitch bend, vibrato e loop do MIDI | O programa. |
| Criar o som FM de cada instrumento (o “patch”) | Na CPS1 os timbres FM originais já vêm prontos. No GBA o programa propõe candidatos; você escolhe pelo ouvido e aprova (ou usa o rascunho automático e revisa depois). O aprovado fica guardado e serve para todas as músicas que usam o mesmo instrumento. |
| Jogos com saída direta (Irem, Ghosts 'n Goblins, Nemesis, Neo Geo) | O programa: o programa de som do jogo roda emulado (ou os scripts da ROM são interpretados) e o que ele toca é traduzido chip a chip. Não há patches para aprovar. Você escolhe os canais dos efeitos e, no Neo Geo, quanto as amostras podem pesar. |
| Jogos de Mega Drive | O programa: o driver de som do próprio jogo roda no 68000 e no Z80 emulados e o que ele toca vai direto, sem conversão. Num jogo sem perfil, a análise automática descobre a lista de músicas; você confere pelas prévias e marca o resultado no Catálogo. |
| Decidir quem toca no FM, no PSG ou no PCM | O programa, por importância: baixo e melodia primeiro; ecos e partes de apoio cedem lugar quando falta canal. Você escolhe se os canais FM são fixos por parte ou nota a nota (ou deixa no automático), os canais PCM e a mixagem. |
| Bateria | Vira samples PCM, nos canais que você liberar para a música. Opcional: chimbais e pratos no ruído do PSG. |
| Andamento | Igual ao original; opcional: travado na grade de 60 Hz para o ritmo não oscilar. |
| Loop | Lido do MIDI ou estimado; nas saídas diretas, achado pelo estado repetido da placa ou pela repetição das notas. Você confere a emenda e corrige se precisar. |
| Notas que não couberam | Nunca somem em silêncio: cada nota encurtada ou omitida aparece no relatório, com horário e motivo. |

## Palavras que aparecem no programa

<!-- cols: 0.22,0.78 -->
| **Termo** | **Significado** |
|---|---|
| FM / YM2612 | O chip de síntese do Mega Drive. 6 canais; faz quase todos os instrumentos. |
| PSG | O chip de ondas quadradas: 3 canais de nota + 1 de ruído. Só toca do A2 (~109 Hz) para cima. |
| PCM | Samples de 8 bits tocados pelo canal 6 do FM (o “DAC”). O driver XGM mistura até 4. |
| CPS1 / YM2151 / Oki | A placa de arcade da Capcom (Street Fighter II, Final Fight…). A música usa o YM2151, um chip FM primo do YM2612 (8 canais), e o Oki MSM6295, que toca as amostras. |
| AY-3-8910 / YM2203 | Chips de som de arcades e computadores dos anos 80. O AY é parente do PSG (ondas quadradas, ruído); o YM2203 tem 3 canais FM da mesma família do YM2612 e um AY embutido (SSG). |
| K005289 | Chip da Konami (Nemesis) com 2 vozes de tabela de onda de 32 passos. |
| Neo Geo / YM2610 | O chip do Neo Geo: 4 canais FM (família do YM2612), 3 de SSG, 6 de amostras ADPCM-A (bateria, efeitos) e 1 de ADPCM-B (amostra com altura variável). |
| Programa de som | O programa que roda no processador de som do arcade (um Z80) e toca a música. Nas saídas diretas ele roda emulado dentro do conversor. |
| Driver de som | O programa que toca a música dentro de um jogo de Mega Drive. Roda no Z80 (ex.: o SMPS da Sega) ou no 68000. |
| 68000 / Z80 | Os dois processadores do Mega Drive. O 68000 roda o jogo; o Z80 costuma cuidar do som. O conversor emula os dois. |
| Perfil (Mega Drive) | Arquivo .json que diz ao conversor onde fica o driver de som de um jogo e quais números são músicas. Vem pronto para vários jogos ou é criado pela análise automática. |
| Código do cartucho / checksum | A identificação gravada no cabeçalho da ROM (ex.: GM T-18063 -00, checksum 02F7). O checksum muda com qualquer byte alterado (tradução, patch de região). |
| Efeito de chip | Efeito sonoro feito pelos chips (tons e ruído), sem amostra. Sai como .c para o SGDK. |
| MP2k (Sappy) | O motor de som da Nintendo usado pela maioria dos jogos de GBA. |
| Patch | A receita de um som FM: algoritmo, feedback e os 4 operadores (afinação, volume, envelope). |
| Operador / portadora | Cada canal FM tem 4 operadores. As portadoras são os que você ouve; os outros modulam (dão o timbre). |
| Feedback | O operador 1 modulando a si mesmo. Deixa o som mais rico; alto demais vira chiado. |
| Detune | Desafinação fina de um operador, de −3 a +3 (alguns cents). |
| Biblioteca | A pasta com os patches FM aprovados. Um patch aprovado vale para todas as músicas que usam o mesmo instrumento. |
| Rascunho | Patch aprovado automaticamente pelo programa (⚡ Rascunho automático), para você revisar. |
| Patch travado | Patch gravado no projeto de uma música (.mdcproj): aprovar outros patches depois não muda essa música. |
| Ruído | O 4º canal do PSG: chiado (ruído branco). Bom para chimbal e prato. |
| Quadro | 1/60 de segundo. O XGM toca a música quadro a quadro. |
| Eco | Uma parte que repete outra alguns instantes depois, mais baixa. |
| Custo | Diferença medida entre o som FM e o original. Menor = mais parecido. Quem decide é o ouvido. |
| XGM / VGM | XGM v1: formato do driver de som do SGDK (vai no jogo). VGM: formato de registro para players. |
| Furnace / .fur | Tracker gratuito para chips de som. O .fur é um projeto dele, com patterns, instrumentos e amostras, que você pode abrir e editar. |

# 2. Passo a passo de uma música

**CPS1 e GBA** (passam pela aba Conversão):

<!-- cols: 0.05,0.22,0.73 -->
| **#** | **Onde** | **O que fazer** |
|---|---|---|
| 1 | Aba Extração | Escolha a ROM (.zip da CPS1 ou .gba), confira a lista de músicas e clique em **Extrair**. Escolha um MIDI em “Levar para a conversão” e clique em **Abrir na conversão →**. (Se você já tem MIDI + SF2, pule para o passo 2.) |
| 2 | Conversão — Arquivos | Confira o MIDI, o SF2, a biblioteca de patches, o banco de patches prontos (opcional) e a pasta de saída. Clique em **Abrir música**. |
| 3 | Aba 1 — Instrumentos | Para cada instrumento provisório: **Gerar candidatos**, ouvir os A/B e **Aprovar escolhido** (ou ✖ Recusar os ruins). Para adiantar, use ⚡ Rascunho automático e revise depois. Na CPS1 os instrumentos FM já aparecem como aprovado. |
| 4 | Aba 4 — Prévia | **Gerar prévia** e ouvir a música inteira. Se algum instrumento destoar, volte ao passo 3 e troque o patch. |
| 5 | Aba 2 — Arranjo | Se precisar, mude canais PCM, vibrato ou equilíbrio e clique em **Aplicar e refazer o arranjo**. Leia o relatório. |
| 6 | Aba 3 — Loop | Confira o loop. Se estiver ESTIMADO, use **Ouvir a emenda** e corrija o compasso. |
| 7 | Aba 4 — Exportação | Marque XGM, VGM e/ou Furnace e clique em **Exportar**. Use o .xgm no SGDK. |
| 8 | Menu Arquivo | **Salvar projeto** para guardar todas as escolhas desta música — inclusive os patches FM, que ficam travados no projeto. |
**Jogos com saída direta** (Irem, Ghosts 'n Goblins, Nemesis, Neo Geo):

<!-- cols: 0.05,0.29,0.66 -->
| **#** | **Onde** | **O que fazer** |
|---|---|---|
| 1 | Aba Extração | Escolha o .zip do jogo. A lista mostra músicas, efeitos e vozes. |
| 2 | Canais dos efeitos… / Opções do Neo Geo… | Opcional: escolha os canais de cada efeito (para efeitos que tocam juntos não se anularem) e, no Neo Geo, os canais PCM e o tamanho das amostras. |
| 3 | Extrair | Grava tudo pronto: pasta **musicas** (XGM, VGM, .fur, prévia), **efeitos** (.vgm, .c, prévia) e **vozes** (WAV para o rescomp). Não há aba Conversão nesse caminho. |
**Jogos de Mega Drive** (o driver de som do próprio jogo):

<!-- cols: 0.05,0.29,0.66 -->
| **#** | **Onde** | **O que fazer** |
|---|---|---|
| 1 | Aba Extração | Escolha a ROM (.md, .bin, .gen, .smd ou .zip). Com perfil, a lista de músicas aparece; sem perfil, aceite a **análise automática** (1 a 3 minutos). |
| 2 | Arquivos de cada música / Extrair | Marque o que quer gravar — XGM, VGM, Furnace (.fur) e/ou Prévia (.wav) — e clique em **Extrair**. |
| 3 | Prévias | Ouça as músicas. Números que não tocam nada são pulados (o registro avisa). |
| 4 | Aba Catálogo Mega Drive | Marque o jogo de verde (funciona) ou vermelho (não funciona). Se ele não for reconhecido, vincule a ROM ao jogo da lista. |
| 5 | Perfis do Mega Drive… | Opcional: salve o perfil para compartilhar com outras pessoas. |

> **Dica.** Nas músicas que passam pela Conversão, comece pela que tem mais instrumentos do jogo: os patches que você aprovar nela já ficam prontos para as outras.

# 3. Aba Extração

Funciona como um programa à parte: escolhe a ROM, as músicas e o que gerar, e grava tudo numa pasta. Na CPS1 e no GBA, no fim, manda a música escolhida para a aba Conversão; nos jogos com saída direta — inclusive os do próprio Mega Drive — a música já sai pronta.

## Quadro 1 — ROM do jogo

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Caminho da ROM | O arquivo ou a pasta do jogo. | CPS1: o .zip do MAME (ou uma pasta com as ROMs soltas). GBA: o .gba (ou um .zip com o .gba). Irem: mpatrol.zip, kungfum.zip, ldrun.zip. Capcom: gng.zip. Konami: nemesis.zip. Neo Geo: kof94.zip a kof98.zip e garou.zip (com o neogeo.zip na mesma pasta). Mega Drive: .md, .bin, .gen ou .smd (ou um .zip com uma delas). |
| Arquivo… / Pasta… | Abre o seletor de arquivo ou de pasta. Ao escolher, o jogo é reconhecido e já carrega. |  |
| Jogo CPS1 | Lista dos jogos CPS1 conhecidos. Na CPS1 o jogo é reconhecido pelo nome do zip. | Escolha aqui se o zip tiver outro nome. Nos outros fica vazio. |
| Carregar | Lê a ROM e preenche a lista de músicas. Ao lado aparece o resumo: plataforma, número de músicas e de efeitos. | Depois de mudar o jogo na lista. |

## Quadros 2 a 4 — Músicas, o que gerar e pasta de saída

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Lista de músicas | Tudo o que foi encontrado. CPS1: “Música 0A” (número em hexadecimal, como no jogo). GBA: “song001”. Saída direta: músicas, efeitos e vozes, com o número do comando de som. | Selecione várias com Ctrl ou Shift. |
| Todas / Nenhuma | Seleciona ou limpa a lista. |  |
| MIDI das músicas | Um .mid por música selecionada (CPS1 e GBA). | Sempre. |
| SoundFont (.sf2) | Os instrumentos do jogo, para a conversão e para ouvir em qualquer player. | Sempre (a conversão precisa dele). |
| Samples do Oki (.wav) — CPS1 | As amostras de bateria e vozes, em WAV. | Opcional. |
| Biblioteca de patches FM — CPS1 | Converte os timbres originais do YM2151 para o YM2612 e grava como patches já aprovados (pasta biblioteca_megadrive). | Deixe marcado: é o que faz os instrumentos FM da CPS1 saírem prontos na conversão. |
| Qualidade do SF2 (CPS1) | Completa: 3 amostras renderizadas por instrumento FM. Rápida: 1 amostra. | Completa, a não ser que esteja testando. |
| Repetições do loop (CPS1) | Quantas vezes o trecho em loop é tocado no MIDI (1 a 8). Os marcadores loopStart/loopEnd são gravados de qualquer jeito. | Padrão 2. |
| Canais dos efeitos… | Tabela com um efeito por linha e os canais que ele pode usar: tons 1–3 do PSG e FM 1–6. Mostra com quais efeitos cada um divide canal. Salvo por jogo. Veja abaixo. | Irem e Nemesis. Quando dois efeitos que tocam juntos se cortam. |
| Opções do Neo Geo… | Canais PCM da música, peças metálicas no ruído, ADPCM-B no FM, duração máxima das amostras, passos de volume e corte dos ecos. Veja “Neo Geo”. | Neo Geo. Para caber na ROM ou deixar canais PCM livres para as vozes do jogo. |
| Arquivos de cada música (Mega Drive, Neo Geo, arcades) | Caixas **XGM**, **VGM**, **Furnace (.fur)** e **Prévia (.wav)**: só o que estiver marcado é gravado. A escolha fica salva e é a mesma da aba Música VGM. | Desmarque o que não vai usar: a extração fica mais rápida e ocupa menos espaço (a prévia é o mais demorado). |
| Perfis do Mega Drive… | Menu para salvar o perfil do jogo aberto (para compartilhar), exportar todos os seus perfis, importar um perfil que você recebeu e abrir a pasta dos perfis. | Veja “Perfis do Mega Drive”. |
| Pasta de saída | Onde a extração é gravada. Ao extrair, o programa pergunta: **Na pasta de saída** ou **Numa pasta nova dentro dela…** (é só digitar o nome), e se cada música ganha a sua própria pasta (**Uma pasta para cada música**). | O programa lembra a última. Com uma pasta por música, cada uma fica com os seus arquivos dentro. |
| Extrair | Grava os arquivos marcados. O registro mostra cada música e o progresso. |  |
| Abrir pasta | Abre a pasta do jogo extraído no Explorer. |  |
> **Dica.** Opções que não valem para o jogo aberto ficam desativadas (ex.: Samples do Oki no GBA, Canais dos efeitos na CPS1).

## Quadro 5 — Levar para a conversão

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Lista de MIDIs | Os MIDIs da última extração (continua lá quando você reabre o programa). | Clique duas vezes para abrir na conversão. |
| Abrir na conversão → | Vai para a aba Conversão já com o MIDI, o SoundFont e, na CPS1, a biblioteca de patches do jogo preenchidos, e abre a música. | Depois de extrair (CPS1 e GBA). |

## Arquivos gerados pela extração

<!-- cols: 0.32,0.68 -->
| **Arquivo** | **O que é** |
|---|---|
| midi/ | Um MIDI por música (CPS1: jogo_0A.mid; GBA: song001.mid). |
| jogo.sf2 | O SoundFont com os instrumentos (CPS1 e GBA). |
| biblioteca_megadrive/ (CPS1) | Os patches FM originais já convertidos para o Mega Drive. É a pasta que vai no campo “Biblioteca de patches” da conversão. |
| samples_oki/ (CPS1) | As amostras do Oki em WAV. |
| musicas/ (saída direta) | Para cada música (numa pasta própria, se marcado): .xgm (SGDK), .vgm (players), .fur (Furnace) e _previa.wav — só os tipos marcados em Arquivos de cada música. |
| efeitos/ (saída direta) | Para cada efeito de chip: .vgm, .c para o SGDK (nome_play / nome_update / nome_stop) e _previa.wav. |
| vozes/ (Irem) | Vozes e amostras digitalizadas em WAV de 8 bits a 14 kHz, prontas para o rescomp. |

## CPS1: jogos e ROMs

- São reconhecidos 32 jogos (Street Fighter II e versões, Final Fight, Captain Commando, entre outros). Os jogos com som QSound (Cadillacs and Dinosaurs, The Punisher, Warriors of Fate, Saturday Night Slam Masters) e a CPS2 não são suportados.
- Clones do MAME (ex.: sf2hf): a ROM de som fica no zip do jogo “pai” (ex.: sf2ce.zip). Deixe os dois zips na mesma pasta. Se faltar, o programa avisa qual arquivo não achou.
- Romsets antigos com nomes de arquivo diferentes funcionam: a ROM de som é procurada pelo conteúdo, mas só dentro do próprio zip do jogo.
- Cada música tem até 12 faixas: FM 1 a 8 (YM2151) e Oki 1 a 4. No MIDI, os timbres FM estão no banco 0 e as amostras do Oki no banco 1.

## GBA: jogos e ROMs

- Funciona com os jogos que usam o motor de som da Nintendo (MP2k/Sappy), a grande maioria. A tabela de músicas é achada sozinha.
- O resultado segue o mesmo padrão do GBA Mus Ripper: numeração das músicas, bancos, nomes no SoundFont e a curva de força e volume das notas. Os patches aprovados com arquivos do Ripper continuam valendo.
- O GBA não tem FM: os patches para o Mega Drive são criados na conversão, a partir das amostras.
- Amostras comprimidas (raras) ficam de fora, com um aviso. Jogos com motor de som próprio não são reconhecidos.

## Jogos com saída direta

Nesses jogos a música não passa por MIDI: o som original é traduzido chip a chip para o YM2612, o PSG e o PCM do Mega Drive, e sai pronto.

<!-- cols: 0.28,0.24,0.25,0.24 -->
| **Jogo (zip do MAME)** | **Placa de som** | **Como é lido** | **O que sai** |
|---|---|---|---|
| Moon Patrol (mpatrol), Kung-Fu Master (kungfum), Lode Runner (ldrun) | Irem: AY-3-8910 (+ MSM5205 de voz) | Os scripts de som da ROM são interpretados. | Músicas, efeitos de chip (.c) e vozes (WAV). |
| Ghosts 'n Goblins (gng) | Capcom: Z80 + 2× YM2203 | O programa de som roda emulado. | 63 comandos: músicas e efeitos só de SSG. |
| Nemesis (nemesis) | Konami Bubble System / GX400: Z80 + 2× AY-3-8910 + K005289 | O programa de som roda emulado. | 16 músicas e jingles, 24 efeitos. |
| The King of Fighters '94 a '98 (kof94 … kof98), Garou: Mark of the Wolves (garou) | Neo Geo: Z80 + YM2610 | O programa de som (ROM M1) roda emulado com os timers do YM2610. | As músicas do jogo (27 a 48 por jogo). |
| Jogos de Mega Drive (.md, .bin, .gen, .smd) | Mega Drive: 68000 + Z80 + YM2612 + PSG | O driver de som do próprio jogo roda emulado. | As músicas do jogo, sem conversão de chip. Veja “Mega Drive”. |
Em todos, o loop é achado sozinho: pelo estado repetido da placa (loop exato) ou, quando algum contador do programa nunca se repete, pela repetição das notas. Uma música que não repete nem termina é gravada até 300 s (o registro avisa).

## Canais dos efeitos (Irem e Nemesis)

Os efeitos de chip saem como código C e tocam ao mesmo tempo que a música e que os outros efeitos. Dois efeitos no mesmo canal se cortam: o último que escreve vence. O botão **Canais dos efeitos…** abre uma tabela em que cada efeito ganha os seus canais:

- Tons que cabem no PSG usam os tons do PSG marcados; o que não couber — ou se nenhum tom do PSG estiver marcado — vai para os FM marcados, como onda quadrada.
- O ruído sempre usa o 4º canal do PSG (é um só).
- A coluna **Divide canal com** mostra os conflitos; **Padrão do jogo** volta à divisão sugerida.
- Deixe livres os canais que a música usa. O FM 6 costuma ser o PCM do XGM.
Padrão do Moon Patrol (a música de fundo usa o FM 1, o ruído e o tom 3 do PSG):

<!-- cols: 0.41,0.59 -->
| **Efeito** | **Canais** |
|---|---|
| UFO voando (contínuo) | PSG 1 |
| Tiro, Moeda | PSG 2 |
| Pulo | FM 4 e FM 5 |
| Planta espacial (contínuo) | FM 3 |
| Explosão do UFO, Passar ponto | FM 2 |
| Explosão do carro | todos (cala a música, como no arcade) |
! **Atenção.** Um efeito que usa o ruído do PSG briga com a bateria da música se ela também usar o ruído (ex.: Explosão do carro × música de fundo do Moon Patrol). Faça como o arcade: pare a música (XGM_stopPlay) antes desse efeito e volte a tocá-la depois.

## Nemesis (Konami)

<!-- cols: 0.35,0.65 -->
| **Parte** | **Vai para** |
|---|---|
| AY 2 (música) | Tons 1–3 do PSG; partes graves no FM 1–2, como onda quadrada. |
| K005289 (2 vozes de tabela de onda — a melodia) | FM 3 e FM 4. Cada forma de onda vira um patch de 4 portadoras com os 4 harmônicos mais fortes da tabela. |
| AY 1 (efeitos) | Efeitos de chip (.c), por padrão no FM 5; ajuste em Canais dos efeitos…. |
Os nomes saem como “Música 41”, “Efeito 12”: o jogo não traz nomes. A extração completa leva uns 4 minutos.

## Neo Geo (The King of Fighters '94 a '98, Garou)

O programa de som da ROM M1 roda emulado. O conversor reconhece sozinho as duas famílias de programa de som da SNK usadas nesses jogos (“Ver 3.0 by MAKOTO” no 94/95 e “Sound Driver” 0.1/1.1/1.7 no 96/97/98), acha a tabela de comandos de música e o comando que libera a música. Deixe o **neogeo.zip** na mesma pasta. O KOF 98 também é aceito com os nomes de arquivo kof98_m1.rom, kof98_v1.rom….

<!-- cols: 0.32,0.68 -->
| **Parte do YM2610** | **Vai para** |
|---|---|
| FM (4 canais) | FM 1–4, com a frequência recalculada para o clock do Mega Drive. Timbres e pan como estão. |
| SSG (onda quadrada) | PSG, pelo conversor do AY-3-8910; partes graves no FM 5. |
| ADPCM-A (6 canais: bateria, efeitos) | PCM do XGM (8 bits, 14 kHz) nos canais escolhidos (padrão 1 e 2, deixando 3 e 4 para as vozes e golpes do jogo). O volume de cada nota vai gravado na amostra, normalizado pela nota mais forte da música. |
| Chimbais e pratos | Ruído do PSG (opcional; o golpe novo corta o anterior). |
| ADPCM-B com altura (instrumento) | FM 5, com a altura medida na própria amostra e o timbre tirado dos harmônicos dela. |
| ADPCM-B sem altura (voz, efeito) | PCM, na taxa em que toca. |
**Opções do Neo Geo…**

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Canais PCM da música | Quais dos 4 canais PCM do XGM a música usa. | Padrão CH1 e CH2. Deixe os outros para as vozes dos lutadores. |
| Chimbais e pratos no ruído do PSG | Peças metálicas (detectadas pelo som) vão para o ruído. | Economiza PCM e ROM. Só vale se o SSG da música não usar ruído. |
| ADPCM-B no FM 5 | O instrumento com altura vira FM. Desmarcado, vai como amostra (uma por altura: pesa muito). | Deixe marcado. |
| Transbordo para o PSG | Quando o canal PCM está ocupado por uma nota que acabou de começar, a nova vai imitada para um tom livre do PSG: onda quadrada na nota da amostra, bumbo e tons com a altura caindo, caixa no ruído (se livre). Vozes e efeitos continuam no PCM. | Desmarcado por padrão. Útil com um canal PCM só: no tema do Dong Hwan (Garou), as notas que sumiam caíram de 277 para 56 e o XGM ficou 10 KB menor. |
| Duração máxima de cada amostra | Corta as caudas longas. | Padrão 0,8 s. Menos = menos ROM. |
| Volume gravado na amostra | Variações de volume de cada amostra, em passos de 6 ou 12 dB. | Padrão 6 dB. 12 dB = menos amostras. |
| Notas mais baixas que… | Notas de ADPCM abaixo desse volume (ecos) ficam de fora. | Padrão −15 dB. |
! **Atenção.** As amostras do Neo Geo são o que mais pesa: cada música leva de 100 a 400 KB de PCM, e um jogo inteiro soma de 5 a 15 MB de XGM. O relatório de cada música mostra os KB. Acima de 4 MB a ROM do Mega Drive precisa de troca de bancos (mapper SSF) — veja a seção 14.

> **Dica.** A extração de um KOF inteiro leva de 20 a 80 minutos: cada música é gravada até repetir duas vezes. Músicas idênticas (comandos diferentes para a mesma música) são gravadas uma vez só, e comandos vazios são pulados.

## Mega Drive (ROMs do console)

O conversor emula os dois processadores do Mega Drive (68000 e Z80) e roda o **driver de som do próprio jogo**: pede cada música como o jogo pede e grava tudo o que o driver escreve no YM2612 e no PSG. Como a música já é do Mega Drive, não há conversão de chip nem perda de timbre. A bateria e as vozes (PCM) vão para os canais PCM 1 e 2 do XGM; no VGM saem como no jogo, com o tempo exato do console. O loop de cada música é achado sozinho.

Cada jogo precisa de um **perfil**: onde fica o driver de som e quais números são músicas. Estes vêm prontos:

<!-- cols: 0.45,0.55 -->
| **Jogo** | **Observação** |
|---|---|
| Street Fighter II' Special Champion Edition | 40 entradas, entre músicas, vinhetas e efeitos. |
| Sonic The Hedgehog, Sonic The Hedgehog 2 | Sonic 1: driver no 68000. Sonic 2: SMPS no Z80. |
| Thunder Force III, Thunder Force IV | Driver da Technosoft. |
| Streets of Rage 1, 2 e 3 | O 2 e o 3 usam números a partir de 100 (hexadecimal). |
| Mortal Kombat, Mortal Kombat II | Perfis revisados: o 68000 segue a partitura e o Z80 toca as notas. |
| Mortal Kombat 3, Ultimate Mortal Kombat 3 | Criados pela análise automática (ainda não revisados). |
| Golden Axe, Altered Beast | |
| Michael Jackson's Moonwalker, Aladdin | Aladdin: alguns números podem não tocar nada. |

Os números que não tocam nada são pulados na extração (o registro avisa). Para os outros jogos, use a análise automática.

## Análise automática de ROM

Ao abrir uma ROM de Mega Drive sem perfil, o programa oferece analisá-la. Leva de 1 a 3 minutos:

- Liga o jogo no emulador por até 60 s, apertando Start de vez em quando para passar das telas de título, até achar a música da abertura.
- Descobre como o jogo pede música ao driver de som. Entende os tipos mais comuns: driver no Z80 (como o SMPS da Sega), driver no 68000, jogos que chamam o driver direto com o número da música (Streets of Rage 2 e 3), jogos que enviam o programa de som a cada música (Altered Beast) e jogos em que o 68000 segue a partitura e o Z80 só toca as notas (Mortal Kombat).
- Testa todos os números e monta a lista com as músicas diferentes que encontrou (as vinhetas curtas também entram).
- Grava o perfil na sua pasta de perfis e abre o jogo.

! **Atenção.** A análise é experimental: a lista pode trazer efeitos sonoros ou números que não tocam nada — confira as prévias. Se o nome gravado no cartucho for ilegível (alguns jogos japoneses), o perfil usa o nome do arquivo da ROM.

<!-- cols: 0.42,0.58 -->
| **Mensagem da análise** | **O que quer dizer** |
|---|---|
| “o jogo não tocou nenhuma nota FM nos primeiros 60 s” | O emulador ainda não roda esse jogo, ou a música só começa depois de uma tela que o Start automático não passa. |
| “não achei música na abertura” | Só efeitos ou silêncio nos primeiros 60 s. |
| “o 68000 não escreveu na RAM do Z80…”, “nenhuma das escritas muda a música”, “nenhum byte da RAM escolhe a música” | O jogo pede música de um jeito que a análise ainda não entende. |

> **Dica.** Quando a análise falha, marque o jogo de vermelho na aba Catálogo Mega Drive e mande o CSV: a mensagem de erro vai junto e ajuda a ensinar o programa a reconhecer esse tipo de driver.

## Perfis do Mega Drive

Os perfis são arquivos .json, um por versão de ROM. O conversor procura em dois lugares:

<!-- cols: 0.52,0.48 -->
| **Pasta** | **O que tem** |
|---|---|
| perfis_megadrive (junto do programa) | Os perfis que vêm com o conversor, em todas as versões (Windows e Linux). Também tem o catálogo e um LEIA-ME de como contribuir. |
| A sua pasta de perfis <br> Windows: %APPDATA%\MegaDriveAudioConverter\perfis_megadrive <br> Linux: ~/.config/MegaDriveAudioConverter/perfis_megadrive | Os perfis criados pela análise e os que você importar. Se o mesmo jogo estiver nas duas pastas, vale o seu. |

Botão **Perfis do Mega Drive…** (aba Extração):

<!-- cols: 0.30,0.40,0.30 -->
| **Opção** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Salvar o perfil deste jogo para compartilhar… | Grava o .json do jogo aberto onde você escolher (já abre na Área de Trabalho, com o nome certo). | Mande para quem mantém o conversor ou para um amigo. |
| Exportar todos os meus perfis… | Copia todos os seus perfis para uma pasta. | Compacte a pasta e mande de uma vez. |
| Importar perfil que recebi… | Copia um .json recebido para a sua pasta de perfis. | Depois é só abrir a ROM do jogo. Não precisa achar pasta nenhuma. |
| Abrir a pasta dos meus perfis | Abre a pasta no Explorer (ou no gerenciador de arquivos do Linux). | |
| Colocar o perfil deste jogo na pasta do projeto | Só aparece quando o programa roda do código-fonte: copia direto para perfis_megadrive. | Para quem mantém o projeto. |

Um perfil é só dados: quem tem uma versão do conversor que já entende aquele tipo de jogo pode importá-lo sem atualizar o programa.

## Outras versões da mesma ROM

O conversor reconhece o jogo pelo código do cartucho e pelo checksum gravados na ROM. Uma tradução, um patch de região ou outra revisão tem o mesmo código, mas outro checksum. Nesse caso o programa testa o perfil do jogo nessa ROM (toca duas músicas por alguns segundos): se tocar, usa o perfil e avisa “Esta ROM é outra versão de …”; se não, oferece a análise. O resultado fica guardado em versoes_testadas.json, na sua pasta de perfis, e a mesma ROM não é testada de novo.

# 4. Catálogo Mega Drive

A aba **Catálogo Mega Drive** é uma lista de jogos de Mega Drive em que você marca se cada um funcionou no conversor. Depois, a lista vira uma planilha (CSV) para mandar a quem mantém o conversor: é ela que diz quais jogos precisam de atenção.

## A lista

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Bolinha | Cinza = não testado; verde = funciona; vermelho = não funciona; amarelo = analisado, falta ouvir. Clique nela para trocar (cinza → verde → vermelho → cinza). | Marque depois de ouvir as prévias. |
| Colunas | Nome do jogo, franquia, região (W mundo, U EUA, E Europa, J Japão, B Brasil, K Coreia…), tipo (oficial, tradução, protótipo, não oficial, homebrew…), ✓ quando o jogo já tem perfil e a observação. | As versões do mesmo jogo (revisões, regiões) ficam numa linha só. |
| Letras, Buscar, Tipo, Franquia, Situação | Filtram a lista. A busca procura no nome, na franquia e na observação. | Situação = só os verdes, só os vermelhos… |
| Botão direito | Marcar a cor, escrever uma observação, vincular a ROM aberta a este jogo ou desfazer os vínculos. Duplo clique também abre a observação. | Escreva o que aconteceu: “tela preta”, “música 85 com ruído”… |
| Adicionar jogo… | Acrescenta um jogo que não está na lista. | Os jogos que você adicionou podem ser removidos pelo botão direito. |
| Rodapé | Quantos jogos funcionam, não funcionam, faltam ouvir e não foram testados. | |

## A ROM aberta na Extração

O quadro no topo mostra a ROM de Mega Drive aberta na aba Extração (com o código do cartucho e o checksum) e qual jogo da lista ela é:

<!-- cols: 0.38,0.62 -->
| **Situação** | **O que fazer** |
|---|---|
| Reconhecida (vínculo salvo antes, ou nome do arquivo igual ao do catálogo) | Nada: o jogo é selecionado na lista. |
| “parece ser … Confirma?” | Clique em **Confirmar** se for o jogo certo; senão, selecione o certo e clique em **Vincular ao jogo selecionado**. |
| Não reconhecida (ex.: título ilegível no cartucho) | Selecione o jogo na lista e clique em **Vincular ao jogo selecionado**. Se ele não estiver na lista, use **Não está na lista…**. |

Com a ROM vinculada, o catálogo se atualiza sozinho: abrir com perfil ou analisar com sucesso deixa o jogo amarelo (falta ouvir); uma análise que falha deixa vermelho, com o motivo na observação. Um verde ou vermelho que você marcou não é desfeito por essas atualizações — só uma análise que falhe depois de um verde volta o jogo para vermelho. Da próxima vez que a mesma ROM for aberta, o vínculo já é feito sozinho.

## Exportar CSV

**Exportar CSV…** grava uma planilha (separada por ponto e vírgula; abre direto no Excel) com nome, região, tipo, franquia, situação, observação, erro da análise, código do cartucho, checksum, título no cartucho, arquivo da ROM e se o jogo tem perfil. Por padrão vão só os jogos marcados; marque **Exportar também os não testados** para levar a lista inteira.

> **Dica.** As suas marcações ficam na sua pasta de perfis (catalogo_status.json): atualizar o conversor não apaga nada. O catálogo em si é o arquivo perfis_megadrive/catalogo_megadrive.json, que vem com o programa.

# 5. Menus

## Menu Arquivo

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Novo projeto (Ctrl+N) | Limpa a aba Conversão para começar outra música. Mantém a biblioteca e a pasta de saída. | Ao trocar de música sem salvar a anterior. |
| Abrir projeto… (Ctrl+O) | Abre um .mdcproj com todas as escolhas de uma música e já abre a música. Se a biblioteca tiver patches diferentes dos travados, pergunta se quer atualizar. | Para voltar a uma música convertida antes. |
| Salvar projeto (Ctrl+S) | Grava as escolhas atuais no .mdcproj e trava os patches FM usados. | Sempre que terminar ou mudar algo importante. |
| Salvar projeto como… | Grava com outro nome. | Para testar variações. |
| Atualizar patches travados pela biblioteca… | Mostra os patches travados diferentes na biblioteca e deixa trocar pelos novos. | Quando melhorou um patch e quer usá-lo numa música já salva. |
| Destravar patches desta música… | A música volta a usar os patches da biblioteca (até salvar de novo). | Para refazer os patches do zero. |
| Histórico de decisões… | Resumo das aprovações, recusas, rascunhos e audições. Arquivo em %USERPROFILE%\.mdconv\decisoes.jsonl. | Curiosidade; base para melhorar as sugestões. |
| Sair | Fecha o programa (pergunta se houver tarefa em andamento). |  |

## Menu Ferramentas

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Conversores e efeitos… (Ctrl+T) | Abre a subtela Ferramentas, com uma aba para cada conversor que fica fora do fluxo MIDI + SF2. Veja a seção 6. | VGM de AY/YM2203, efeitos de chip, efeitos e vozes em WAV, banco .tfi. |
| Tamanho do XGM | **Qualidade máxima**: só sai o que não muda o som (escritas repetidas nos registradores, amostras idênticas, silêncio no fim). **Equilibrado** (padrão): também o fim das amostras abaixo de −42 dB e amostras quase iguais. **Compacto**: caudas abaixo de −30 dB, nenhuma amostra acima de 0,55 s e cópias da mesma amostra em volumes diferentes (até 6 dB) viram uma. | Vale para XGM, VGM e prévia gravados depois da troca, inclusive nas extrações (não para o .fur da música MIDI). Um XGM já gravado é reduzido abrindo-o na aba Música VGM: sai *nome_modo.xgm*, sem sobrescrever o original. O registro mostra quanto saiu. Ex.: tema do Terry (Garou) 409 KB → 392 KB (Equilibrado) → 257 KB (Compacto). |

## Menu Ajuda

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Idioma / Language | Português ou English. Na primeira vez o programa segue o idioma do Windows. | A troca vale ao reabrir o programa. O registro e os relatórios continuam em português. |
| Sobre | Versão do programa e da extração, origens suportadas, créditos e licenças. |  |

# 6. Ferramentas — conversores e efeitos

A subtela abre pelo menu **Ferramentas → Conversores e efeitos…** (Ctrl+T) e pode ficar aberta ao lado da janela principal. Cada aba tem a sua lista de arquivos (Adicionar… / Remover / Limpar), a pasta de saída e as opções na tela; o programa lembra tudo. O andamento e os relatórios aparecem no registro da janela principal, e só uma tarefa roda por vez. A janela pode ser redimensionada: o conteúdo de cada aba rola e o botão de ação (Converter, Preparar, Montar banco) fica sempre visível embaixo.

## Aba Música VGM (AY / YM2203 / OPL / Mega Drive)

Para músicas do chip AY-3-8910 (Moon Patrol e outros arcades, MSX, ZX Spectrum, Amstrad CPC…), do YM2203 (Ghosts 'n Goblins e outros arcades), dos chips OPL — YM3812, YM3526 e Y8950 (arcades como Street Smart, placas AdLib/Sound Blaster) — e VGMs que já são do Mega Drive (YM2612 + SN76489: rips de jogos, exportações do DefleMask, do Furnace, do SMPSPlay…). Use os .vgm/.vgz do site vgmrips; o chip é reconhecido sozinho. A música é traduzida comando a comando, sem MIDI e sem patches para aprovar.

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Arquivos VGM / VGZ | Os arquivos a converter. | Vários de uma vez. |
| Pasta de saída | Onde gravar XGM, VGM, .fur e prévia de cada um. |  |
| Gerar | Caixas **XGM**, **VGM**, **Furnace (.fur)** e **Prévia (.wav)**: só o que estiver marcado é gravado. | A escolha é a mesma da aba Extração. |
| Travar o andamento na grade de 60 Hz | Ajusta o andamento (até 6%) para o passo rítmico durar um número inteiro de quadros. | Ritmo regular que “manca” no XGM. |
| Começar na primeira nota | Tira o silêncio antes da primeira nota; o loop acompanha. | Ligado por padrão. |
| Loop — Escolher: volta para … ao chegar a … | Põe um loop num VGM que não tem ou muda o que ele tem. “Ao chegar a” corta a música nesse ponto (“fim da música” = sem corte). Os tempos contam do começo da música convertida. | VGM sem loop (ex.: exportado de um tracker). Confira na prévia; desmarcado = o loop do próprio VGM. |
| Canal PCM (VGM do Mega Drive) | Em qual canal PCM do XGM (CH1 a CH4) vão as amostras do DAC. | Padrão CH1. Os outros ficam livres para os efeitos do jogo. |
| Estilo de referência — Copiar de | Deixa a música com as características técnicas de outra (XGM ou VGM do Mega Drive). Marque o que copiar: **Volume das amostras** (o pico fica igual ao da referência, um ganho só para todas), **Volume do FM fixo** (cada instrumento sempre no volume mais forte que já usava), **Algoritmo e feedback** de cada canal FM e **LFO** (global e AMS/FMS de cada canal; o pan fica o da música). **Ver** mostra o que a referência tem. | Ex.: uma música extraída do Neo Geo com o jeito de uma trilha feita para o Mega Drive. O algoritmo muda o timbre (os operadores continuam os da música); o volume fixo tira acentos, ecos e fades. Um XGM na lista gera um XGM novo, sem sobrescrever o original. |
| Destino de cada canal — aba AY-3-8910 | Para cada canal (A, B, C do 1º e do 2º AY): Automático, PSG tom 1–3, FM 1–6 ou Omitir. Os canais em Automático ocupam o que sobrar. | Ex.: mandar o baixo para o FM mesmo cabendo no PSG, ou trocar os canais de lugar. |
| Destino de cada canal — aba OPL | O mesmo para os 9 canais do OPL e o bumbo e o tom do modo bateria. | Quando o automático manda para o PSG uma voz que soa mal como onda quadrada. |
| Analisar o 1º arquivo | Mostra quais canais tocam no 1º arquivo da lista e para onde o automático os mandaria. | Antes de escolher destinos. |
| Tudo automático | Volta todos os canais para Automático. |  |
| Converter | Converte todos os arquivos da lista. Destinos repetidos são avisados antes. |  |

<!-- cols: 0.32,0.68 -->
| **Parte do AY (automático)** | **Vai para** |
|---|---|
| Tons dos canais A, B, C | Tons 1, 2, 3 do PSG, com a mesma frequência e o volume convertido. Uma parte que desce abaixo de ~109 Hz vai inteira para o FM, com timbre de onda quadrada. |
| 2º chip AY | Canais FM, também com onda quadrada. |
| Ruído | Canal de ruído do PSG, com a mesma taxa do AY (cadenciado pelo tom 3 do PSG quando ele está livre). |
| Envelope automático do AY | Recalculado 60 vezes por segundo como volume. |
| Loop do VGM | Mantido no XGM, no VGM e no .fur. |

<!-- cols: 0.32,0.68 -->
| **Parte do YM2203** | **Vai para** |
|---|---|
| Canais FM (3 por chip) | Canais FM do YM2612: o 1º chip nos FM 1–3, o 2º nos FM 4–6. Os timbres passam como estão; a frequência é recalculada e os envelopes corrigidos pela diferença de clock. |
| SSG | PSG, pelo mesmo caminho do AY — só quando toca alguma coisa. A tabela de destinos não vale aqui. |
O VGM do YM2203 sai com o tempo exato do original. O XGM segue a grade de 60 quadros por segundo do driver do SGDK: cada nota pode cair até 8 ms antes ou depois.

<!-- cols: 0.32,0.68 -->
| **Parte do OPL (YM3812, YM3526, Y8950)** | **Vai para** |
|---|---|
| Canais FM de 2 operadores (9) | Canais FM do YM2612 (6), com o par modulador → portadora nos operadores 1 → 2. MULT, TL, feedback, envelope (com a correção da taxa: o envelope do OPL anda ~3× mais rápido na mesma taxa), KSR, KSL (no TL a cada nota), tremolo e vibrato (LFO a 6 Hz) convertidos. |
| Vozes que sobram (mais de 6) | Tons do PSG, como onda quadrada, com o envelope do OPL calculado quadro a quadro — só as que não descem abaixo de ~110 Hz; as graves e as mais importantes ficam no FM. O que não couber fica de fora (o registro diz). |
| Formas de onda do OPL2 | Seno direto. Meio seno e seno retificado (e pulso) aproximados com o 2º par de operadores (3 → 4) tocando o 2º ou o 4º harmônico. |
| Modo bateria | Bumbo e tom como vozes; caixa, prato e chimbal no ruído do PSG. |
| ADPCM do Y8950 | Não convertido (o registro avisa). |

<!-- cols: 0.32,0.68 -->
| **VGM do Mega Drive** | **Vai para** |
|---|---|
| Escritas no FM e no PSG | Passam como estão, agrupadas por quadro (como o xgmtool do SGDK). Timers e registradores do DAC saem: quem cuida deles é o driver do XGM. |
| Amostras do DAC (blocos de dados, comprimidos ou não, tocados por stream ou byte a byte) | Amostras PCM do XGM (8 bits, 14 kHz) no canal PCM escolhido; cada parada do stream vira “parar o canal”. Até 63 amostras diferentes. |
| Canal FM 6 tocando notas FM junto com amostras | Não soa no XGM (o FM 6 é o DAC); o registro avisa. |

## Neo Geo (YM2610), opções e pasta de destino

A aba também aceita VGM/VGZ do **Neo Geo** (chip YM2610: The King of Fighters, Garou e outros jogos do site vgmrips). A música passa pela mesma conversão da extração da ROM (seção 3, “Neo Geo”), usando as escritas do chip e as amostras ADPCM que vêm dentro do próprio VGM. Serve para jogos de Neo Geo que a aba Extração ainda não reconhece e para comparar com a música tirada da ROM.

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Opções do Neo Geo… | As mesmas opções da aba Extração: canais PCM da música, chimbais e pratos no ruído do PSG, ADPCM-B no FM 5, transbordo para o PSG, duração máxima e volume das amostras. Ao lado do botão, um resumo do que está valendo. | Ficam salvas no mesmo lugar: mudar aqui muda na aba Extração também. Deixe livres os canais PCM das vozes do jogo. |
| Tamanho do XGM | Qualidade máxima, Equilibrado ou Compacto — o mesmo do menu Ferramentas → Tamanho do XGM (seção 5), sincronizado com ele. | Vale para todas as conversões da aba, inclusive os VGZ do Neo Geo. Compacto = XGM bem menor. |
| Converter — pasta de destino | Antes de converter, pergunta onde gravar: **Na pasta de saída** ou **Numa pasta nova dentro dela…** — aí é só digitar o nome, e a pasta é criada. **Uma pasta para cada música** separa os arquivos de cada uma. **Cancelar** não converte nada. | Uma pasta por jogo ou por lote deixa tudo organizado. Nomes com < > : " / \ \| ? * são recusados. |

<!-- cols: 0.31,0.69 -->
| **Parte do YM2610** | **Vai para** |
|---|---|
| FM (4 canais) | FM 1–4, com a frequência recalculada para o clock do Mega Drive. Timbres e pan como estão. |
| SSG (onda quadrada) | PSG, pelo conversor do AY-3-8910; partes graves no FM 5. |
| ADPCM-A (bateria, efeitos) | PCM do XGM nos canais escolhidos nas Opções do Neo Geo, com o volume de cada nota gravado na amostra. |
| ADPCM-B | Com altura (instrumento): FM 5. Sem altura (voz, efeito): PCM. |
| Amostras | Vêm dentro do VGM (blocos de dados ADPCM-A e ADPCM-B). Um VGM sem elas sai só com FM e SSG; o registro avisa. |
| YM2610B ou 2º chip | Os 2 canais FM a mais do YM2610B e as escritas de um 2º chip ficam de fora (o registro avisa). |
! **Atenção.** O XGM aceita até 63 amostras por música. Quando as variações de volume passam disso, os volumes vizinhos da mesma amostra viram um só, e todas as notas continuam tocando — o registro mostra quantas variações foram juntadas. Vale para a extração da ROM e para os VGZ.

> **Dica.** O VGZ do vgmrips é gravado do jogo rodando no MAME. Se uma música extraída da ROM soar diferente, converta o VGZ dela e compare as prévias. Na “Bloody (New Face Team)” do KOF '97, a comparação mostrou FM e ADPCM iguais nota a nota.

A aba também aceita um **XGM pronto** (do SGDK, do xgmtool ou de outro programa): ele vira VGM, .fur e prévia. O XGM só é regravado se você escolher outro loop. No .fur, os canais PCM 3 e 4 do XGM vão para o PCM 2 (o Furnace tem 2 canais de amostra no YM2612); o registro avisa quantos golpes foram juntados.

## Aba Efeitos de chip (AY)

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Arquivos | VGMs curtos de AY-3-8910, um efeito por arquivo. | Efeitos gerados pelo chip (pulo, tiro, moeda…), fiéis e sem amostra. |
| Canais PSG livres / Canais FM livres | Os canais que a música do jogo deixa livres para efeitos. Os tons ocupam os tons do PSG marcados, em ordem; o que não couber vai para os FM marcados, como onda quadrada. | Padrão PSG 1–2 e FM 4–5. Sem nenhum PSG marcado, o efeito vai inteiro para o FM. |
| Converter | Grava, para cada efeito, .vgm, prévia e .c para o SGDK. Veja a seção 14. |  |

## Aba Efeitos e vozes (WAV)

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Arquivos | WAVs de efeitos sonoros e vozes, de qualquer taxa e resolução. | Efeitos e vozes que ficam “roucos” na conversão comum. |
| Taxa do driver | Taxa de saída (14.000 Hz = XGM v1). | 14.000 para o XGM v1. |
| Comprimir levemente a dinâmica | Aproxima as partes fracas das fortes para usar mais níveis de 8 bits. | Recomendado. |
| Manter o volume relativo | Mesmo ganho para todos os arquivos (o mais alto chega ao máximo). | Desmarcado: cada um no máximo, menos chiado. |
| Preparar | Grava WAVs mono de 8 bits prontos para o rescomp e prévias na subpasta previa. |  |

## Aba Banco de patches .tfi

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Pasta com os .tfi | Arquivos .tfi (TFM Music Maker), subpastas incluídas. | Uma vez, ou quando ganhar novos .tfi. |
| Pasta do banco | Onde gravar o banco (de preferência vazia). |  |
| Montar banco | Lê todos, descarta repetidos e grava o banco. No fim, o campo Banco de patches prontos da aba Conversão já aponta para ele. | Milhares de patches levam alguns minutos. |

# 7. Aba Conversão — quadro Arquivos

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| MIDI | A música (.mid): da aba Extração, do GBA Mus Ripper ou um MIDI comum (General MIDI). | Os marcadores loopStart/loopEnd, quando existem, definem o loop. |
| SoundFont (.sf2) | Os instrumentos e samples do jogo. Vazio = banco General MIDI padrão do programa. | Use o SF2 do mesmo jogo da música. Para um MIDI comum, sem SoundFont, deixe vazio. |
| Biblioteca de patches | Pasta dos patches FM aprovados (um arquivo por patch). Um patch aprovado vale para todas as músicas que usam o mesmo instrumento do SF2. | GBA: uma pasta só para o jogo. CPS1: a pasta biblioteca_megadrive da extração. |
| Banco de patches prontos | Pasta do banco montado com os .tfi (opcional). | Deixe vazio para não usar. |
| Pasta de saída | Onde ficam a prévia, os candidatos (ajustes_fm) e os arquivos exportados. | Uma pasta por música deixa tudo organizado. |
| Procurar… | Abre o seletor do campo ao lado. |  |
| Abrir música | Lê o MIDI e o SF2, monta o arranjo e preenche as abas. | Também serve para recarregar. |
> **Dica.** O programa lembra a última biblioteca, banco e pasta de saída usados.

## MIDI sem SoundFont

Um MIDI comum (General MIDI, baixado da internet ou feito num editor) não traz os instrumentos. Deixe o campo SoundFont vazio: o programa usa o seu banco General MIDI padrão, feito por ele mesmo:

- **Bateria** (canal 10): um kit com as 47 peças do General MIDI (bumbo, caixa, toms, chimbais, pratos, percussão latina…). Vira PCM, e os chimbais e pratos podem ir para o ruído do PSG, como em qualquer música.
- **Instrumentos**: os 128 programas do General MIDI, com o nome de cada um (Acoustic Grand Piano, Finger Bass…), como formas de onda simples de cada família. Começam como provisórios: gere candidatos e aprove os patches FM normalmente.
- Um patch aprovado para um programa General MIDI vale para todos os MIDIs sem SoundFont que usam esse programa (com a mesma biblioteca).
O banco é gerado na primeira vez e fica em %USERPROFILE%\.mdconv\gm_padrao_v1.sf2.

## Verificação do SoundFont

Ao abrir a música, o programa confere se o SoundFont combina com um MIDI General MIDI. Se o kit de bateria não servir, ele é trocado pelo kit padrão e uma mensagem avisa; os outros instrumentos continuam vindo do SoundFont.

<!-- cols: 0.41,0.59 -->
| **O programa troca o kit quando…** | **Exemplo** |
|---|---|
| o SoundFont não tem kit de bateria (banco 128) | SF2 só de instrumentos. |
| o “kit” são as amostras do Oki de um jogo CPS1 | MIDI do Street Fighter Alpha com o SF2 extraído do Street Fighter II: a bateria tocaria vozes e golpes dos lutadores. |
| faltam mais de 30% das peças que a música usa | Kit incompleto. |
| todas as peças tocam a mesma amostra | Uma amostra só, transposta. |
Se os instrumentos também forem de um jogo extraído, a mensagem sugere deixar o campo SoundFont vazio. MIDIs da aba Extração e do GBA Mus Ripper não passam por essa verificação: o SoundFont do próprio jogo é o certo.

# 8. Aba 1 — Instrumentos

À esquerda, a tabela de instrumentos da música. À direita, o painel do instrumento selecionado.

## Tabela de instrumentos

<!-- cols: 0.21,0.79 -->
| **Coluna** | **Significado** |
|---|---|
| Instrumento | Banco:programa e nome do preset no SF2. |
| Canais | Canais MIDI que usam o instrumento (C1 a C16). |
| Notas | Quantas notas ele toca na música. |
| Função | Papel no arranjo: baixo, melodia, harmonia, eco ou bateria. Define a prioridade quando falta canal. |
| Destino | FM, PSG, PCM, ou FM + PSG (toca no FM e transborda para o PSG nos trechos mais cheios). |
| Canal no chip | Em que canais do Mega Drive o instrumento tocou na última conversão, com a proporção (ex.: “FM1 70% · FM4 30%”). Aparece depois de “Aplicar e refazer o arranjo” ou de uma prévia. |
| Patch FM | aprovado (verde) · aprovado (rascunho) · provisório (amarelo: ainda sem patch, toca com som neutro). O cadeado indica patch travado no projeto. Bateria (PCM) e PSG não precisam de patch. |

## Painel “Gerar candidatos FM”

<!-- cols: 0.21,0.43,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Busca | Rápido (~30 s a 2 min), Normal ou Completo (lento). Mais tempo = mais combinações testadas. | Normal na maioria. Completo para um instrumento que não ficou bom. |
| Feedback máximo | Limite do feedback (0 a 7). 6 e 7 tendem a chiar no fim das notas. | Padrão 5. |
| Liberar detune | Deixa a busca desafinar levemente os operadores entre si (efeito de coro). | Strings, pads, coros, naipes. |
| Incluir candidatos do banco | Procura no banco de patches prontos os mais parecidos (testando oitavas), ajusta e mostra junto. | Sempre que houver banco. |
| Só do banco | Pula a busca do zero (~15 s por instrumento). | Primeira passada rápida. |
| Incluir patches parecidos que já aprovei | Os patches aprovados para sons parecidos entram como candidatos. | Deixe marcado. |
| Gerar candidatos | Cria os candidatos do instrumento selecionado e um WAV A/B para cada um. |  |
| ⚡ Rascunho automático | Gera candidatos e aprova o melhor para todos os instrumentos FM provisórios, marcados como rascunho. Nunca escolhe um recusado. | Para ter a música inteira tocando rápido. |

## Lista de candidatos e botões

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Lista de candidatos | Número, origem (busca do zero, banco ou biblioteca), algoritmo, feedback, MULs e custo. O aprovado aparece em negrito com ✔ APROVADO. | Clique duas vezes para ouvir. |
| ▶ Ouvir A/B | Para cada nota de teste, primeiro o original, depois o FM. | Compare timbre, ataque e fim. |
| ✔ Aprovar escolhido | Grava o candidato na biblioteca (substitui o anterior; tira a marca de rascunho). | Na dúvida, aprove e compare na prévia. |
| ✖ Recusar | Marca o candidato como ruim; o rascunho automático não o escolhe. | Candidatos que chiam. |

## Patches travados por música

- Ao salvar o projeto, os patches FM que a música usa ficam gravados no .mdcproj: aprovar ou trocar patches em outras músicas não muda uma música pronta.
- Ao abrir o projeto, se a biblioteca tiver versões diferentes, o programa pergunta se quer atualizar.
- Menu Arquivo → Atualizar patches travados… / Destravar patches desta música….

# 9. Aba 2 — Arranjo

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Bateria em PCM | Toca a bateria com samples; o FM 6 vira o canal de samples (sobram 5 FM). | Deixe marcado. |
| Canais PCM da música (CH1–CH4) | Quais dos 4 canais PCM do XGM a bateria da música pode usar. Os desmarcados ficam livres para os efeitos do jogo. | Padrão CH1 e CH2. |
| Canais PSG de tom (PSG1–PSG3) | Quais tons do PSG a música pode usar. As notas que iriam para um desmarcado ficam no FM ou nos outros PSG; o que não couber aparece no relatório. | Todos marcados por padrão. Desmarque se o PSG chiar ou atrapalhar (comum nas notas graves, perto de 110 Hz). |
| Canais FM | Automático (padrão), Fixos por parte ou Nota a nota. | Automático. |
| Travar o andamento na grade de 60 Hz | Ajusta o andamento (no máximo 6%) para o passo rítmico durar um número inteiro de quadros. | Ritmo regular que parece “mancar”. |
| Começar na primeira nota | Tira o silêncio antes da primeira nota; o loop acompanha. | Ligado por padrão. |
| Chimbais e pratos no ruído do PSG | As peças metálicas tocam no ruído do PSG em vez do PCM. | Muitas batidas PCM cortadas, ou para economizar ROM. |
| Vibrato (modulação do m4a) | Recria o vibrato pedido pelo MIDI, 60 vezes por segundo. | Deixe marcado. |
| Equilíbrio bateria × resto | Automático: mede a proporção no original e abaixa FM e PSG até chegar nela. Manual: você escolhe a atenuação em dB. | Quase sempre Automático. |
| Aplicar e refazer o arranjo | Aplica as opções e mostra o relatório atualizado. |  |

## Canais FM: fixos por parte ou nota a nota

- **Nota a nota**: cada nota vai para qualquer canal livre. Perde menos notas em músicas cheias, mas o patch é recarregado e o fim da nota anterior é cortado.
- **Fixos por parte**: melodia, baixo e as partes que mais tocam ganham canal próprio; ecos e partes curtas dividem o que sobra.
- **Automático**: converte dos dois jeitos e fica com o que perde menos notas. O relatório mostra a comparação.

## O relatório

- papel / prior.: baixo (90) e melodia (88) são os mais protegidos; ecos (30) cedem primeiro.
- destino / motivo: onde a parte toca e por quê.
- capacidade e demanda: quantas vozes o Mega Drive tem e em quanto tempo a música pede mais que isso.
- encurtadas / omitidas: o que não coube — e no fim, cada nota alterada com horário e motivo.

# 10. Aba 3 — Loop

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Modo — Automático | Usa os marcadores loopStart/loopEnd do MIDI. Sem marcador, se a música termina “cortada”, estima que ela volta para a primeira nota. | Padrão. |
| Modo — Só com marcador | Sem marcador, a música toca uma vez e para. | Para não confiar na estimativa. |
| Modo — Sem loop | Toca uma vez, mesmo com marcadores. | Jingles, vitória, game over. |
| Loop atual | De onde a música volta, até onde vai e a origem: marcador, estimado (⚠) ou manual. |  |
| Início do loop no compasso / Usar este compasso | Escolhe o compasso para onde a música volta. | Quando a volta estimada estiver errada. |
| Voltar à detecção | Desfaz a escolha manual. |  |
| ▶ Ouvir a emenda | Toca o fim da música seguido do começo do loop — o que o jogo fará ao repetir. | Sempre que o loop for estimado ou manual. |

# 11. Aba 4 — Prévia e exportação

## Prévia

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Gerar prévia | Converte e renderiza a música inteira num WAV e já toca. | Depois de aprovar patches ou mudar o arranjo. |
| ▶ Tocar / ■ Parar | Toca de novo a última prévia / para o som. |  |
| Emulador do FM | Nuked-OPN2 (ciclo a ciclo, modo Mega Drive 1, mais fiel) ou Emulador próprio (mais rápido). | Só muda a prévia; os arquivos exportados são os mesmos. |

## Exportação

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| XGM v1 (SGDK) | O arquivo do jogo: FM, PSG e a bateria nos canais PCM escolhidos. | Sempre, para o jogo. |
| VGM 1.71 | Arquivo para players e emuladores; a bateria vai pré-misturada. | Para ouvir. Não use no rescomp. |
| Furnace 0.6.8.3 (.fur) | Projeto do Furnace com a mesma distribuição do XGM. Veja a seção 12. | Para editar. |
| Nome dos arquivos / Título / Jogo | Nome base dos arquivos e informações gravadas no VGM. | Opcional. |
| Exportar | Grava os formatos marcados e confere cada arquivo lendo de volta. |  |
| Abrir pasta de saída | Abre a pasta no Explorer. |  |

## O que aparece no resultado

- Tamanho do XGM (amostras + música), duração e ponto de loop.
- Canais PCM usados pela música (os outros estão livres para o jogo) e patches travados.
- “validado: … idêntico quadro a quadro ao fluxo da prévia” — o arquivo foi relido e confere.
- Avisos: instrumentos provisórios, loop estimado, amostras de bateria saturadas.

# 12. A música no Furnace

O arquivo .fur abre no Furnace 0.6.8.3 (e em versões mais novas). Ele traz exatamente o que vai no XGM. Sai de dois caminhos: da exportação da aba Conversão e, desde a 0.11.1, de **todas as conversões diretas** (aba Extração nos jogos com saída direta e aba Música VGM das Ferramentas), ao lado do XGM e do VGM.

## Música vinda da aba Conversão (MIDI + SF2)

<!-- cols: 0.19,0.81 -->
| **No Furnace** | **O que você vai encontrar** |
|---|---|
| Sistema | YM2612 DualPCM (FM 1 a 5 + PCM 1 e PCM 2) e SN76489 (PSG 1 a 3 e Ruído). Sem PCM, YM2612 com 6 canais FM, configurado como o do Mega Drive 1. |
| Instrumentos | FM …: os patches aprovados. PSG …: macro de volume ADSR. Bateria …: instrumento de amostras com mapa de notas. Ruído …: macro de volume com o envelope da peça. |
| Tempo | Cada linha vale no máximo um quadro (1/60 s); o “virtual tempo” do Furnace (N/D, até 255) é calculado para tocar na velocidade exata do MIDI, com qualquer resolução. Mudanças de andamento: FDxx. |
| Efeitos | E5xx pitch bend · 04xy + E4xx vibrato · 08xy pan · EDxx atraso · ECxx corte · FDxx andamento · 0Bxx volta do loop · 0D00 fim antecipado de padrão. |
| Volume | FM de 00 a 7F (cada passo = 0,75 dB); PSG de 0 a F. |
| Fim de nota | OFF no FM; REL (===) no PSG. |

## Música vinda das conversões diretas

<!-- cols: 0.19,0.81 -->
| **No Furnace** | **O que você vai encontrar** |
|---|---|
| Sistema | O mesmo (YM2612 DualPCM + SN76489, ou 6 FM sem PCM). |
| Tempo | Uma linha por quadro: 60 linhas por segundo, velocidade 1, padrões de 240 linhas (4 s). É o tempo exato do XGM. |
| FM | Cada nota usa como instrumento o timbre do canal naquele instante (os mesmos registradores). Volume das portadoras na coluna de volume; ajuste fino de altura em E5xx; mudança maior de altura sem novo ataque vira nota em legato (EA01); pan em 08xy; fim de nota em OFF. |
| PSG e ruído | Acompanhados quadro a quadro: nota quando o volume sai do mudo, nota nova a cada mudança de altura, volume na coluna de volume. Ruído: modo em 20xy e taxa pela nota. |
| Amostras | Um instrumento de bateria com uma tecla por amostra, nos canais PCM 1 e 2 (os canais PCM 3 e 4 do XGM vão para o PCM 2; o registro avisa). |
| Loop | 0Bxx no mesmo ponto do XGM. |
> **Dica.** No PSG as notas aparecem 2 oitavas abaixo do que soam: é a convenção do Furnace para o SN76489.

! **Atenção.** O Furnace mistura os chips cerca de 8 dB mais baixo que a prévia do conversor; o equilíbrio entre FM, PSG e bateria é o mesmo. Nas conversões diretas os padrões são densos (uma linha por quadro): fiéis, mas menos confortáveis de editar que um módulo feito à mão.

# 13. Registro, cancelar e arquivos gerados

## Painel de registro

<!-- cols: 0.21,0.42,0.36 -->
| **Controle** | **O que faz** | **Quando usar / dica** |
|---|---|---|
| Barra de progresso | Anda enquanto uma tarefa roda. |  |
| Cancelar | Interrompe a tarefa atual no próximo passo. |  |
| Registro (texto) | Tudo o que o programa fez: arquivos lidos, etapas, aprovações, travas, canais e erros. | Copie esse texto ao relatar um problema. |
> **Dica.** A aba Extração tem o seu próprio registro e barra de progresso. As Ferramentas usam o registro da janela principal.

## Arquivos na pasta de saída

<!-- cols: 0.26,0.74 -->
| **Arquivo** | **O que é** |
|---|---|
| nome.xgm | A música para o jogo (SGDK, XGM v1). |
| nome.vgm | A música para players. |
| nome.fur | O projeto do Furnace (também nas conversões diretas). |
| nome_previa.wav | A prévia da música. |
| nome_exportacao.txt | Resumo da exportação (aba Conversão): loop, distribuição, patches travados e cada nota alterada. |
| nome_emenda_loop.wav | A emenda do loop (botão Ouvir a emenda). |
| ajustes_fm/ | Candidatos de cada instrumento: WAVs A/B e patches.json. |
| nome.c (efeitos) | O efeito de chip para o SGDK: tabela de escritas e as funções _play, _update e _stop. |
| nome.mdcproj | O projeto (onde você salvar): escolhas da música e patches travados. |

# 14. Usando no jogo (SGDK)

No arquivo de recursos (.res):

```
XGM song001 "music/song001.xgm" -1
```

No código:

```
XGM_setForceDelayDMA(TRUE);    // uma vez, na inicialização
XGM_startPlay(song001);
XGM_setLoopNumber(-1);         // repete sem parar
```

- A música usa só os canais PCM marcados (padrão CH1 e CH2). Os efeitos do jogo usam os outros.
- As amostras da música ocupam os ids 1 a 63 do XGM; efeitos do jogo devem usar ids a partir de 64.
- Os arquivos são NTSC (60 quadros por segundo).
- XGM_setForceDelayDMA(TRUE): o Z80 precisa do barramento para escrever no PSG; com essa chamada o PCM não falha durante os DMAs de sprites.
- Prioridade no PCM: um som novo substitui o que toca no mesmo canal se a prioridade dele for maior ou igual. A bateria da música usa a 3 nos canais dela.

## Efeitos de chip (.c)

Os efeitos de chip não passam pelo XGM: quem toca é o 68000, escrevendo direto nos chips a cada quadro.

```
#include "sfx_12_tiro_do_carro.c"   // ou compile o .c junto com o projeto

sfx_12_tiro_do_carro_play();         // dispara
// no laço principal, uma vez por quadro (depois do SYS_doVBlankProcess()):
sfx_12_tiro_do_carro_update();
sfx_12_tiro_do_carro_stop();         // cala na hora (efeitos contínuos)
```

- PSG: o 68000 escreve direto na porta do PSG (0xC00011), sem pedir o barramento do Z80.
- FM: as escritas passam por YM2612_writeRegSafe, que pede o barramento do Z80 por um instante. Se ouvir estalos no PCM quando um efeito FM toca junto com uma voz, deixe esse efeito só no PSG.
- A música (no Z80) e os efeitos (no 68000) não sabem um do outro: se usarem o mesmo canal, um apaga o outro. Escolha os canais dos efeitos fora dos que a música usa (Canais dos efeitos… ou aba Efeitos de chip).
- Um efeito FM troca o timbre do canal pela onda quadrada; se a música usar esse canal, ela pode soar errada até reescrever o instrumento.
- Efeitos contínuos (planta espacial, UFO voando) repetem até chamar _stop().

## Efeitos sonoros e vozes (PCM)

Ferramentas → aba **Efeitos e vozes (WAV)**. O som fica “rouco” na conversão comum por três motivos, e a ferramenta trata cada um:

<!-- cols: 0.47,0.53 -->
| **Problema** | **O que a ferramenta faz** |
|---|---|
| Agudos acima da metade da taxa nova (aliasing) viram chiado áspero | Filtro anti-aliasing de alta qualidade junto com a reamostragem. |
| Volume baixo: em 8 bits, um som com pico em 30% usa só ~40 dos 256 níveis | Normaliza o pico (−0,5 dB) e, opcionalmente, comprime de leve a dinâmica. |
| Nível DC e graves inaudíveis gastam níveis e dão estalo | Filtro passa-altas em 30 Hz. |
```
WAV sfx_pulo "sfx/pulo.wav" XGM
```

## ROMs maiores que 4 MB

O 68000 enxerga 4 MB de cartucho. Acima disso (flashcarts que aceitam até 15 MB ou mais), o jogo usa troca de bancos (mapper SSF, em páginas de 512 KB). O driver do XGM lê a música e as amostras direto da ROM enquanto toca: deixe as músicas e as amostras na área fixa (os primeiros 4 MB) e use as páginas trocáveis para gráficos, ou mapeie a página da música antes de XGM_startPlay e não troque enquanto ela toca. Num cartucho fabricado, mais de 4 MB exige um chip de mapper na placa.

# 15. Problemas comuns

<!-- cols: 0.35,0.65 -->
| **Sintoma** | **O que fazer** |
|---|---|
| CPS1: “ROM de som não encontrada” | O zip está incompleto ou é um clone sem o zip pai ao lado. A mensagem lista o arquivo que falta. |
| GBA: “Tabela de músicas … não encontrada” | O jogo usa um motor de som próprio. Ainda não é suportado. |
| Neo Geo: “programa de som do Neo Geo não reconhecido” | O jogo usa outro programa de som ou a ROM M1 é criptografada. Hoje são reconhecidos os do KOF 94 a 98 e do Garou. |
| Neo Geo: extração muito demorada | Normal: 20 a 80 minutos por jogo. Selecione só as músicas que quer. |
| Neo Geo: músicas grandes demais para a ROM | Opções do Neo Geo…: duração máxima menor (0,5 s), passos de volume de 12 dB, pratos no ruído. Ou leve menos músicas. |
| “sem loop nem fim em 300 s: gravado até aí” | A música não repetiu nem terminou nesse tempo (créditos, ambiente, ou loop mais longo que 150 s). Ouça a prévia. |
| Efeito de chip mudo ou cortado no jogo | Outro efeito (ou a música) usa o mesmo canal. Use Canais dos efeitos… para separá-los. |
| Mega Drive: “Jogo de Mega Drive ainda sem perfil” | Aceite a análise automática. Se ela falhar, marque o jogo de vermelho no Catálogo e mande o CSV. |
| Mega Drive: “o jogo não tocou nenhuma nota FM nos primeiros 60 s” | O emulador ainda não roda esse jogo (ou a música começa depois de uma tela que o Start automático não passa). Marque de vermelho no Catálogo. |
| Mega Drive: “Esta ROM é outra versão de …” | Normal: a ROM é uma tradução, um patch ou outra revisão, e o perfil foi testado nela e funciona. |
| Mega Drive: a lista tem efeitos sonoros ou números que não tocam | A lista da análise automática pode trazer sobras: os números que não tocam nada são pulados na extração. Ouça as prévias. |
| Mega Drive: o Catálogo não reconheceu o jogo | Selecione o jogo na lista e clique em Vincular ao jogo selecionado (ou Não está na lista…). |
| Rascunho automático demorando muito | Use Busca Rápido. |
| Chiado agudo no fim das notas | Feedback máximo 4 ou 5. Para strings e pads, marque Liberar detune. |
| Instrumento soando “neutro” | Está provisório: gere candidatos e aprove um. |
| Melhorei um patch, mas a música salva não mudou | Patch travado: Arquivo → Atualizar patches travados…. |
| XGM grande demais (centenas de KB) | Quase todo o tamanho é amostra PCM. Ferramentas → Tamanho do XGM → Compacto e converta de novo; ouça a prévia. Numa música do Neo Geo, também Opções do Neo Geo… (duração máxima 0,5 s, passos de 12 dB, pratos no ruído). |
| PSG chiando ou atrapalhando a música | Aba Arranjo: desmarque os canais PSG de tom que soam mal (ou todos) e clique em Aplicar e refazer o arranjo. |
| Faltam notas | Veja no relatório quais partes perdem notas (normalmente ecos nos trechos cheios). |
| Bateria tocando vozes, golpes ou sons errados | O SoundFont é de outro jogo. Deixe o campo SoundFont vazio (banco General MIDI padrão) — o programa já troca o kit sozinho quando percebe. |
| Não tenho o SoundFont do MIDI | Deixe o campo vazio: o programa usa o banco General MIDI padrão. |
| Batidas de bateria cortadas | Marque mais um canal PCM para a música (tirando um do jogo). |
| Bateria alta ou baixa demais | Aba Arranjo: desmarque Automático e ajuste a atenuação. |
| A música volta no lugar errado | Aba Loop: ouça a emenda e escolha o compasso. |
| Erro ao carregar o emulador | Escolha “Emulador próprio” e envie a mensagem do registro. |
| Ritmo regular que parece “mancar” | Marque Travar o andamento na grade de 60 Hz. |
| Efeito sonoro ou voz “rouco” no jogo | Passe o WAV original por Ferramentas → Efeitos e vozes (WAV). |
| Não acho as conversões de VGM no menu Arquivo | Desde a 0.11.1 elas ficam em Ferramentas → Conversores e efeitos… (Ctrl+T). |

# 16. Limitações e créditos

- Exporta só XGM v1 e só NTSC.
- PCM do XGM v1: 8 bits, ~14 kHz, sem volume por nota, até 4 canais e 63 amostras por música.
- O efeito SSG-EG de alguns patches .tfi ainda não é reproduzido.
- A prévia simula o chip; o chiado nos volumes baixos e o filtro da placa só aparecem no hardware.
- Loop sem marcador é estimado; confira a emenda.
- Ruído do PSG: um golpe de cada vez.
- Banco General MIDI padrão: os instrumentos são formas de onda simples (referência para os patches FM), não gravações de instrumentos; o kit de bateria é sintetizado.
- Extração CPS1: 32 jogos; sem QSound e sem CPS2/CPS3. Extração GBA: só MP2k.
- VGM de YM2203: o XGM fica na grade de 60 Hz; o modo especial do canal 3 não é convertido.
- OPL (YM3812, YM3526, Y8950): as formas de onda do OPL2 são aproximadas; com mais de 6 vozes, as extras vão para o PSG como onda quadrada; o ADPCM do Y8950 não é convertido.
- AY-3-8910: um só ruído para os 3 canais; o envelope é amostrado 60 vezes por segundo (o “buzzer” não é reproduzido); amostras tocadas pelo registrador de volume (digidrums) somem; o YM2149 e o AY8930 são tratados como AY comum; o estéreo se perde.
- Nemesis: o K005289 é aproximado no FM (4 harmônicos por forma de onda); a voz do VLM5030 não é convertida.
- Neo Geo: só os programas de som do KOF 94 a 98 e do Garou; ROMs M1 criptografadas não são lidas; as amostras ADPCM viram PCM de 8 bits a 14 kHz e usam no máximo os canais PCM escolhidos (as outras notas são cortadas pela mais nova); o ADPCM-B com altura é aproximado no FM 5; músicas sem loop são gravadas até 300 s.
- A CPS1 usa até 8 canais FM; o Mega Drive tem 5 ou 6.
- Mega Drive: cada jogo precisa de um perfil; a análise automática é experimental e ainda não entende todos os drivers de som (ex.: o da EA, do Road Rash; o do Gunstar Heroes). A lista criada por ela pode ter efeitos ou números sem música. No XGM, o PCM do jogo vai para os canais PCM 1 e 2.
- O programa roda no Windows (8.1, 10 e 11, 64 bits) e no Linux (x64: AppImage, pasta ou pacote do Arch). Como gerar cada um está em COMPILAR.md, na pasta do projeto.

## Créditos e licenças

- Mega Drive Audio Converter: software livre, código aberto.
- Extração CPS1: baseada no VGMTrans — licença zlib (mdconv/extract/LICENSE-VGMTrans.txt).
- Musashi (emulador do 68000) © Karl Stenerud — licença MIT. O Z80 é emulado por código próprio.
- Nuked-OPN2 © Alexey Khokholov (Nuke.YKT) — GNU LGPL 2.1 ou posterior; vai como biblioteca separada, com o código-fonte e a licença junto do programa.
- Mapas de memória e ligações das placas de som (Ghosts 'n Goblins, Nemesis, Neo Geo, Mega Drive) conferidos nos drivers do MAME, usados como documentação. Moon Patrol: desmontagem de computerarcheology.com.
- Formato TFI: TFM Music Maker (Shiru). Formato XGM e driver: SGDK (Stephane Dallongeville). Formato .fur: Furnace (tildearrow). Convenções de MIDI + SF2 do GBA: GBA Mus Ripper.
