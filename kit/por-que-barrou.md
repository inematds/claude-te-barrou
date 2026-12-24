# Por que o Claude barrou

*Fonte: páginas oficiais da Anthropic, lidas em 23/12/2026. Os links estão em [FONTES.md](../FONTES.md). A regra muda: confira a data.*

Um programa de segurança, o **filtro**, lê cada pedido antes e durante a resposta. Ele não lê só a sua mensagem: lê também a memória, os arquivos, os conectores e o resultado de buscas. Por isso, pode disparar por algo que você não digitou.

## Ache o assunto do seu pedido (Opus 5.6)

| Assunto | O que o filtro procura | O que acontece | O que segue liberado |
|---|---|---|---|
| **Segurança digital** (`cyber`) | criar ataque, procurar falha em programa já compilado, teste de invasão | responde o Opus 4.8 | escrever código seguro, procurar falha no código-fonte, organizar problemas de segurança |
| **Biologia** (`bio`) | pesquisa que serve para o bem e para o mal: vírus, toxinas, desenho de moléculas | responde o Opus 5 | saúde do dia a dia, entender exame, estudar biologia. "Às vezes podemos marcar as inofensivas", diz a empresa |
| **Matemática e criptografia** (`cryptanalysis`) | quebrar criptografia. Pega também a maior parte da pesquisa em criptografia, teoria dos números, complexidade e algoritmos quânticos | geralmente responde o Opus 5.5 | lição de escola, matemática aplicada e engenharia comum de criptografia "devem funcionar" |
| **Criação de modelos de IA** (`frontier_llm`) | pesquisa de pré-treino: a fase em que um modelo de linguagem aprende do zero | responde o Opus 5.5 | programar, usar IA, aprendizado de máquina tradicional, ajuste fino |
| **Imagem** | imagem adulta ou que põe criança em risco, na resposta do Claude | para, sem trocar de modelo | tentar outro pedido. Se repetir, uma imagem anterior pode ser a causa: comece sem ela |
| **Cópia do raciocínio** (`reasoning_extraction`) | pedir o raciocínio interno palavra por palavra | para, sem trocar de modelo | pedir uma explicação, um resumo ou o porquê |

O nome entre parênteses é o que aparece em sistemas e no Claude Code, por exemplo em `Details: [cryptanalysis]`.

## "Então uso o Sonnet 5.6?"

Ele também tem filtro de segurança, biologia, matemática, imagem e de uma parte da criação de modelos de IA. O que a empresa diz ser só do Opus 5.6 é o filtro de **pesquisa de pré-treino**. No Sonnet 5.6, a troca vai para o Sonnet 5.5 ou o Sonnet 5.

## O motivo que a empresa dá

- **Biologia:** sem filtro, o Opus 5.6 passaria de um limite interno (CB-2): poderia dar a uma equipe com recursos o conhecimento raro para criar uma arma química ou biológica nova.
- **Matemática:** modelos ainda não lançados acharam fraquezas em algoritmos que protegem dados na internet, e é difícil prever que pesquisa vira ataque.
- **Pré-treino:** evitar que o modelo acelere a criação de IAs avançadas sem as mesmas proteções.

A empresa diz que os filtros são conservadores, que podem impedir trabalho valioso e que preferiu "começar rígida demais" e afrouxar depois. Também admite que os bloqueios de biologia vão pegar trabalho aparentemente sem relação.

## O outro lado

Quem não tem má intenção perde tempo, e às vezes capacidade. Numa prova com 97 problemas de pesquisa em exatas, feita pela própria empresa, o Opus 5.6 fez 76,6% sem o filtro novo de matemática e 65,2% com ele; 19% das tentativas foram marcadas. É pesquisa avançada, não uso comum.

"Menos de 0,1% das sessões" é a estimativa da empresa **só para o filtro de pré-treino**. Não vale para os outros.

## É recusa ou é filtro?

São coisas diferentes. No **filtro**, aparece um aviso e outro modelo responde, ou a conversa para. Na **recusa**, é o próprio Claude que escreve que não vai fazer aquilo. Trocar de modelo automaticamente só acontece com o filtro.

Próximo: [o que fazer](o-que-fazer.md).
