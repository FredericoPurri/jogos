Atue como um Engenheiro de Front-end Sênior especialista em animações de alta performance com a HTML5 Canvas API e Física Vetorial.
Crie um arquivo único (.html), autocontido, contendo HTML5, CSS3 moderno e JavaScript Vanilla (sem nenhuma biblioteca externa), que renderize um Relógio Analógico Flutuante de Hiper-Partículas Interativo.
Siga à risca os requisitos e as instruções arquiteturais descritas abaixo:
1. Design, Layout e Interface (CSS)

* Fundo: Gradiente radial profundo e escuro, simulando o espaço sideral (ex: #070b14 no centro degradando para #010204 nas bordas). Ocultar barras de rolagem (overflow: hidden).

* Responsividade: O relógio deve ficar perfeitamente centralizado. O container do canvas deve ser responsivo usando aspect-ratio: 1 / 1 e max-width: 550px. Garanta que seja amigável para telas de smartphones (Mobile-First).

* Tipografia: Adicione um título elegante e minimalista acima do relógio (ex: 'Quantum Clock') usando fontes do sistema sem serifa, espaçamento de letras largo (letter-spacing) e um gradiente neon sutil no texto.

* Controles: Crie um painel flutuante, translúcido (backdrop-filter: blur), compacto e responsivo na parte inferior para o usuário controlar as opções: um Switch Toggle para ligar/desligar a pulsação e um Select Dropdown para mudar o tema de cores.

2. Arquitetura do Canvas e Otimização de Performance

* Suporte High-DPI: Implemente uma função de redimensionamento (resize) que detecte o window.devicePixelRatio do dispositivo para ajustar a escala do contexto do Canvas, evitando que as partículas fiquem borradas em telas Retina ou Mobile.

* Teto de Partículas: O sistema deve suportar mais de 1.400 partículas simultâneas sem perder frames, mantendo a renderização cravada a 60 FPS estáveis via requestAnimationFrame.

3. Sistema de Partículas de Fundo (Poeira Estelar Cósmica)

* Densidade: Instancie uma pool estática de cerca de 800 partículas leves, flutuantes e translúcidas preenchendo todo o fundo do canvas.

* Movimento: Elas devem flutuar continuamente para cima com velocidades verticais aleatórias e sutis. Ao saírem do topo da tela, devem reaparecer na base.

* Interação: Quando o mouse ou o toque na tela passar por elas, essas partículas de fundo também devem sofrer uma deflexão de vento fluido e brilhar temporariamente (aumentar a opacidade).

4. Estrutura do Relógio Analógico (Física de Mola e Densidade)

* Aro Externo: Composto por um círculo denso de aproximadamente 240 partículas.

* Marcadores Horários: Desenhe todos os 12 números do relógio usando partículas. Para economizar performance, mapeie as silhuetas dos números matematicamente através de matrizes de coordenadas relativas unidimensionais (offsets), em vez de rasterizar imagens ou fontes pesadas.

* Ponteiros (Horas, Minutos e Segundos): Cada ponteiro deve ser uma linha fluida feita de uma fileira densa de partículas com tamanhos decrescentes (Ponteiro de Horas: mais curto e espesso; Minutos: médio; Segundos: longo e ultra-fino).

* Tempo de Alta Fidelidade (Segundos Fluidos): O relógio deve mostrar a hora real do sistema em tempo real. O movimento dos ponteiros deve ser contínuo e fluido. Para isso, calcule o ângulo somando os milissegundos atuais aos segundos (segundos + milissegundos / 1000).

5. Mecânica Física e Interação (Spring Physics + Orbit)

* Comportamento da Mola: Cada partícula do relógio deve possuir propriedades individuais de velocidade (vx, vy), atração de mola (spring = 0.07) e amortecimento (damping = 0.80).

* Efeito de Campo Magnético (Mouse/Touch): Implemente listeners unificados para Mouse e Touch (garantindo funcionamento perfeito no mobile). Quando o cursor/dedo entrar em um raio de ação perto do relógio, as partículas afetadas devem sofrer uma força composta por:

  1. Força Radial: Uma repulsão que empurra a partícula para longe do cursor.

  2. Força Orbital: Uma aceleração angular (trigonométrica) que faz a partícula orbitar/girar suavemente ao redor do cursor.

* Retorno Elástico Orgânico: Quando o cursor se afasta, as partículas devem 'chicotear' e oscilar suavemente de volta às suas posições geométricas originais (Aro, Números ou Ponteiros) usando a física elástica amortecida, sem trepidações (jittering).

6. Efeitos Visuais (VFX)

* Trail Efeito Névoa: No início da função de renderização principal, limpe o Canvas desenhando um retângulo preto com opacidade estrita (ex: rgba(2, 3, 6, 0.18)), criando um rastro brilhante e persistente nas partículas em movimento.

* Neon Glow Seletivo: Ative o filtro nativo de sombreamento do Canvas (ctx.shadowBlur e ctx.shadowColor) exclusivamente no momento de desenhar os ponteiros para dar um aspecto energético de neon brilhante super forte, desativando-o logo em seguida para não gargalar a performance do restante da aplicação.

* Pulsação Rítmica: Se o controle de pulsação estiver ativado, o aro externo e o brilho do relógio devem pulsar suavemente (contrair e expandir de tamanho em escala microscópica) seguindo uma onda senoidal baseada nos milissegundos do relógio atual.

7. Temas de Cores (Paletas)
Configure três temas alternáveis dinamicamente:

1. Neon Glow (Padrão): Elementos em Ciano/Azul, Ponteiro de Horas Roxo, Ponteiro de Segundos Rosa Neon.

2. Cyberpunk: Elementos Amarelos, Ponteiro de Horas Rosa/Magenta, Segundos Ciano.

3. Minimal Stark: Todo o relógio em variações elegantes de Branco e Cinza Escala.

Escreva o código de forma extremamente limpa, modular, amplamente comentada em português explicativo e focada em performance de GPU desktop e mobile.