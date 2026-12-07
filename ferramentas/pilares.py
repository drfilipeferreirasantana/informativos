"""Páginas-pilar (guias completos por tema), pedidas pelo Dr. Filipe em 14/11/2026.

Um pilar explica o tema do começo ao fim e aponta para cada informativo do assunto. Para o Google,
mostra que o site cobre o tema por inteiro. Cada seção lista os informativos pelo slug: só aparecem
os já publicados; os programados entram sozinhos no dia em que forem ao ar.
"""

PILARES = {
    "divorcio": {
        "pagina": "divorcio.html",
        "area": "familia",
        "foto": "divorcio-sem-concordancia-do-outro",  # foto do topo e do cartão (assets/fotos/posts/)
        "titulo": "Divórcio: guia completo",
        "titulo_google": "Divórcio: como funciona, partilha de bens, guarda e pensão",
        "descricao": ("Guia completo do divórcio: quem pode pedir, cartório ou Justiça, partilha de bens conforme "
                      "o regime, guarda dos filhos, pensão alimentícia e união estável, com links para cada informativo."),
        "destaque": "Para se divorciar não é preciso motivo, prazo nem a concordância do outro.",
        "resumo": ("O que muda de um caso para outro é o caminho (cartório ou Justiça) e o que precisa ser decidido "
                   "junto: a divisão dos bens, a guarda e a convivência com os filhos e a pensão."),
        "atualizado": "2026-12-06",
        "secoes": [
            ("Quem pode pedir o divórcio?",
             ["Qualquer um dos cônjuges, a qualquer tempo. Desde a Emenda Constitucional 66/2010 não existe prazo "
              "mínimo de casamento nem de separação, e ninguém precisa provar culpa ou motivo.",
              "Se o outro não quiser, o divórcio sai do mesmo jeito, pela Justiça. A discordância pode atrasar a "
              "divisão dos bens ou a definição da guarda, mas não impede o fim do casamento."],
             ["divorcio-sem-concordancia-do-outro"]),
            ("Divórcio em cartório ou na Justiça?",
             ["Quando o casal está de acordo, o divórcio pode ser feito por escritura em cartório, com advogado, "
              "em poucos dias. Havendo filhos menores, o cartório é possível quando guarda, convivência e pensão "
              "já foram resolvidas na Justiça.",
              "Sem acordo, o caminho é a ação de divórcio. O juiz pode decretar o divórcio logo no início e "
              "deixar a partilha e as questões dos filhos para seguir depois."],
             ["@cartorio", "divorcio-em-cartorio-com-filhos-menores", "divorcio-sem-partilha-de-bens"]),
            ("Dá para fazer o divórcio on-line, de outra cidade?",
             ["Na maioria dos casos, sim. Com o casal de acordo, a escritura de divórcio pode ser feita por "
              "videoconferência, com assinatura digital, na plataforma e-Notariado dos cartórios (Provimento CNJ "
              "149/2023, art. 287). A escritura continua exigindo advogado (CPC, art. 733, § 2º).",
              "Sem acordo, o processo também é eletrônico: as audiências podem ser feitas por videoconferência "
              "(CPC, art. 236, § 3º, e art. 334, § 7º), e muitos tribunais oferecem o Juízo 100% Digital, em que "
              "todos os atos são praticados a distância (Resolução CNJ 345/2020).",
              "A ação corre no domicílio de quem tem a guarda do filho incapaz; sem filho incapaz, no último "
              "domicílio do casal; e, se nenhum dos dois mora mais lá, no domicílio de quem é processado "
              "(CPC, art. 53, I). A partilha dos bens pode ficar para depois (Código Civil, art. 1.581)."],
             ["@cartorio", "divorcio-em-cartorio-com-filhos-menores", "divorcio-sem-concordancia-do-outro"]),
            ("Como fica a partilha de bens?",
             ["Depende do regime de bens. Na comunhão parcial, que vale para quem casou sem pacto, divide-se pela "
              "metade o que foi comprado durante o casamento. Ficam de fora os bens de antes do casamento e o que "
              "cada um recebeu por herança ou doação.",
              "Entram na conta também o FGTS depositado durante o casamento, as dívidas feitas em favor da família, "
              "a parte paga do imóvel financiado e as quotas de empresa. A separação de fato marca o fim dessa "
              "comunhão: o que cada um compra depois, em regra, não se divide."],
             ["regimes-de-bens-qual-a-diferenca", "fgts-entra-na-partilha-do-divorcio",
              "heranca-na-partilha-do-divorcio", "imovel-financiado-antes-do-casamento-partilha",
              "dividas-do-casal-no-divorcio", "separacao-de-fato-bens-depois",
              "mudar-regime-de-bens-depois-de-casado"]),
            ("E quando há empresa, imóveis ou investimentos?",
             ["As quotas de sociedade compradas durante o casamento entram na partilha pelo valor, mesmo que o outro "
              "cônjuge não vire sócio. Aluguéis e lucros recebidos durante o casamento também podem ser divididos, "
              "ainda que venham de bens anteriores.",
              "Se houver suspeita de bens passados para o nome da empresa ou de terceiros, a Justiça pode investigar "
              "e trazer esses bens de volta para a partilha."],
             ["divorcio-socio-de-empresa-quotas-na-partilha", "alugueis-e-lucros-entram-na-partilha",
              "bens-escondidos-na-empresa-no-divorcio", "pacto-antenupcial-e-contrato-de-convivencia"]),
            ("Como ficam os filhos?",
             ["A guarda compartilhada é a regra, mesmo quando os pais não se entendem. Ela divide as decisões sobre a "
              "vida da criança; a moradia pode ser fixada com um dos pais, com convivência ampla com o outro.",
              "Impedir o contato com o outro genitor ou falar mal dele para a criança pode configurar alienação "
              "parental, que a lei manda coibir."],
             ["guarda-compartilhada-e-a-regra", "genitor-impede-contato-com-o-filho-alienacao-parental",
              "imovel-do-ex-conjuge-moradia-dos-filhos"]),
            ("Como funciona a pensão alimentícia?",
             ["Não existe percentual fixo em lei. O valor equilibra a necessidade de quem recebe e a possibilidade de "
              "quem paga, e pode ser revisto quando a situação de um dos dois muda.",
              "A pensão não acaba sozinha aos 18 anos: o fim depende de decisão judicial, e o filho que estuda pode "
              "continuar recebendo. A pensão atrasada pode levar à prisão civil de quem deve."],
             ["valor-da-pensao-alimenticia", "revisao-do-valor-da-pensao", "pensao-nao-acaba-automaticamente-aos-18",
              "pensao-filho-na-faculdade", "prisao-por-pensao-atrasada", "avos-podem-pagar-pensao",
              "alimentos-gravidicos-pensao-na-gravidez"]),
            ("E na união estável?",
             ["Sem contrato escrito, a união estável segue as regras da comunhão parcial: o que foi comprado durante a "
              "convivência é dividido na separação. Guarda e pensão dos filhos seguem as mesmas regras do casamento."],
             ["uniao-estavel-divisao-de-bens", "pacto-antenupcial-e-contrato-de-convivencia"]),
        ],
        "documentos": ["Certidão de casamento atualizada (ou prova da união estável)",
                       "Documentos pessoais do casal e certidão de nascimento dos filhos",
                       "Lista dos bens e das dívidas, com documentos (matrículas, contratos, extratos)",
                       "Comprovantes de renda, para a discussão da pensão"],
        "faq": [
            ("Preciso ir ao cartório pessoalmente para me divorciar?",
             "Não necessariamente. O cartório pode fazer a escritura por videoconferência, com assinatura digital, pela plataforma e-Notariado (Provimento CNJ 149/2023, art. 287)."),
            ("Preciso de advogado para me divorciar?",
             "Sim. No cartório a lei exige a presença de advogado na escritura; na Justiça, o pedido também é feito por advogado."),
            ("Quanto tempo demora um divórcio?",
             "Em cartório, com tudo de acordo, costuma levar poucos dias. Na Justiça, o divórcio pode ser decretado no início, e o tempo maior fica para a partilha e as questões dos filhos quando há disputa."),
            ("Quem sai de casa perde o direito aos bens?",
             "Em regra, não: sair de casa não tira a metade dos bens comuns, e a separação de fato só encerra a comunhão para o que for comprado depois. A exceção é o abandono do lar: quem deixa o imóvel urbano do casal e a família por 2 anos pode perder a sua parte para o outro (Código Civil, art. 1.240-A)."),
            ("Posso me divorciar e dividir os bens depois?",
             "Sim. A lei permite o divórcio sem a partilha, que pode ser feita depois, por acordo ou na Justiça."),
        ],
        "base": ["Constituição Federal, art. 226, § 6º (Emenda Constitucional 66/2010)",
                 "Código Civil, arts. 1.571 a 1.582, 1.583 a 1.590, 1.658 a 1.666, 1.694 a 1.710 e 1.725",
                 "Código Civil, art. 1.240-A (usucapião familiar)",
                 "Código de Processo Civil, arts. 53, I, 236, § 3º, 334, § 7º, 528, 693 a 699 e 733",
                 "Provimento CNJ 149/2023 (Código Nacional de Normas), art. 287 (escritura por videoconferência)",
                 "Resolução CNJ 345/2020 (Juízo 100% Digital)", "Súmula 197 do STJ",
                 "Lei 12.318/2010 (alienação parental)", "Súmula 358 do STJ"],
    },
    "pensao": {
        "pagina": "pensao-alimenticia.html",
        "area": "familia",
        "foto": "valor-da-pensao-alimenticia",
        "titulo": "Pensão alimentícia: guia completo",
        "titulo_google": "Pensão alimentícia: quem tem direito, valor, até quando e o que fazer no atraso",
        "descricao": ("Guia completo da pensão alimentícia: quem tem direito, como o valor é definido, pensão na gravidez, "
                      "avós, até quando é paga, revisão e o que fazer quando atrasa, com links para cada informativo."),
        "destaque": "Não existe percentual fixo de pensão em lei.",
        "resumo": ("O valor é definido caso a caso, pela necessidade de quem recebe e pela possibilidade de quem paga, "
                   "e pode ser revisto sempre que a situação de um dos dois mudar."),
        "atualizado": "2026-11-14",
        "secoes": [
            ("Quem tem direito à pensão?",
             ["Os filhos menores têm direito à pensão dos pais, que devem sustentá-los. A obrigação também existe entre "
              "outros parentes, como pais idosos e netos, conforme a necessidade de um e a possibilidade do outro.",
              "O ex-cônjuge ou ex-companheiro pode receber pensão em situação excepcional, quando não tem como se "
              "sustentar sozinho. Em regra, ela é temporária, pelo tempo necessário para a pessoa voltar ao mercado de trabalho."],
             []),
            ("Como o valor é definido?",
             ["O juiz equilibra três pontos: o que o filho precisa (escola, saúde, alimentação, moradia), o que quem paga "
              "pode pagar e a proporção da renda de cada um dos pais. A ideia de que a pensão é sempre 30% do salário não está na lei.",
              "Quando quem paga é autônomo ou esconde a renda, contam os sinais de riqueza: carro, viagens, padrão de "
              "vida e o que aparece nas redes sociais. Para quem tem carteira assinada, o valor pode ser descontado direto do salário."],
             ["valor-da-pensao-alimenticia"]),
            ("Dá para pedir pensão na gravidez ou antes do reconhecimento da paternidade?",
             ["Sim. A gestante pode pedir alimentos gravídicos para as despesas da gravidez, com base em indícios da "
              "paternidade. Depois do nascimento, eles viram pensão para o filho.",
              "Quando o pai não reconhece o filho, a ação de investigação de paternidade pode vir junto com o pedido de "
              "pensão. Quem se recusa a fazer o exame de DNA tem a paternidade presumida."],
             ["alimentos-gravidicos-pensao-na-gravidez", "reconhecimento-de-paternidade-dna"]),
            ("Se o pai ou a mãe não pode pagar, os avós pagam?",
             ["Os avós podem ser chamados, mas só de forma complementar: quando os pais não pagam ou pagam menos do que o "
              "filho precisa. Antes, é preciso mostrar que se tentou cobrar de quem deve em primeiro lugar."],
             ["avos-podem-pagar-pensao"]),
            ("Até quando a pensão é paga?",
             ["A pensão não acaba sozinha quando o filho faz 18 anos. Para parar de pagar, é preciso pedir à Justiça a "
              "exoneração, e o filho tem a chance de mostrar que ainda precisa.",
              "O filho que estuda, em faculdade ou curso técnico, costuma continuar recebendo até o fim do curso. Os "
              "tribunais usam com frequência a idade de 24 anos como referência."],
             ["pensao-nao-acaba-automaticamente-aos-18", "pensao-filho-na-faculdade"]),
            ("Dá para aumentar ou diminuir a pensão?",
             ["Sim, quando a situação muda: o filho passa a ter gastos maiores, quem paga passa a ganhar mais, perde o "
              "emprego ou tem outro filho. O pedido é feito em ação revisional, e o valor só muda com decisão ou acordo homologado.",
              "Enquanto isso, o valor antigo continua valendo. Parar de pagar por conta própria gera dívida e pode levar à prisão."],
             ["revisao-do-valor-da-pensao"]),
            ("E se a pensão atrasar?",
             ["A pensão atrasada pode ser cobrada na Justiça. Para as três últimas parcelas vencidas antes da cobrança e as "
              "que vencerem durante o processo, cabe a prisão civil de 1 a 3 meses de quem deve.",
              "Também são possíveis a penhora de bens e salário, o protesto da dívida, a inclusão do nome em cadastro de "
              "inadimplentes e, em alguns casos, a suspensão da carteira de motorista e do passaporte."],
             ["prisao-por-pensao-atrasada"]),
        ],
        "documentos": ["Certidão de nascimento do filho",
                       "Comprovantes dos gastos do filho: escola, plano de saúde, remédios, alimentação, moradia",
                       "O que souber da renda de quem paga: emprego, holerite, bens, padrão de vida",
                       "Decisão ou acordo de pensão anterior, se houver, e o controle dos pagamentos"],
        "faq": [
            ("A pensão é sempre 30% do salário?",
             "Não. A lei não fixa percentual. O valor depende da necessidade do filho e da possibilidade de quem paga, e 30% é só um número que aparece em muitos acordos."),
            ("Quem está desempregado precisa pagar pensão?",
             "Sim. O desemprego não acaba com a obrigação. Ele pode justificar um pedido de revisão do valor, mas parar de pagar por conta própria gera dívida."),
            ("A pensão pode ser descontada direto do salário?",
             "Sim. Quando quem paga tem carteira assinada ou é servidor, o juiz pode mandar a empresa descontar a pensão na folha e depositar direto para o filho."),
            ("Ex-mulher ou ex-marido tem direito a pensão?",
             "Só em situação excepcional, quando não consegue se sustentar sozinho. Em regra, a pensão entre ex-cônjuges é temporária."),
        ],
        "base": ["Constituição Federal, art. 229",
                 "Código Civil, arts. 1.694 a 1.710",
                 "Lei 5.478/1968 (Lei de Alimentos) e Lei 11.804/2008 (alimentos gravídicos)",
                 "Código de Processo Civil, arts. 139, IV, e 528 a 533",
                 "Súmulas 301, 309, 358 e 596 do STJ"],
    },
    "guarda": {
        "pagina": "guarda-dos-filhos.html",
        "area": "familia",
        "foto": "guarda-compartilhada-e-a-regra",
        "titulo": "Guarda dos filhos: guia completo",
        "titulo_google": "Guarda dos filhos: compartilhada ou unilateral, convivência, mudança de cidade e alienação parental",
        "descricao": ("Guia completo da guarda dos filhos: guarda compartilhada e unilateral, com quem a criança mora, "
                      "convivência e visitas, avós, mudança de cidade, viagem e alienação parental, com links para cada informativo."),
        "destaque": "A guarda compartilhada é a regra, mesmo quando os pais não se entendem.",
        "resumo": ("Ela divide entre os dois as decisões importantes sobre a vida do filho. Onde a criança mora e como é a "
                   "convivência com cada um são definidos à parte, sempre pelo que for melhor para ela."),
        "atualizado": "2026-11-14",
        "secoes": [
            ("Guarda compartilhada ou unilateral: qual a diferença?",
             ["Na guarda compartilhada, pai e mãe decidem juntos sobre escola, saúde, religião e outras questões importantes "
              "da vida do filho. Desde 2014, a lei manda o juiz aplicá-la mesmo sem acordo entre os pais.",
              "A guarda unilateral, com um só dos pais, fica para casos excepcionais: quando um deles declara que não quer a "
              "guarda, não tem condições de exercê-la ou há risco de violência doméstica. Quem não tem a guarda continua com "
              "o direito e o dever de acompanhar a vida do filho e de pedir informações à escola e aos médicos."],
             ["guarda-compartilhada-e-a-regra"]),
            ("Com quem a criança mora?",
             ["Guarda compartilhada não significa que a criança passa metade do tempo em cada casa. Normalmente se define uma "
              "casa de referência, onde ela mora, e uma convivência ampla e equilibrada com o outro.",
              "A escolha da casa de referência leva em conta a rotina da criança, a escola, quem já cuida dela no dia a dia "
              "e, conforme a idade, a opinião dela."],
             []),
            ("Como funciona a convivência (as \"visitas\")?",
             ["A convivência é direito do filho, não só do pai ou da mãe. O acordo ou a decisão do juiz costuma fixar fins de "
              "semana alternados, um ou dois dias na semana, a divisão de feriados, férias escolares e datas como "
              "aniversário, Dia dos Pais e Dia das Mães.",
              "Os avós também têm direito de conviver com os netos e podem pedir isso na Justiça."],
             []),
            ("E quando um dos pais impede o contato com o filho?",
             ["Impedir a convivência, mudar de endereço sem avisar ou falar mal do outro para a criança pode configurar "
              "alienação parental. A Justiça pode advertir, ampliar a convivência de quem foi prejudicado, aplicar multa, "
              "determinar acompanhamento psicológico e, em casos graves, mudar a guarda.",
              "Vale guardar provas: mensagens, conversas, registros de visitas que não aconteceram e testemunhas."],
             ["genitor-impede-contato-com-o-filho-alienacao-parental"]),
            ("Um dos pais pode mudar de cidade com o filho?",
             ["A mudança que afasta a criança do outro genitor precisa ser combinada ou autorizada pela Justiça, porque altera "
              "a convivência. A guarda compartilhada continua possível mesmo com os pais em cidades diferentes.",
              "Para viajar ao exterior, o filho menor precisa da autorização dos dois pais quando vai com só um deles. Dentro "
              "do Brasil, a viagem com um dos pais não depende de autorização do outro."],
             []),
            ("Guarda compartilhada acaba com a pensão?",
             ["Não. A pensão continua devida, em regra por quem não mora com a criança, porque a guarda trata das decisões e "
              "a pensão trata das despesas. O valor leva em conta a renda de cada um e o tempo que o filho passa com cada um."],
             ["@pensao"]),
            ("A guarda pode ser mudada depois?",
             ["Sim. A guarda e a convivência podem ser revistas sempre que a situação mudar: mudança de cidade, nova rotina "
              "da criança, descumprimento do acordo ou situação de risco. O pedido é feito ao juiz, que decide pelo melhor "
              "interesse do filho."],
             []),
        ],
        "documentos": ["Certidão de nascimento do filho",
                       "Acordo ou decisão de guarda e convivência já existente, se houver",
                       "Comprovantes da rotina da criança: escola, médico, atividades e quem cuida no dia a dia",
                       "Mensagens e registros que mostrem dificuldades na convivência, se houver"],
        "faq": [
            ("A guarda compartilhada exige que a criança fique metade do tempo com cada um?",
             "Não. A criança costuma ter uma casa de referência, e o tempo com o outro genitor é fixado de forma equilibrada, conforme a rotina dela."),
            ("A partir de que idade o filho pode escolher com quem morar?",
             "A lei não fixa uma idade. O juiz ouve a criança ou o adolescente conforme a maturidade, e a opinião dele pesa mais quanto mais velho for, mas a decisão é pelo melhor interesse dele."),
            ("Quem não paga pensão perde o direito de ver o filho?",
             "Não. Pensão e convivência são coisas separadas. A pensão atrasada se cobra na Justiça, e a convivência continua sendo direito do filho."),
            ("Os avós podem pedir para ver os netos?",
             "Sim. O Código Civil garante aos avós o direito de convivência com os netos, que pode ser fixado pelo juiz."),
        ],
        "base": ["Constituição Federal, art. 227",
                 "Código Civil, arts. 1.583 a 1.590 e 1.634",
                 "Lei 13.058/2014 (guarda compartilhada) e Lei 14.713/2023 (violência doméstica e guarda)",
                 "Lei 12.318/2010 (alienação parental)",
                 "Estatuto da Criança e do Adolescente, arts. 83 a 85"],
    },
    "rescisao": {
        "pagina": "rescisao.html",
        "area": "trabalhista",
        "foto": "demissao-por-acordo-o-que-recebe",
        "titulo": "Rescisão: guia completo",
        "titulo_google": "Rescisão do contrato de trabalho: o que recebe em cada tipo de demissão",
        "descricao": ("Guia da rescisão trabalhista: o que recebe quem é demitido sem justa causa, por justa causa, "
                      "por acordo ou pede rescisão indireta, prazo de pagamento, FGTS, seguro-desemprego e prazo "
                      "para cobrar, com links para cada informativo."),
        "destaque": "O que você recebe depende de como o contrato acabou.",
        "resumo": ("Demissão sem justa causa, justa causa, pedido de demissão, acordo e rescisão indireta pagam "
                   "verbas diferentes. Saber em qual caso você está é o primeiro passo para conferir o acerto."),
        "atualizado": "2026-12-05",
        "secoes": [
            ("Fui demitido sem justa causa. O que recebo?",
             ["Saldo de salário, aviso prévio, férias vencidas e proporcionais com um terço, 13º proporcional, "
              "saque do FGTS com a multa de 40% sobre os depósitos e, cumpridos os requisitos, o seguro-desemprego.",
              "O aviso prévio é de 30 dias para quem tem até 1 ano na empresa, com mais 3 dias por ano trabalhado, "
              "até o total de 90 dias (Lei 12.506/2011)."],
             ["aviso-previo-reducao-de-jornada", "plano-de-saude-depois-da-demissao-posso-continuar",
              "gestante-pode-ser-demitida", "dispensa-discriminatoria-doenca-grave"]),
            ("Qual o prazo para a empresa pagar?",
             ["A empresa tem até 10 dias, contados do fim do contrato, para pagar as verbas e entregar os "
              "documentos da rescisão (CLT, art. 477, § 6º).",
              "Se atrasar, deve ao empregado uma multa igual a um salário (CLT, art. 477, § 8º)."],
             ["como-cobrar-fgts-atrasado"]),
            ("E se a demissão foi por justa causa?",
             ["Quem sai por justa causa recebe o saldo de salário e as férias vencidas com um terço. Perde o aviso "
              "prévio, as férias proporcionais, o 13º proporcional, a multa do FGTS e o seguro-desemprego.",
              "A justa causa só vale nos casos da lei (CLT, art. 482) e precisa ser provada pela empresa. Quando "
              "ela não se sustenta, a Justiça pode convertê-la em demissão sem justa causa, com todas as verbas."],
             ["@justa", "demitido-por-justa-causa-o-que-recebe", "justa-causa-como-reverter"]),
            ("Quando a culpa é da empresa: rescisão indireta",
             ["Se a empresa descumpre o contrato, por exemplo atrasando salário ou não depositando o FGTS, ou trata o "
              "empregado com rigor excessivo, ele pode pedir a rescisão indireta (CLT, art. 483).",
              "Reconhecida, a lei prevê o aviso prévio (CLT, art. 487, § 4º), o saque do FGTS (Lei 8.036/1990, art. 20, I) e o "
              "seguro-desemprego (Lei 7.998/1990, art. 2º, I). Nos casos de descumprimento do "
              "contrato, o empregado pode pedir a rescisão continuando ou não no serviço até a decisão (CLT, art. 483, § 3º)."],
             ["@indireta", "rescisao-indireta-o-que-recebe", "salario-atrasado-rescisao-indireta"]),
            ("E a demissão por acordo?",
             ["Desde 2017 a lei permite encerrar o contrato por acordo. Nesse caso o aviso prévio indenizado e a "
              "multa do FGTS caem pela metade, as demais verbas são pagas por inteiro, o saque do FGTS fica limitado "
              "a 80% e não há seguro-desemprego (CLT, art. 484-A)."],
             ["demissao-por-acordo-o-que-recebe", "pdv-plano-de-demissao-voluntaria-quitacao"]),
            ("Qual o prazo para cobrar na Justiça?",
             ["Dois anos depois do fim do contrato. Dentro desse prazo, podem ser cobrados os direitos dos últimos "
              "cinco anos (Constituição Federal, art. 7º, XXIX)."],
             ["o-que-interrompe-prazo-acao-trabalhista", "como-provar-vinculo-sem-carteira"]),
        ],
        "documentos": ["Carteira de trabalho (física ou digital)",
                       "Termo de rescisão e comprovante do pagamento",
                       "Contracheques dos últimos meses",
                       "Extrato do FGTS",
                       "Carta de demissão ou aviso, e mensagens sobre a saída"],
        "faq": [
            ("Na demissão por acordo tenho seguro-desemprego?",
             "Não. A lei diz que o acordo não dá acesso ao seguro-desemprego (CLT, art. 484-A, § 2º)."),
            ("A empresa não pagou a rescisão em 10 dias. E agora?",
             "O atraso dá ao empregado o direito a uma multa igual a um salário, além das verbas (CLT, art. 477, §§ 6º e 8º)."),
            ("Quanto tempo de aviso prévio eu tenho?",
             "30 dias até 1 ano de empresa, mais 3 dias por ano trabalhado, até 90 dias no total (Lei 12.506/2011)."),
        ],
        "base": ["Constituição Federal, art. 7º, XXIX",
                 "CLT, arts. 146, 147, 477, 482, 483 e 484-A",
                 "Lei 12.506/2011 (aviso prévio proporcional)",
                 "Lei 8.036/1990, art. 18, § 1º, e art. 20, I (multa e saque do FGTS)",
                 "Lei 4.090/1962, art. 3º (13º na rescisão)",
                 "Lei 7.998/1990, art. 3º (seguro-desemprego)"],
    },
    "indireta": {
        "pagina": "rescisao-indireta.html",
        "area": "trabalhista",
        "foto": "rescisao-indireta",
        "titulo": "Rescisão indireta: guia completo",
        "titulo_google": "Rescisão indireta: quando a empresa dá motivo, o que recebe e como pedir",
        "descricao": ("Guia da rescisão indireta: os casos da lei (CLT, art. 483), FGTS não depositado, salário "
                      "atrasado, horas extras não pagas, quando dá para continuar trabalhando, o que recebe e o "
                      "prazo para pedir na Justiça."),
        "destaque": "Quando quem descumpre o contrato é a empresa, o empregado pode encerrá-lo sem perder direitos.",
        "resumo": ("A rescisão indireta é a justa causa do empregador. Ela vale nos casos da CLT, art. 483, e é "
                   "reconhecida pela Justiça do Trabalho. Saber o motivo, juntar a prova e agir no tempo certo "
                   "faz a diferença."),
        "atualizado": "2026-12-07",
        "secoes": [
            ("O que é a rescisão indireta?",
             ["É o fim do contrato por culpa da empresa. A CLT, art. 483, diz que o empregado pode considerar "
              "rescindido o contrato quando o empregador comete uma falta grave prevista na lei.",
              "Os casos da lei são: exigir serviço superior às forças do empregado, proibido por lei, contrário aos "
              "bons costumes ou alheio ao contrato; tratar o empregado com rigor excessivo; expor o empregado a "
              "perigo manifesto de mal considerável; não cumprir as obrigações do contrato; praticar ato lesivo da "
              "honra e boa fama do empregado ou da família dele; ofendê-lo fisicamente, salvo em legítima defesa; e "
              "reduzir o trabalho por peça ou tarefa de modo a diminuir muito o salário (CLT, art. 483, alíneas a a g)."],
             ["rescisao-indireta", "assedio-no-trabalho-o-que-a-empresa-deve-fazer", "acumulo-de-funcao-dois-cargos"]),
            ("FGTS não depositado e salário atrasado",
             ["Deixar de depositar o FGTS ou depositá-lo de forma irregular é descumprimento do contrato (CLT, art. "
              "483, d). O Tribunal Superior do Trabalho fixou, em julgamento de recurso repetitivo (Tema 70), que essa "
              "falta autoriza a rescisão indireta, sem exigir que o empregado reaja de imediato.",
              "Salário atrasado também é descumprimento das obrigações do contrato. Os extratos do FGTS e os "
              "contracheques são a prova principal."],
             ["fgts-nao-depositado", "salario-atrasado-rescisao-indireta", "@fgts"]),
            ("Horas extras e intervalo não pagos",
             ["O TST também fixou, em recurso repetitivo (Tema 85), que deixar de pagar horas extras e de conceder o "
              "intervalo de forma habitual autoriza a rescisão indireta."],
             ["@jornada"]),
            ("Posso continuar trabalhando enquanto o processo corre?",
             ["Nos casos de descumprimento do contrato (alínea d) e de redução do trabalho por peça ou tarefa "
              "(alínea g), o empregado pode pedir a rescisão e continuar no serviço até a decisão final (CLT, art. "
              "483, § 3º). Nos demais casos, a lei não traz essa opção expressa, e a forma de sair deve ser avaliada "
              "antes, caso a caso."],
             []),
            ("O que recebe na rescisão indireta?",
             ["A lei prevê expressamente: aviso prévio (CLT, art. 487, § 4º), proporcional ao tempo de casa, de 30 "
              "até 90 dias (Lei 12.506/2011); saque do FGTS (Lei 8.036/1990, art. 20, I); e seguro-desemprego, "
              "cumpridos os requisitos (Lei 7.998/1990, art. 2º, I). Entram ainda o saldo de salário, as férias com um "
              "terço e o 13º proporcional.",
              "A multa de 40% do FGTS está na lei para a despedida sem justa causa (Lei 8.036/1990, art. 18, § 1º); na "
              "rescisão indireta, ela é pedida na mesma ação, porque a saída se deu por culpa da empresa.",
              "Reconhecida a rescisão indireta em juízo, também é devida a multa por atraso no pagamento das verbas, "
              "igual a um salário (CLT, art. 477, § 8º; TST, recurso repetitivo, Tema 52)."],
             ["rescisao-indireta-o-que-recebe", "@rescisao", "@justa"]),
            ("Como provar e qual o prazo?",
             ["Junte extratos do FGTS, contracheques, cartões de ponto, mensagens e o nome de quem presenciou os fatos. "
              "Quem alega a falta da empresa precisa prová-la.",
              "O prazo para ir à Justiça é de dois anos depois do fim do contrato, cobrando os direitos dos últimos "
              "cinco anos (Constituição Federal, art. 7º, XXIX)."],
             ["o-que-interrompe-prazo-acao-trabalhista"]),
        ],
        "documentos": ["Carteira de trabalho (física ou digital)",
                       "Extrato do FGTS (aplicativo FGTS)",
                       "Contracheques dos últimos meses",
                       "Cartões de ponto ou registros de jornada",
                       "Mensagens, e-mails e nomes de testemunhas dos fatos"],
        "faq": [
            ("Rescisão indireta é a mesma coisa que pedir demissão?",
             "Não. No pedido de demissão a iniciativa é do empregado, sem culpa da empresa. Na rescisão indireta, a "
             "saída se dá por falta grave da empresa (CLT, art. 483)."),
            ("Tenho direito a seguro-desemprego na rescisão indireta?",
             "Sim, cumpridos os requisitos: a lei inclui a despedida indireta (Lei 7.998/1990, art. 2º, I)."),
            ("Posso sacar o FGTS?",
             "Sim. A lei permite o saque na despedida sem justa causa, inclusive a indireta (Lei 8.036/1990, art. 20, I)."),
        ],
        "base": ["Constituição Federal, art. 7º, XXIX",
                 "CLT, arts. 477, §§ 6º e 8º, 483 e 487, § 4º",
                 "Lei 8.036/1990, art. 18, § 1º, e art. 20, I",
                 "Lei 7.998/1990, art. 2º, I",
                 "Lei 12.506/2011 (aviso prévio proporcional)",
                 "TST, incidentes de recursos repetitivos, Temas 52, 70 e 85"],
    },
    "justa": {
        "pagina": "justa-causa.html",
        "area": "trabalhista",
        "foto": "justa-causa-como-reverter",
        "titulo": "Justa causa: guia completo",
        "titulo_google": "Justa causa: quando cabe, o que o trabalhador perde e como reverter",
        "descricao": ("Guia da justa causa: as faltas da lei (CLT, art. 482), o que o trabalhador perde, quem "
                      "precisa provar, como a Justiça pode reverter a dispensa e o prazo para pedir."),
        "destaque": "A justa causa é a punição mais pesada do contrato de trabalho, e só vale nos casos da lei.",
        "resumo": ("Ela tira do trabalhador o aviso prévio, a multa e o saque do FGTS e o seguro-desemprego. Por "
                   "isso a empresa precisa provar a falta. Sem prova, a Justiça pode convertê-la em dispensa sem "
                   "justa causa."),
        "atualizado": "2026-12-07",
        "secoes": [
            ("Quando a empresa pode dar justa causa?",
             ["Só nos casos da lei. A CLT, art. 482, lista: ato de improbidade (desonestidade); incontinência de "
              "conduta ou mau procedimento; negociação habitual que concorra com a empresa ou prejudique o serviço; "
              "condenação criminal definitiva sem suspensão da pena; desídia (desleixo no serviço); embriaguez "
              "habitual ou em serviço; violação de segredo da empresa; indisciplina ou insubordinação; abandono de "
              "emprego; ofensa à honra ou agressão física no serviço, salvo legítima defesa; ofensa ou agressão "
              "contra o empregador e os superiores, salvo legítima defesa; prática constante de jogos de azar; e "
              "perda da habilitação profissional por conduta dolosa do empregado.",
              "A recusa sem justificativa de usar o equipamento de proteção fornecido pela empresa, ou de seguir as "
              "instruções de segurança, também é ato faltoso (CLT, art. 158, parágrafo único)."],
             ["justa-causa-como-a-empresa-deve-aplicar", "faltas-permitidas-sem-desconto"]),
            ("O que o trabalhador perde?",
             ["Quem sai por justa causa recebe o saldo de salário e as férias vencidas com um terço (CLT, art. 146).",
              "Perde as férias proporcionais (CLT, art. 146, parágrafo único), o aviso prévio, a multa de 40% do FGTS "
              "(a lei a prevê só na despedida sem justa causa: Lei 8.036/1990, art. 18, § 1º), o saque do FGTS na "
              "saída (Lei 8.036/1990, art. 20, I) e o seguro-desemprego (Lei 7.998/1990, art. 3º).",
              "O saldo do FGTS não se perde: fica na conta e pode ser sacado nas outras situações da lei."],
             ["demitido-por-justa-causa-o-que-recebe", "@fgts"]),
            ("Quem precisa provar a falta?",
             ["A empresa. A justa causa impede o pagamento das verbas da dispensa, e cabe a quem é processado provar "
              "o fato que impede o direito do trabalhador (CLT, art. 818, II).",
              "Na análise do caso, pesam perguntas como: a punição veio logo depois da falta? Foi proporcional ao que "
              "aconteceu? O trabalhador já tinha sido advertido ou suspenso antes? O mesmo fato foi punido duas vezes?"],
             ["justa-causa-como-reverter"]),
            ("Como reverter a justa causa?",
             ["Pela ação na Justiça do Trabalho. Quando a justa causa não se sustenta, a dispensa passa a valer como "
              "sem justa causa, e o trabalhador pode receber as verbas que tinha perdido.",
              "A prova costuma estar na carta de dispensa, nas advertências, nos cartões de ponto, nas mensagens e "
              "nos colegas que presenciaram os fatos."],
             ["justa-causa-como-reverter", "@rescisao"]),
            ("E se o motivo da saída foi uma falta da empresa?",
             ["Quando quem descumpre o contrato é o empregador, o caminho é o inverso: a rescisão indireta, prevista "
              "na CLT, art. 483."],
             ["@indireta"]),
            ("Qual o prazo para pedir?",
             ["Dois anos depois do fim do contrato, cobrando os direitos dos últimos cinco anos (Constituição "
              "Federal, art. 7º, XXIX)."],
             ["o-que-interrompe-prazo-acao-trabalhista"]),
        ],
        "documentos": ["Carta ou comunicado de dispensa",
                       "Advertências e suspensões recebidas",
                       "Termo de rescisão e comprovante do pagamento",
                       "Cartões de ponto, mensagens e e-mails sobre o fato",
                       "Nomes de quem presenciou os fatos"],
        "faq": [
            ("Um atraso isolado dá justa causa?",
             "Em regra, não. A justa causa só vale nos casos da CLT, art. 482, e a empresa precisa provar a falta "
             "(CLT, art. 818, II). Falta leve e isolada costuma ser punida com advertência ou suspensão."),
            ("Quem foi demitido por justa causa recebe seguro-desemprego?",
             "Não. A lei dá o seguro-desemprego ao trabalhador dispensado sem justa causa (Lei 7.998/1990, art. 3º)."),
            ("Perco o FGTS que já está depositado?",
             "Não. O saque na saída não é permitido, mas o saldo continua na conta e pode ser sacado nas outras "
             "situações da Lei 8.036/1990, art. 20."),
        ],
        "base": ["Constituição Federal, art. 7º, XXIX",
                 "CLT, arts. 146, 158, parágrafo único, 482 e 818, II",
                 "Lei 8.036/1990, art. 18, § 1º, e art. 20",
                 "Lei 7.998/1990, art. 3º"],
    },
    "vinculo": {
        "pagina": "trabalho-sem-carteira.html",
        "area": "trabalhista",
        "foto": "trabalho-sem-carteira-assinada",
        "titulo": "Trabalho sem carteira e vínculo: guia completo",
        "titulo_google": "Trabalho sem carteira assinada e contratado como PJ: quando há vínculo de emprego",
        "descricao": ("Guia do trabalho sem carteira assinada: quando existe vínculo de emprego (CLT, arts. 2º e 3º), "
                      "o prazo da empresa para registrar, como provar, quem é contratado como PJ, o julgamento no STF, "
                      "FGTS, INSS e o prazo para pedir."),
        "destaque": "Quem trabalha como empregado tem os direitos de empregado, com ou sem carteira assinada.",
        "resumo": ("O que define o emprego é a forma como o trabalho acontece, não o papel assinado. Trabalho pessoal, "
                   "habitual, pago e sob as ordens de alguém é emprego, e a Justiça do Trabalho pode reconhecê-lo."),
        "atualizado": "2026-12-07",
        "secoes": [
            ("Quando existe vínculo de emprego?",
             ["Empregado é a pessoa física que presta serviço de natureza não eventual a um empregador, sob a "
              "dependência dele e mediante salário (CLT, art. 3º). Empregador é quem assume os riscos da atividade e "
              "admite, assalaria e dirige a prestação pessoal do serviço (CLT, art. 2º).",
              "Em outras palavras: é você quem trabalha, não manda outra pessoa no seu lugar; o trabalho se repete; "
              "você recebe por ele; e cumpre ordens, horários e regras da empresa. Presentes esses sinais, há emprego, "
              "com ou sem carteira assinada."],
             ["trabalho-sem-carteira-assinada"]),
            ("A empresa tem prazo para assinar a carteira?",
             ["Sim. O empregador tem 5 dias úteis para anotar na carteira de trabalho a data de admissão, a "
              "remuneração e as condições especiais (CLT, art. 29). Hoje a carteira é digital, e o trabalhador deve "
              "ter acesso às anotações em até 48 horas (CLT, art. 29, § 8º).",
              "Manter empregado sem registro sujeita a empresa a multa administrativa por empregado (CLT, art. 47)."],
             []),
            ("Como provar o vínculo sem carteira?",
             ["A prova do contrato de trabalho pode ser feita por todos os meios permitidos em direito (CLT, art. "
              "456): mensagens com ordens e horários, comprovantes de pagamento, crachá, uniforme, fotos no local, "
              "escalas e testemunhas.",
              "Se a empresa nega que houve trabalho e dispensa, cabe a ela provar quando o contrato terminou (Súmula "
              "212 do TST, reafirmada em recurso repetitivo, Tema 278)."],
             ["como-provar-vinculo-sem-carteira"]),
            ("E quem foi contratado como PJ ou autônomo?",
             ["A CLT diz que são nulos os atos feitos para fraudar a aplicação das suas regras (CLT, art. 9º). Ao mesmo "
              "tempo, a contratação de autônomo que cumpre as formalidades legais afasta a condição de empregado "
              "(CLT, art. 442-B).",
              "A validade da contratação como PJ está em julgamento no STF (Tema 1.389). Em abril de 2025, o relator "
              "suspendeu os processos sobre o tema em todo o país. Em junho de 2026, a suspensão foi retirada na "
              "primeira e na segunda instância da Justiça do Trabalho; depois do julgamento no Tribunal Regional, os "
              "processos voltam a ficar suspensos até a decisão final do STF.",
              "Os casos de motoristas e entregadores de aplicativo ficaram fora dessa suspensão e são discutidos em "
              "outro processo no STF (Tema 1.291)."],
             ["contratado-como-pj-vinculo-de-emprego", "pj-e-terceirizado-quando-a-empresa-corre-risco"]),
            ("O que muda quando o vínculo é reconhecido?",
             ["A carteira passa a ser anotada com o período real, e o empregador deve depositar o FGTS do período, 8% "
              "da remuneração de cada mês (Lei 8.036/1990, art. 15). Entram também as verbas do contrato, como 13º e "
              "férias, e as da saída, conforme o modo como o contrato terminou.",
              "Para o INSS, o tempo de serviço precisa de início de prova material da época dos fatos; testemunha "
              "sozinha não basta (Lei 8.213/1991, art. 55, § 3º)."],
             ["@rescisao", "@fgts"]),
            ("Qual o prazo para pedir?",
             ["Dois anos depois do fim do contrato, cobrando os créditos dos últimos cinco anos (Constituição Federal, "
              "art. 7º, XXIX; CLT, art. 11).",
              "O pedido só de anotação na carteira para prova junto à Previdência Social não segue esses prazos (CLT, "
              "art. 11, § 1º)."],
             ["o-que-interrompe-prazo-acao-trabalhista"]),
        ],
        "documentos": ["Mensagens com ordens, horários e cobranças",
                       "Comprovantes de pagamento (Pix, recibos, extratos)",
                       "Crachá, uniforme, fotos e escalas",
                       "Contrato de PJ ou de prestação de serviços, se houver",
                       "Nomes de colegas que trabalharam com você"],
        "faq": [
            ("Trabalho sem carteira tem direito a FGTS?",
             "Reconhecido o vínculo, o empregador deve depositar o FGTS do período, 8% da remuneração de cada mês "
             "(Lei 8.036/1990, art. 15)."),
            ("Quanto tempo a empresa tem para assinar a carteira?",
             "5 dias úteis a partir da admissão (CLT, art. 29)."),
            ("O STF já decidiu sobre quem é contratado como PJ?",
             "Até a última notícia oficial do STF que lemos (18/06/2026), não havia tese fixada no Tema 1.389. Os "
             "processos andam na primeira e na segunda instância e ficam suspensos depois, até a decisão final."),
        ],
        "base": ["Constituição Federal, art. 7º, XXIX",
                 "CLT, arts. 2º, 3º, 9º, 11, 29, 47, 442-B e 456",
                 "Lei 8.036/1990, art. 15",
                 "Lei 8.213/1991, art. 55, § 3º",
                 "TST, Súmula 212 e recurso repetitivo, Tema 278",
                 "STF, Temas 1.389 e 1.291 (em julgamento)"],
    },
    "testamento": {
        "pagina": "testamento-e-planejamento-da-heranca.html",
        "area": "sucessoes",
        "foto": "herdeiro-nao-paga-dividas-alem-da-heranca",
        "titulo": "Testamento e planejamento da herança: guia completo",
        "titulo_google": "Testamento: como fazer, quanto se pode deixar e como planejar a herança",
        "descricao": ("Guia do testamento: quem pode fazer, a parte da herança que é livre e a que é dos herdeiros "
                      "necessários, os tipos de testamento, doação em vida, como mudar o testamento e o prazo para "
                      "contestar."),
        "destaque": "Planejar a herança em vida evita dúvidas e brigas depois.",
        "resumo": ("Com herdeiros necessários, metade da herança é livre para o testamento e a outra metade é deles "
                   "por lei. O testamento, a doação em vida e a escolha do regime de bens são as ferramentas que a "
                   "lei oferece para organizar a sucessão."),
        "atualizado": "2026-12-07",
        "secoes": [
            ("Quem pode fazer testamento?",
             ["Toda pessoa capaz pode dispor dos seus bens por testamento, para depois da morte (Código Civil, art. "
              "1.857). Podem testar os maiores de 16 anos; não podem os que, no momento, não tiverem pleno "
              "discernimento (art. 1.860).",
              "O testamento também pode trazer disposições que não são de patrimônio, como o reconhecimento de um "
              "filho ou orientações pessoais (art. 1.857, § 2º)."],
             []),
            ("Quanto da herança posso deixar a quem eu quiser?",
             ["Havendo herdeiros necessários, o testador só pode dispor da metade da herança (art. 1.789). A outra "
              "metade, chamada legítima, pertence por lei aos herdeiros necessários: descendentes, ascendentes e "
              "cônjuge (arts. 1.845 e 1.846).",
              "Sem testamento, a herança segue a ordem da lei: descendentes, em concorrência com o cônjuge conforme o "
              "regime de bens; depois ascendentes, também com o cônjuge; depois o cônjuge; e por fim os parentes "
              "colaterais (art. 1.829)."],
             ["separacao-total-de-bens-heranca-do-conjuge", "@partilha"]),
            ("Quais são os tipos de testamento?",
             ["A lei prevê três formas comuns: o público, o cerrado e o particular (art. 1.862).",
              "O público é escrito pelo tabelião no livro de notas, lido em voz alta ao testador e a duas "
              "testemunhas e assinado por todos (art. 1.864). O cerrado é escrito pelo testador ou a seu pedido e "
              "aprovado pelo tabelião, na presença de duas testemunhas (art. 1.868). O particular é escrito pelo "
              "próprio testador e lido e assinado na presença de pelo menos três testemunhas (art. 1.876).",
              "Para deixar coisas de pouco valor, como roupas, joias de uso pessoal ou orientações sobre o enterro, "
              "basta um escrito particular datado e assinado, o codicilo (art. 1.881).",
              "O testamento feito por duas pessoas no mesmo documento, um em favor do outro, é proibido (art. 1.863)."],
             []),
            ("E a doação em vida?",
             ["A doação de pais para filhos, ou de um cônjuge ao outro, é adiantamento do que cabe a eles na "
              "herança (art. 544). E é nula a doação na parte que passar do que o doador poderia deixar em testamento "
              "naquele momento (art. 549).",
              "Por isso, doar em vida exige conta: o que foi doado volta à conta da legítima no inventário (art. "
              "1.847)."],
             ["heranca-na-partilha-do-divorcio"]),
            ("Posso mudar o testamento?",
             ["Sim. O testamento é ato pessoal e pode ser mudado a qualquer tempo (art. 1.858). A revogação é feita "
              "pelo mesmo modo e forma em que o testamento pode ser feito, e pode ser total ou parcial (arts. 1.969 e "
              "1.970)."],
             []),
            ("Depois da morte: inventário e prazo para contestar",
             ["Com a morte, abre-se o inventário, onde se apuram os bens, as dívidas e a parte de cada herdeiro. O "
              "herdeiro não responde por dívidas do falecido além do valor da herança (art. 1.792).",
              "O direito de contestar a validade do testamento termina em cinco anos, contados do registro do "
              "testamento (art. 1.859)."],
             ["herdeiro-nao-paga-dividas-alem-da-heranca", "@inventario"]),
        ],
        "documentos": ["Documentos pessoais e certidão de casamento ou de união estável",
                       "Certidões de nascimento dos filhos",
                       "Matrículas dos imóveis e documentos dos veículos",
                       "Extratos de investimentos e contratos de empresas",
                       "Doações já feitas aos filhos ou ao cônjuge"],
        "faq": [
            ("Posso deixar tudo para uma pessoa só?",
             "Só se não houver herdeiros necessários. Havendo descendentes, ascendentes ou cônjuge, o testamento "
             "alcança apenas a metade da herança (Código Civil, arts. 1.789 e 1.845)."),
            ("Testamento feito em casa vale?",
             "O testamento particular vale se for lido e assinado na presença de pelo menos três testemunhas, que "
             "também assinam (Código Civil, art. 1.876)."),
            ("Casal pode fazer um testamento só, juntos?",
             "Não. A lei proíbe o testamento conjuntivo; cada um faz o seu (Código Civil, art. 1.863)."),
        ],
        "base": ["Código Civil, arts. 544 e 549 (doação)",
                 "Código Civil, arts. 1.789, 1.829, 1.845, 1.846 e 1.847 (herdeiros e legítima)",
                 "Código Civil, arts. 1.857 a 1.864, 1.868, 1.876 e 1.881 (testamento e codicilo)",
                 "Código Civil, arts. 1.969 e 1.970 (revogação) e 1.792 (dívidas)"],
    },
    "cartorio": {
        "pagina": "divorcio-em-cartorio-e-online.html",
        "area": "familia",
        "foto": "divorcio-em-cartorio-com-filhos-menores",
        "titulo": "Divórcio em cartório e on-line: guia completo",
        "titulo_google": "Divórcio em cartório e divórcio on-line: requisitos, filhos menores, documentos e passo a passo",
        "descricao": ("Guia do divórcio em cartório: quando pode, como fica com filhos menores, partilha de bens, "
                      "documentos, divórcio por videoconferência no e-Notariado, procuração para quem mora longe e "
                      "gratuidade."),
        "destaque": "Com o casal de acordo, o divórcio pode sair por escritura, sem processo na Justiça.",
        "resumo": ("O divórcio consensual pode ser feito por escritura pública em cartório, com advogado, sem "
                   "homologação do juiz. A escritura pode ser feita a distância, por videoconferência, e o cônjuge que "
                   "mora longe pode ser representado por procuração."),
        "atualizado": "2026-12-07",
        "secoes": [
            ("Quando o divórcio pode ser feito em cartório?",
             ["Quando o casal está de acordo. O divórcio consensual pode ser feito por escritura pública, não "
              "havendo nascituro ou filhos incapazes e observados os requisitos legais (CPC, art. 733). Não há prazo "
              "mínimo de casamento: o casamento civil pode ser dissolvido pelo divórcio (Constituição Federal, art. "
              "226, § 6º).",
              "A escritura não depende de homologação judicial e serve para o registro civil, o registro de imóveis, "
              "o Detran e os bancos (CPC, art. 733, § 1º; Resolução CNJ 35/2007, art. 3º). A mesma regra vale para a "
              "extinção consensual da união estável (art. 46-A)."],
             ["@divorcio"]),
            ("E quando há filhos menores?",
             ["O cartório também é possível, desde que guarda, convivência e pensão dos filhos menores ou incapazes "
              "já tenham sido resolvidas antes na Justiça, o que fica escrito na escritura (Resolução CNJ 35/2007, "
              "art. 34, § 2º). Na dúvida sobre o interesse da criança, o tabelião leva a questão ao juiz (art. 34, § "
              "3º).",
              "O casal também declara ao tabelião que não há gravidez, ou que não tem conhecimento dela (art. 34, § "
              "1º)."],
             ["divorcio-em-cartorio-com-filhos-menores", "@guarda", "@pensao"]),
            ("Precisa de advogado?",
             ["Sim. O tabelião só lavra a escritura se o casal estiver assistido por advogado ou defensor público, "
              "cujo nome e assinatura constam do ato (CPC, art. 733, § 2º). O mesmo advogado pode atender os dois. O "
              "tabelião não pode indicar advogado (Resolução CNJ 35/2007, arts. 8º e 9º)."],
             []),
            ("Posso escolher o cartório?",
             ["Sim. A escolha do tabelião de notas é livre, qualquer que seja o domicílio das partes ou o lugar dos "
              "bens (Lei 8.935/1994, art. 8º; Resolução CNJ 35/2007, art. 1º).",
              "Quem já tem um processo de divórcio na Justiça pode pedir a suspensão por 30 dias ou desistir dele "
              "para fazer pelo cartório (art. 2º)."],
             []),
            ("Dá para fazer on-line, de outra cidade ou de outro país?",
             ["O ato notarial eletrônico é feito por videoconferência, com assinatura digital pela plataforma "
              "e-Notariado, e todos os tabeliães do país devem oferecer esse serviço (Provimento CNJ 149/2023, arts. "
              "284, 286 e 287). O ato eletrônico vale como instrumento público para os registros e os bancos (art. "
              "312), e uma parte pode assinar no cartório e a outra a distância (art. 313).",
              "Outra saída é a procuração: o cônjuge pode ser representado por procurador com procuração pública, "
              "com poderes especiais, as cláusulas essenciais do divórcio e validade de 30 dias (Resolução CNJ "
              "35/2007, art. 36).",
              "Qual cartório pode fazer o ato a distância segue regras de competência próprias do ato eletrônico "
              "(Provimento CNJ 149/2023, art. 289); por isso, o cartório é escolhido caso a caso."],
             []),
            ("Como fica a partilha dos bens?",
             ["A escritura separa o que é de cada um e o que é do casal, conforme o regime de bens (Resolução CNJ "
              "35/2007, art. 37). Se um passa ao outro bem próprio, ou se a divisão do patrimônio comum for desigual, "
              "é preciso comprovar o pagamento do imposto sobre a parte transferida (art. 38).",
              "A partilha também pode ficar para depois: o divórcio pode ser concedido sem a partilha (Código Civil, "
              "art. 1.581)."],
             ["divorcio-sem-partilha-de-bens", "@partilha"]),
            ("E se não houver acordo?",
             ["Sem acordo, o caminho é a ação de divórcio na Justiça. O processo é eletrônico e pode ser acompanhado "
              "a distância."],
             ["divorcio-sem-concordancia-do-outro", "@divorcio"]),
        ],
        "documentos": ["Certidão de casamento atualizada",
                       "Documento de identidade e CPF dos dois",
                       "Pacto antenupcial, se houver",
                       "Certidão de nascimento dos filhos e a decisão judicial sobre guarda e pensão, se houver filhos menores",
                       "Documentos dos imóveis, veículos e demais bens a partilhar"],
        "faq": [
            ("Quanto tempo de casamento é preciso para se divorciar?",
             "Nenhum. A Constituição permite o divórcio sem prazo (Constituição Federal, art. 226, § 6º)."),
            ("Quem não pode pagar a escritura tem alguma saída?",
             "Sim. A gratuidade alcança a escritura de divórcio, bastando declarar que não há condições de pagar os "
             "emolumentos, mesmo com advogado constituído (Resolução CNJ 35/2007, arts. 6º e 7º)."),
            ("A escritura de divórcio é sigilosa?",
             "Não. A Resolução CNJ 35/2007, art. 42, diz que não há sigilo na escritura pública de divórcio consensual."),
        ],
        "base": ["Constituição Federal, art. 226, § 6º",
                 "CPC, art. 733",
                 "Código Civil, art. 1.581",
                 "Lei 8.935/1994, art. 8º",
                 "Resolução CNJ 35/2007, arts. 1º, 2º, 3º, 6º a 9º, 34, 36 a 38, 42 e 46-A (redação da Resolução CNJ 571/2024)",
                 "Provimento CNJ 149/2023 (Código Nacional de Normas), arts. 284, 286, 287, 289, 312 e 313"],
    },
    "fgts": {
        "pagina": "fgts-e-seguro-desemprego.html",
        "area": "trabalhista",
        "foto": "multa-de-40-do-fgts",
        "titulo": "FGTS e seguro-desemprego na saída: guia completo",
        "titulo_google": "FGTS e seguro-desemprego na demissão: quem saca, multa de 40%, parcelas e prazo",
        "descricao": ("Guia do FGTS e do seguro-desemprego na saída do emprego: quando dá para sacar, multa de 40%, "
                      "saque-aniversário, acordo, rescisão indireta, quem tem direito ao seguro, número de parcelas "
                      "e FGTS não depositado, com links para cada informativo."),
        "destaque": "Na demissão sem justa causa, o trabalhador saca o FGTS e recebe a multa de 40% sobre todos os depósitos.",
        "resumo": ("O que você recebe do FGTS e do seguro-desemprego depende de como o contrato acabou e, no FGTS, "
                   "de ter optado ou não pelo saque-aniversário."),
        "atualizado": "2026-12-06",
        "secoes": [
            ("Quando posso sacar o FGTS na saída?",
             ["Na demissão sem justa causa, inclusive na rescisão indireta, e nos casos de culpa recíproca e força "
              "maior (Lei 8.036/1990, art. 20, I). Também quando a empresa fecha ou encerra o estabelecimento (art. 20, II).",
              "Na demissão por acordo, o saque fica limitado a 80% do saldo (CLT, art. 484-A, § 1º). Quem pede "
              "demissão ou sai por justa causa não saca o saldo por esse motivo."],
             ["demissao-por-acordo-o-que-recebe", "rescisao-indireta-o-que-recebe"]),
            ("Como funciona a multa de 40%?",
             ["Na demissão sem justa causa, a empresa deposita 40% sobre tudo o que foi depositado durante o "
              "contrato, com correção e juros (Lei 8.036/1990, art. 18, § 1º). Não é só sobre o último ano.",
              "Na culpa recíproca ou força maior reconhecida pela Justiça do Trabalho, a multa é de 20% "
              "(art. 18, § 2º). No acordo, cai pela metade (CLT, art. 484-A, I, b)."],
             ["multa-de-40-do-fgts", "o-que-conferir-no-termo-de-rescisao"]),
            ("Optei pelo saque-aniversário. O que muda na demissão?",
             ["Quem está no saque-aniversário não saca o saldo da conta quando é demitido (Lei 8.036/1990, "
              "art. 20-A, § 2º, II), mas recebe a multa de 40% normalmente (art. 20-D, § 7º).",
              "Dá para voltar ao saque-rescisão, mas a mudança só vale no primeiro dia do 25º mês depois do pedido "
              "(art. 20-C, § 1º, I). Vale a modalidade em que você estava no dia da demissão (art. 20-C, § 2º)."],
             []),
            ("Quem tem direito ao seguro-desemprego?",
             ["Quem foi dispensado sem justa causa, inclusive na rescisão indireta (Lei 7.998/1990, art. 2º, I), e "
              "recebeu salário por pelo menos 12 dos últimos 18 meses no primeiro pedido, 9 dos últimos 12 meses no "
              "segundo e cada um dos últimos 6 meses nos seguintes (art. 3º, I).",
              "Também é preciso não ter renda própria suficiente para se manter nem receber benefício contínuo da "
              "Previdência, com exceções como o auxílio-acidente (art. 3º, III e V). Na demissão por acordo, não há "
              "seguro-desemprego (CLT, art. 484-A, § 2º)."],
             ["demissao-por-acordo-o-que-recebe"]),
            ("Quantas parcelas eu recebo e quando posso pedir?",
             ["De 3 a 5 parcelas, conforme os meses trabalhados nos 36 meses antes da dispensa: 5 parcelas com 24 "
              "meses ou mais; 4 parcelas de 12 a 23 meses; 3 parcelas a partir do segundo pedido, com menos de 12 "
              "meses (Lei 7.998/1990, art. 4º). Fração de 15 dias ou mais conta como mês inteiro (art. 4º, § 3º).",
              "O pedido pode ser feito a partir do 7º dia depois da rescisão (art. 6º) e tem prazo final: não deixe "
              "para depois. O benefício é suspenso quando você começa em novo emprego (art. 7º, I)."],
             []),
            ("E se a empresa não depositou o FGTS?",
             ["O depósito é obrigatório todo mês, e o extrato mostra cada um. A empresa que atrasa paga correção, "
              "juros e multa sobre o valor (Lei 8.036/1990, art. 22).",
              "O próprio trabalhador pode cobrar na Justiça do Trabalho os depósitos que faltam (art. 25). Deixar de "
              "depositar o FGTS também pode justificar a rescisão indireta."],
             ["fgts-nao-depositado", "como-cobrar-fgts-atrasado", "salario-atrasado-rescisao-indireta"]),
        ],
        "documentos": ["Carteira de trabalho (física ou digital)",
                       "Termo de rescisão e comprovante do pagamento",
                       "Extrato do FGTS de todo o contrato",
                       "Contracheques dos últimos meses",
                       "Comunicação de dispensa e guias do seguro-desemprego, se a empresa entregou"],
        "faq": [
            ("Quem pede demissão saca o FGTS?",
             "Não pelo pedido de demissão. O saque na saída é previsto para a demissão sem justa causa, a rescisão indireta, a culpa recíproca, a força maior e o acordo (Lei 8.036/1990, art. 20, I e I-A)."),
            ("Quem está no saque-aniversário perde a multa de 40%?",
             "Não. A multa é paga normalmente; o que não se saca é o saldo da conta (Lei 8.036/1990, arts. 20-A e 20-D, § 7º)."),
            ("Na demissão por acordo tenho seguro-desemprego?",
             "Não. A lei diz que o acordo não dá acesso ao seguro-desemprego (CLT, art. 484-A, § 2º)."),
            ("Quantas parcelas do seguro-desemprego eu recebo?",
             "De 3 a 5, conforme os meses trabalhados nos 36 meses antes da dispensa (Lei 7.998/1990, art. 4º)."),
        ],
        "base": ["Lei 8.036/1990, arts. 18, §§ 1º e 2º, 20, I, I-A e II, 20-A a 20-D, 22 e 25",
                 "Lei 13.932/2019 (saque-aniversário)",
                 "Lei 7.998/1990, arts. 2º, 3º, 4º, 6º e 7º",
                 "CLT, arts. 483 e 484-A"],
    },
    "insalubridade": {
        "pagina": "insalubridade-e-periculosidade.html",
        "area": "trabalhista",
        "foto": "adicional-de-insalubridade",
        "titulo": "Insalubridade e periculosidade: guia completo",
        "titulo_google": "Insalubridade e periculosidade: adicional de 10%, 20%, 40% e 30%, perícia, motociclista e aposentadoria especial",
        "descricao": ("Guia da insalubridade e da periculosidade: quem tem direito, quanto vale cada adicional, se dá para "
                      "receber os dois, o papel do EPI e da perícia, motociclista, gestante e aposentadoria especial, com "
                      "links para cada informativo."),
        "destaque": "Insalubridade vale 10%, 20% ou 40% do salário mínimo; periculosidade, 30% do salário-base.",
        "resumo": ("Insalubre é o trabalho que expõe a agentes nocivos à saúde acima dos limites do Ministério do Trabalho; "
                   "perigoso é o que expõe a risco acentuado, como inflamáveis, explosivos, eletricidade, violência na "
                   "segurança e uso de motocicleta. Cada um dá direito a um adicional, e quem tem os dois escolhe um."),
        "atualizado": "2026-12-06",
        "secoes": [
            ("O que é trabalho insalubre?",
             ["É a atividade que, pela natureza, pelas condições ou pelos métodos de trabalho, expõe o empregado a agentes "
              "nocivos à saúde acima dos limites de tolerância fixados pelo Ministério do Trabalho (CLT, arts. 189 e 190). "
              "A lista está na Norma Regulamentadora 15, com anexos sobre ruído, calor, frio, umidade, radiações, vibração, "
              "agentes químicos, poeiras e agentes biológicos.",
              "O adicional é de 40%, 20% ou 10% do salário mínimo, conforme o grau seja máximo, médio ou mínimo (CLT, "
              "art. 192). Com mais de um agente, conta só o de grau mais alto (NR-15, item 15.3)."],
             ["adicional-de-insalubridade"]),
            ("O que é trabalho perigoso?",
             ["É a atividade que expõe o trabalhador, de forma permanente, a risco acentuado por inflamáveis, explosivos ou "
              "energia elétrica, por roubos ou violência física na segurança pessoal ou patrimonial, ou por acidentes e "
              "violência na atividade dos agentes de trânsito (CLT, art. 193, I a III). O trabalho em motocicleta também é "
              "considerado perigoso (art. 193, § 4º).",
              "O adicional é de 30% sobre o salário, sem gratificações, prêmios ou participação nos lucros (art. 193, § 1º)."],
             ["seguranca-do-trabalho-o-que-a-empresa-e-obrigada-a-ter"]),
            ("Motociclista tem direito à periculosidade?",
             ["Pela Norma Regulamentadora 16, Anexo V, em vigor desde 03/04/2026, é perigosa a atividade com uso de "
              "motocicleta no deslocamento em vias abertas à circulação pública. Ficam fora, entre outros, o trajeto de casa "
              "para o trabalho e o uso eventual ou por tempo muito reduzido (NR-16, Anexo V, itens 3.1 e 3.2)."],
             ["motoboy-adicional-de-periculosidade"]),
            ("Posso receber insalubridade e periculosidade juntas?",
             ["Não. Quem tem direito aos dois escolhe o adicional de insalubridade, se for mais vantajoso (CLT, art. 193, "
              "§ 2º). Na prática, a escolha recai sobre o de maior valor."],
             []),
            ("O EPI tira o direito ao adicional?",
             ["Só se eliminar ou neutralizar de fato o agente, mantendo a exposição dentro dos limites de tolerância (CLT, "
              "art. 191). O adicional deixa de ser devido quando o risco é eliminado (art. 194).",
              "A empresa deve fornecer o equipamento adequado e em bom estado (CLT, art. 166), e o laudo que caracteriza a "
              "insalubridade ou a periculosidade deve ficar à disposição dos trabalhadores e do sindicato (NR-15, item "
              "15.4.1.3; NR-16, item 16.3.1)."],
             []),
            ("Como se prova? A perícia é obrigatória?",
             ["A caracterização e o grau são definidos por perícia de médico do trabalho ou engenheiro do trabalho. Quando o "
              "adicional é pedido na Justiça, o juiz nomeia o perito (CLT, art. 195, caput e § 2º).",
              "A norma coletiva pode tratar do enquadramento do grau de insalubridade (CLT, art. 611-A, XII), mas não pode "
              "suprimir nem reduzir o adicional nem as normas de saúde e segurança (art. 611-B, XVII e XVIII)."],
             []),
            ("Gestante e lactante em local insalubre",
             ["A empregada gestante deve ser afastada das atividades insalubres de qualquer grau, e a lactante também, sem "
              "perder a remuneração, incluído o adicional (CLT, art. 394-A; STF, ADI 5.938). Se não houver local salubre na "
              "empresa, o afastamento é tratado como gravidez de risco, com salário-maternidade (art. 394-A, § 3º)."],
             ["gestante-pode-ser-demitida"]),
            ("Insalubridade conta para a aposentadoria?",
             ["A aposentadoria especial depende da prova de exposição efetiva a agentes nocivos, não do nome da profissão "
              "(Lei 8.213/1991, art. 57, §§ 3º e 4º; Emenda Constitucional 103/2019, art. 19, § 1º). A prova é feita pelo "
              "Perfil Profissiográfico Previdenciário (PPP), que a empresa deve manter atualizado e entregar ao trabalhador "
              "na rescisão (Lei 8.213/1991, art. 58, §§ 1º e 4º)."],
             ["motorista-aposentadoria-especial", "@acidente"]),
        ],
        "documentos": ["Contracheques (para ver se o adicional é pago e sobre qual base)",
                       "Descrição do cargo e das tarefas",
                       "PPP (Perfil Profissiográfico Previdenciário)",
                       "Fichas de entrega de EPI",
                       "Convenção coletiva da categoria"],
        "faq": [
            ("Quanto é o adicional de insalubridade?",
             "40%, 20% ou 10% do salário mínimo, conforme o grau seja máximo, médio ou mínimo (CLT, art. 192)."),
            ("Quanto é o adicional de periculosidade?",
             "30% do salário, sem gratificações, prêmios ou participação nos lucros (CLT, art. 193, § 1º)."),
            ("Dá para receber os dois adicionais?",
             "Não. Quem tem direito aos dois escolhe um deles (CLT, art. 193, § 2º)."),
            ("Quem decide se o trabalho é insalubre?",
             "A perícia de médico do trabalho ou engenheiro do trabalho, pelas normas do Ministério do Trabalho (CLT, art. 195)."),
        ],
        "base": ["Constituição Federal, art. 7º, XXIII",
                 "CLT, arts. 166, 189 a 195, 394-A, 611-A, XII, e 611-B, XVII e XVIII",
                 "Normas Regulamentadoras 15 e 16 do Ministério do Trabalho e Emprego (Portaria MTE 2.021/2025)",
                 "Lei 8.213/1991, arts. 57 e 58; Emenda Constitucional 103/2019, art. 19, § 1º",
                 "STF, ADI 5.938"],
    },
    "acidente": {
        "pagina": "acidente-de-trabalho-e-doenca-ocupacional.html",
        "area": "trabalhista",
        "foto": "acidente-de-trabalho-pensao-da-empresa",
        "titulo": "Acidente de trabalho e doença ocupacional: guia completo",
        "titulo_google": "Acidente de trabalho e doença ocupacional: CAT, auxílio do INSS, estabilidade de 12 meses e indenização",
        "descricao": ("Guia do acidente de trabalho e da doença ocupacional: o que conta como acidente, acidente no "
                      "trajeto, CAT, auxílio do INSS, estabilidade de 12 meses, indenização da empresa e pensão, com "
                      "links para cada informativo."),
        "destaque": "Doença causada pelo trabalho também conta como acidente de trabalho.",
        "resumo": ("Acidente de trabalho é o que acontece pelo exercício do trabalho e causa lesão, perda ou redução da "
                   "capacidade de trabalhar. A doença profissional e a doença do trabalho são tratadas como acidente. "
                   "Além do benefício do INSS, a empresa pode ter de indenizar."),
        "atualizado": "2026-12-06",
        "secoes": [
            ("O que é acidente de trabalho?",
             ["É o que acontece pelo exercício do trabalho e causa lesão ou perturbação que leve à morte ou à perda ou "
              "redução, permanente ou temporária, da capacidade para o trabalho (Lei 8.213/1991, art. 19).",
              "Também contam a agressão sofrida no local e no horário do trabalho, a contaminação acidental na atividade, "
              "o acidente em viagem a serviço e o acidente no percurso de casa para o trabalho ou do trabalho para casa, "
              "qualquer que seja o meio de locomoção (art. 21, II, III e IV). Nos intervalos de refeição e descanso no local "
              "de trabalho, o empregado é considerado no exercício do trabalho (art. 21, § 1º)."],
             ["acidente-com-maquina-empresa-responde-sem-culpa", "perda-de-dedo-mao-ou-braco-no-trabalho-indenizacao"]),
            ("Doença causada pelo trabalho conta?",
             ["Sim. A doença profissional, ligada a uma atividade, e a doença do trabalho, adquirida pelas condições em que "
              "o trabalho é feito, são consideradas acidente de trabalho (Lei 8.213/1991, art. 20, I e II). Mesmo a doença "
              "fora da lista oficial pode ser reconhecida, se resultou das condições do trabalho (art. 20, § 2º).",
              "Não contam como doença do trabalho a degenerativa, a ligada à idade e a que não causa incapacidade (art. 20, "
              "§ 1º). Quando o trabalho contribuiu para o problema, mesmo sem ser a única causa, também é acidente (art. 21, I). "
              "O INSS reconhece a natureza acidentária quando há relação estatística entre a atividade da empresa e a "
              "doença, o chamado nexo técnico epidemiológico (art. 21-A)."],
             ["burnout-doenca-do-trabalho", "motorista-doenca-de-coluna-e-acidente-de-trabalho"]),
            ("O que é a CAT e quem pode abrir?",
             ["A empresa deve comunicar o acidente ao INSS até o primeiro dia útil seguinte, e de imediato em caso de morte, "
              "pela Comunicação de Acidente de Trabalho (CAT); o empregado tem direito a uma cópia (Lei 8.213/1991, art. 22, "
              "caput e § 1º).",
              "Se a empresa não abrir, a CAT pode ser feita pelo próprio trabalhador, por seus dependentes, pelo sindicato, "
              "pelo médico que o atendeu ou por qualquer autoridade pública, sem prazo (art. 22, § 2º)."],
             ["seguranca-do-trabalho-o-que-a-empresa-e-obrigada-a-ter"]),
            ("Quem paga o afastamento?",
             ["Nos primeiros 15 dias de afastamento, a empresa paga o salário integral (Lei 8.213/1991, art. 60, § 3º). "
              "A partir do 16º dia, o empregado afastado por incapacidade recebe o auxílio do INSS (arts. 59 e 60).",
              "Se, depois da recuperação, ficar sequela que reduza a capacidade para o trabalho habitual, o segurado pode "
              "receber o auxílio-acidente, de 50% do salário de benefício, que é pago junto com o salário (art. 86, caput, "
              "§§ 1º e 2º)."],
             ["auxilio-doenca-quem-tem-direito", "atestmed-auxilio-doenca-sem-pericia", "auxilio-acidente-quem-tem-direito",
              "auxilio-acidente-junto-com-salario"]),
            ("Tenho estabilidade depois do acidente?",
             ["Quem sofreu acidente de trabalho tem o emprego mantido por pelo menos 12 meses depois do fim do auxílio "
              "acidentário do INSS, recebendo ou não o auxílio-acidente (Lei 8.213/1991, art. 118)."],
             ["estabilidade-depois-de-acidente-de-trabalho", "motorista-acidente-estabilidade-de-12-meses"]),
            ("A empresa tem de indenizar?",
             ["O benefício do INSS não impede a indenização da empresa quando ela age com dolo ou culpa (Constituição, "
              "art. 7º, XXVIII; Lei 8.213/1991, art. 121). Cabe à empresa cumprir as normas de segurança e fornecer o equipamento "
              "de proteção adequado, sem cobrar do empregado (CLT, arts. 157 e 166).",
              "Em atividade que expõe o trabalhador a risco especial, a empresa responde mesmo sem culpa (Código Civil, art. 927, "
              "parágrafo único; STF, Tema 932).",
              "A indenização pode incluir as despesas de tratamento, o que se deixou de ganhar e, se a capacidade de "
              "trabalho foi perdida ou reduzida, uma pensão, que pode ser pedida de uma só vez (Código Civil, arts. 949 e "
              "950). O dano moral pode ser pedido junto (CLT, art. 223-F). Os limites da CLT servem de orientação ao juiz, "
              "que pode fixar valor maior conforme o caso (STF, ADIs 6.050, 6.069 e 6.082)."],
             ["acidente-de-trabalho-pensao-da-empresa", "motorista-sequela-pensao-paga-pela-empresa",
              "dano-moral-no-trabalho", "limite-indenizacao-dano-moral-trabalhista"]),
            ("E quando o acidente leva à morte?",
             ["A família pode pedir indenização à empresa, inclusive pelo próprio sofrimento, o chamado dano em ricochete "
              "(STF, ADIs 6.050, 6.069 e 6.082), além do benefício do INSS aos dependentes."],
             ["morte-em-acidente-de-trabalho-indenizacao-familia", "morte-no-trabalho-quem-da-familia-pode-pedir-indenizacao",
              "morte-no-trabalho-como-e-calculada-a-pensao-da-familia", "motorista-pensao-por-morte-para-a-familia"]),
            ("Como provar e não perder o prazo?",
             ["Guarde a CAT, atestados, exames, laudos e as decisões do INSS, e anote quem viu o acidente. Na doença, a "
              "data do acidente é a do início da incapacidade, do afastamento compulsório ou do diagnóstico, o que vier "
              "primeiro (Lei 8.213/1991, art. 23).",
              "A cobrança contra a empresa na Justiça do Trabalho tem prazo (Constituição, art. 7º, XXIX). Não espere para "
              "buscar orientação."],
             ["inss-negou-beneficio-o-que-fazer", "@rescisao"]),
        ],
        "documentos": ["CAT (Comunicação de Acidente de Trabalho), se houver",
                       "Atestados, exames, laudos e prontuários médicos",
                       "Decisões e cartas do INSS",
                       "Contracheques e carteira de trabalho",
                       "Fotos, mensagens e nomes de quem viu o acidente"],
        "faq": [
            ("Acidente no caminho de casa para o trabalho é acidente de trabalho?",
             "Sim. A lei equipara ao acidente de trabalho o que acontece no percurso de casa para o trabalho ou do trabalho para casa, qualquer que seja o meio de locomoção (Lei 8.213/1991, art. 21, IV, d)."),
            ("A empresa não abriu a CAT. E agora?",
             "O próprio trabalhador, os dependentes, o sindicato, o médico ou qualquer autoridade pública podem abrir a CAT (Lei 8.213/1991, art. 22, § 2º)."),
            ("Quanto tempo de estabilidade tenho depois do acidente?",
             "Pelo menos 12 meses depois do fim do auxílio acidentário do INSS (Lei 8.213/1991, art. 118)."),
            ("Recebo do INSS. Ainda posso pedir indenização da empresa?",
             "Pode, quando a empresa agiu com dolo ou culpa, ou em atividade de risco especial (Constituição, art. 7º, XXVIII; STF, Tema 932)."),
        ],
        "base": ["Constituição Federal, art. 7º, XXVIII e XXIX",
                 "Lei 8.213/1991, arts. 19 a 23, 59, 60, 86, 118 e 121",
                 "Código Civil, arts. 927, parágrafo único, 949 e 950",
                 "CLT, arts. 157, 166 e 223-F",
                 "STF, Tema 932 (RE 828.040) e ADIs 6.050, 6.069 e 6.082"],
    },
    "jornada": {
        "pagina": "horas-extras-e-jornada.html",
        "area": "trabalhista",
        "foto": "horas-extras-limite-e-adicional",
        "titulo": "Horas extras e jornada de trabalho: guia completo",
        "titulo_google": "Horas extras e jornada: nova jornada de 42 horas, adicional de 50%, banco de horas e intervalo",
        "descricao": ("Guia da jornada de trabalho e das horas extras: a nova jornada de 42 horas e os 2 dias de repouso, "
                      "limite e adicional da hora extra, banco de horas, intervalo, adicional noturno, quem fica fora do "
                      "controle de jornada e como cobrar, com links para cada informativo."),
        "destaque": "A partir de 16 de dezembro de 2026, a jornada normal passa a ter no máximo 42 horas por semana.",
        "resumo": ("A Emenda Constitucional 141/2026 reduz a jornada aos poucos, até 40 horas, e garante 2 dias de repouso "
                   "por semana, sem redução de salário. O que passa do limite é hora extra, paga com pelo menos 50% a mais."),
        "atualizado": "2026-12-06",
        "secoes": [
            ("O que muda na jornada em 16 de dezembro de 2026?",
             ["A Emenda Constitucional 141, publicada em 16/10/2026, reduz a jornada normal para 40 horas semanais de forma "
              "progressiva: dois meses depois da publicação, o limite passa a 42 horas por semana; um ano depois disso, "
              "a 40 horas (EC 141/2026, art. 6º). O limite diário continua de 8 horas (Constituição, art. 7º, XIII).",
              "O repouso semanal remunerado passa a ser de 2 dias, um deles de preferência aos domingos (art. 7º, XV, na "
              "redação da EC 141/2026). A mudança vale para os contratos em vigor e não pode reduzir o salário nem o piso "
              "da categoria (EC 141/2026, art. 2º)."],
             ["16-de-dezembro-o-que-muda-na-escala-de-trabalho", "fim-da-escala-6x1-jornada-40-horas",
              "hora-extra-mais-cara-fim-da-escala-6x1"]),
            ("Quanto vale a hora extra e qual é o limite?",
             ["A hora extra vale pelo menos 50% a mais que a hora normal (Constituição, art. 7º, XVI; CLT, art. 59, § 1º). "
              "Em regra, são no máximo 2 horas extras por dia (CLT, art. 59).",
              "Com a nova jornada, o salário-hora passa a ser calculado pelo divisor 210 (42 horas) e, depois, 200 "
              "(40 horas), salvo divisor menor mais favorável ao empregado (Decreto 13.173/2026, art. 5º)."],
             ["horas-extras-limite-e-adicional", "bancario-setima-e-oitava-hora"]),
            ("Como funciona o banco de horas?",
             ["As horas a mais de um dia podem ser compensadas com folga em outro, em vez de pagas. Por acordo individual "
              "escrito, a compensação deve acontecer em até 6 meses; por convenção ou acordo coletivo, em até 1 ano, sem "
              "passar de 10 horas por dia (CLT, art. 59, §§ 2º e 5º). A compensação no mesmo mês pode ser combinada até "
              "de forma tácita (art. 59, § 6º).",
              "Hora que não foi compensada no prazo deve ser paga como extra."],
             ["banco-de-horas-como-funciona", "banco-de-horas-o-que-a-empresa-precisa-ter"]),
            ("Intervalo de almoço e descanso entre jornadas",
             ["Quem trabalha mais de 6 horas tem direito a intervalo de no mínimo 1 hora; de 4 a 6 horas, 15 minutos "
              "(CLT, art. 71). Pela lei, o intervalo não concedido é pago no período suprimido, com 50% a mais (art. 71, § 4º).",
              "Entre um dia de trabalho e outro, o descanso mínimo é de 11 horas seguidas (CLT, art. 66)."],
             ["intervalo-de-almoco", "descanso-de-11-horas-entre-jornadas"]),
            ("E o trabalho à noite?",
             ["Trabalho entre 22h e 5h é noturno: vale pelo menos 20% a mais, e cada hora noturna é contada como 52 "
              "minutos e 30 segundos (CLT, art. 73)."],
             ["adicional-noturno", "motorista-adicional-noturno"]),
            ("Quem fica fora do controle de jornada?",
             ["A lei exclui do controle de jornada quem faz trabalho externo incompatível com horário fixo, os gerentes "
              "com cargo de gestão e salário pelo menos 40% maior, e quem está em teletrabalho por produção ou tarefa "
              "(CLT, art. 62). A EC 141/2026 também exclui quem tem diploma de nível superior e ganha 2,5 vezes ou mais o "
              "teto do INSS, salvo norma coletiva ou liberalidade da empresa (art. 8º).",
              "O nome do cargo não decide: se, na prática, há horário controlado, a regra da jornada vale."],
             ["gerente-tem-direito-a-hora-extra", "vendedor-externo-hora-extra", "motorista-jornada-e-horas-extras"]),
            ("Mensagem do chefe fora do horário conta?",
             ["O comando por celular e aplicativo vale como o comando pessoal (CLT, art. 6º, parágrafo único). Ficar "
              "aguardando o chamado no descanso, sob controle da empresa, pode ser sobreaviso; trabalhar fora do horário "
              "pode ser hora extra."],
             ["responder-chefe-fora-do-horario", "sobreaviso-celular-fora-do-horario"]),
            ("Como provar e cobrar as horas extras?",
             ["Empresa com mais de 20 trabalhadores deve registrar a entrada e a saída (CLT, art. 74, § 2º). Guarde "
              "mensagens, e-mails e o que mostre o horário real.",
              "A cobrança na Justiça pode ser feita em até 2 anos depois do fim do contrato e alcança os últimos 5 anos "
              "(Constituição, art. 7º, XXIX)."],
             ["controle-de-ponto-o-que-a-empresa-precisa-saber", "motorista-controle-de-jornada", "@rescisao"]),
        ],
        "documentos": ["Contracheques (holerites) de todo o período",
                       "Espelhos ou cartões de ponto",
                       "Acordo de banco de horas ou de compensação, se houver",
                       "Mensagens, e-mails e registros que mostrem o horário real",
                       "Convenção coletiva da categoria"],
        "faq": [
            ("Quando a jornada passa a ser de 42 horas?",
             "Dois meses depois da publicação da Emenda Constitucional 141, de 16/10/2026, ou seja, a partir de 16 de dezembro de 2026; as 40 horas vêm um ano depois (EC 141/2026, art. 6º)."),
            ("A redução da jornada pode diminuir o salário?",
             "Não. A emenda proíbe qualquer redução salarial, inclusive dos pisos (EC 141/2026, art. 2º)."),
            ("Quanto vale a hora extra?",
             "Pelo menos 50% a mais que a hora normal (Constituição, art. 7º, XVI)."),
            ("Gerente tem direito a hora extra?",
             "Depende: só fica fora do controle de jornada quem tem cargo de gestão de verdade e salário pelo menos 40% maior (CLT, art. 62, II e parágrafo único)."),
        ],
        "base": ["Constituição Federal, art. 7º, XIII, XV, XVI e XXIX (Emenda Constitucional 141/2026, arts. 2º, 6º, 8º e 10)",
                 "Decreto 13.173/2026, art. 5º (divisor 210 e 200)",
                 "CLT, arts. 6º, parágrafo único, 59, 62, 66, 71, 73 e 74, § 2º"],
    },
    "uniao": {
        "pagina": "uniao-estavel.html",
        "area": "familia",
        "foto": "uniao-estavel-divisao-de-bens",
        "titulo": "União estável: guia completo",
        "titulo_google": "União estável: o que é, como registrar, divisão de bens, herança, pensão por morte e separação em cartório",
        "descricao": ("Guia da união estável: o que a caracteriza, como registrar no cartório, contrato de convivência, "
                      "divisão de bens, conversão em casamento, separação em cartório ou na Justiça, herança e pensão por "
                      "morte, com links para cada informativo."),
        "destaque": "Sem contrato escrito, a união estável segue a comunhão parcial de bens.",
        "resumo": ("União estável é a convivência pública, contínua e duradoura, com o objetivo de constituir família. "
                   "Não precisa de papel para existir, mas o registro e o contrato escrito evitam discussão sobre a data "
                   "de início, os bens e os direitos de cada um."),
        "atualizado": "2026-12-06",
        "secoes": [
            ("O que caracteriza a união estável?",
             ["É a convivência pública, contínua e duradoura, estabelecida com o objetivo de constituição de família "
              "(Código Civil, art. 1.723; Constituição, art. 226, § 3º). Vale também para casais do mesmo sexo (STF, "
              "ADI 4.277 e ADPF 132).",
              "Pessoa casada pode ter união estável se estiver separada de fato ou judicialmente (art. 1.723, § 1º). A "
              "relação com quem está impedido de casar, fora dessa hipótese, é concubinato, não união estável (art. 1.727)."],
             []),
            ("Preciso registrar a união estável?",
             ["Não é obrigatório, mas ajuda. O registro no cartório de registro civil dá efeitos perante terceiros "
              "(Provimento CNJ 149/2023, art. 537, caput e § 1º). Ele pode ser feito por escritura pública, por sentença "
              "ou por termo declaratório assinado pelo casal no cartório de registro civil de sua escolha (arts. 537, § 3º, "
              "e 538).",
              "O documento é útil para provar a data de início da união perante o INSS, o banco, o plano de saúde e, no "
              "futuro, no inventário."],
             []),
            ("Como ficam os bens?",
             ["Sem contrato escrito, aplica-se a comunhão parcial: o que foi comprado durante a convivência é dos dois "
              "(Código Civil, art. 1.725). O casal pode escolher outro regime por contrato escrito, e o regime também pode "
              "ser alterado depois, diretamente no registro civil, valendo a partir da averbação, sem retroagir "
              "(Provimento CNJ 149/2023, art. 547).",
              "Para quem tem mais de 70 anos, a lei impõe a separação de bens (art. 1.641, II), mas o Supremo Tribunal "
              "Federal admite afastar essa regra por escritura pública, também na união estável (Tema 1.236)."],
             ["uniao-estavel-divisao-de-bens", "pacto-antenupcial-e-contrato-de-convivencia", "@partilha"]),
            ("Dá para converter a união estável em casamento?",
             ["Sim. A Constituição manda a lei facilitar a conversão (art. 226, § 3º). Ela pode ser pedida ao juiz (Código "
              "Civil, art. 1.726) ou feita diretamente no cartório de registro civil (Provimento CNJ 149/2023, arts. 549 a 552), "
              "que é facultativo: a via judicial continua aberta (art. 551)."],
             []),
            ("Como separar? Dá para fazer em cartório?",
             ["Com acordo, a dissolução pode ser feita por escritura pública em cartório de notas, com advogado (CPC, "
              "art. 733), ou por termo declaratório no registro civil, também com advogado ou defensor público (Provimento "
              "CNJ 149/2023, art. 537, § 3º, IV). Não é preciso ter registrado a união antes (art. 544).",
              "Havendo filhos menores ou incapazes, o cartório só é possível depois que guarda, convivência e alimentos "
              "estiverem resolvidos na Justiça (Provimento CNJ 149/2023, art. 537, § 6º; Resolução CNJ 35/2007, arts. 34, "
              "§ 2º, e 46-A). Sem acordo, a dissolução é feita na Justiça, pelas ações de família (CPC, art. 693)."],
             ["@divorcio", "@guarda", "@pensao"]),
            ("Companheiro tem direito à herança?",
             ["Sim, nas mesmas regras do cônjuge: o Supremo Tribunal Federal declarou inconstitucional a diferença entre "
              "cônjuge e companheiro na sucessão e mandou aplicar o art. 1.829 do Código Civil aos dois (Tema 809).",
              "O companheiro sobrevivente também tem direito real de habitação no imóvel em que a família morava (Lei "
              "9.278/1996, art. 7º, parágrafo único). No inventário em cartório, o companheiro é herdeiro quando a união é "
              "reconhecida pelos demais herdeiros ou já foi reconhecida e registrada (Resolução CNJ 35/2007, art. 18)."],
             ["separacao-total-de-bens-heranca-do-conjuge", "@inventario"]),
            ("E a pensão por morte do INSS?",
             ["O companheiro é dependente do segurado, com dependência econômica presumida (Lei 8.213/1991, art. 16, I e "
              "§§ 3º e 4º). Para provar a união, o INSS exige início de prova material dos últimos 24 meses antes do óbito; "
              "testemunha sozinha não basta (art. 16, § 5º).",
              "Se a união tinha menos de 2 anos ou o segurado tinha menos de 18 contribuições, a pensão dura 4 meses, salvo "
              "morte por acidente ou doença profissional (art. 77, § 2º, V, b, e § 2º-A). Nos demais casos, a duração "
              "depende da idade de quem recebe (art. 77, § 2º, V, c)."],
             ["motorista-pensao-por-morte-para-a-familia", "pensao-por-morte-para-ex-conjuge"]),
        ],
        "documentos": ["Escritura, termo declaratório ou sentença da união estável, se houver",
                       "Contrato de convivência, se houver",
                       "Provas da convivência: comprovantes de endereço comum, conta conjunta, plano de saúde, fotos",
                       "Certidões de nascimento dos filhos",
                       "Documentos dos bens comprados durante a união"],
        "faq": [
            ("Quanto tempo de convivência é preciso para ser união estável?",
             "A lei não fixa prazo mínimo: exige convivência pública, contínua e duradoura, com o objetivo de constituir família (Código Civil, art. 1.723)."),
            ("Quem vive em união estável sem contrato tem direito à metade dos bens?",
             "Tem direito à metade do que foi comprado durante a união, pela regra da comunhão parcial (Código Civil, art. 1.725)."),
            ("Dá para registrar a união estável no cartório?",
             "Sim, por escritura pública ou por termo declaratório no cartório de registro civil; o registro é facultativo e dá efeitos perante terceiros (Provimento CNJ 149/2023, arts. 537 e 538)."),
            ("Companheiro herda como cônjuge?",
             "Sim. O STF mandou aplicar a mesma regra do art. 1.829 do Código Civil a cônjuges e companheiros (Tema 809)."),
        ],
        "base": ["Constituição Federal, art. 226, § 3º",
                 "Código Civil, arts. 1.641, II, 1.723 a 1.727 e 1.829",
                 "Código de Processo Civil, arts. 693, 732 e 733",
                 "Provimento CNJ 149/2023 (Código Nacional de Normas), arts. 537 a 553",
                 "Resolução CNJ 35/2007, arts. 18, 34, § 2º, e 46-A (redação da Resolução CNJ 571/2024)",
                 "Lei 9.278/1996, art. 7º, parágrafo único",
                 "Lei 8.213/1991, arts. 16 e 77, § 2º",
                 "STF, Tema 809 (RE 878.694), Tema 1.236 (ARE 1.309.642), ADI 4.277 e ADPF 132"],
    },
    "partilha": {
        "pagina": "partilha-e-regime-de-bens.html",
        "area": "familia",
        "foto": "regimes-de-bens-qual-a-diferenca",
        "titulo": "Partilha e regime de bens: guia completo",
        "titulo_google": "Regime de bens e partilha: o que entra na divisão no divórcio e na união estável",
        "descricao": ("Guia do regime de bens e da partilha: comunhão parcial, comunhão universal, separação de bens, "
                      "participação final nos aquestos, maiores de 70 anos, pacto antenupcial, mudança de regime, "
                      "o que entra e o que fica fora da divisão, com links para cada informativo."),
        "destaque": "Quem casa sem pacto antenupcial fica na comunhão parcial: divide-se o que foi comprado durante o casamento.",
        "resumo": ("O regime de bens decide o que é de cada um e o que é dos dois. É ele que define a partilha no "
                   "divórcio ou no fim da união estável."),
        "atualizado": "2026-12-06",
        "secoes": [
            ("Quais são os regimes de bens?",
             ["Comunhão parcial: o que foi comprado durante o casamento é dos dois; o que cada um tinha antes é só "
              "dele. Comunhão universal: em regra, tudo é dos dois, inclusive o que existia antes e as dívidas "
              "(Código Civil, art. 1.667).",
              "Separação de bens: cada um administra e pode vender o que é seu (art. 1.687). Participação final nos "
              "aquestos: cada um tem patrimônio próprio durante o casamento e, no fim, tem direito à metade do que "
              "o casal comprou nesse período (art. 1.672)."],
             ["regimes-de-bens-qual-a-diferenca"]),
            ("Quem não escolheu regime fica em qual?",
             ["Na comunhão parcial (art. 1.640). Para qualquer outro regime, é preciso pacto antenupcial por "
              "escritura pública, feito antes do casamento; sem escritura, o pacto é nulo (art. 1.653).",
              "Na união estável sem contrato escrito, também vale a comunhão parcial (art. 1.725)."],
             ["pacto-antenupcial-e-contrato-de-convivencia", "uniao-estavel-divisao-de-bens", "contrato-de-namoro-evita-uniao-estavel"]),
            ("Na comunhão parcial, o que entra e o que fica fora?",
             ["Entra o que foi comprado durante o casamento, mesmo que esteja só no nome de um (art. 1.660, I), as "
              "benfeitorias em bens particulares e os rendimentos, como aluguéis, recebidos nesse período (art. 1.660, IV e V).",
              "Fica fora o que cada um tinha ao casar, o que recebeu por herança ou doação e o que comprou com esse "
              "dinheiro no lugar (art. 1.659, I e II), além de bens de uso pessoal e instrumentos de profissão "
              "(art. 1.659, V). O FGTS depositado durante o casamento entra na partilha, segundo o Superior "
              "Tribunal de Justiça (REsp 1.399.199)."],
             ["imovel-no-nome-de-um-so-entra-na-partilha", "heranca-na-partilha-do-divorcio",
              "alugueis-e-lucros-entram-na-partilha", "fgts-entra-na-partilha-do-divorcio",
              "imovel-financiado-antes-do-casamento-partilha", "dividas-do-casal-no-divorcio"]),
            ("E as quotas de empresa?",
             ["As quotas compradas durante o casamento entram na partilha pelo valor, mesmo que o outro cônjuge não "
              "vire sócio. Se houver suspeita de bens passados para a empresa ou para terceiros, a Justiça pode "
              "investigar e trazê-los de volta à divisão."],
             ["divorcio-socio-de-empresa-quotas-na-partilha", "bens-escondidos-na-empresa-no-divorcio"]),
            ("Quem casa com mais de 70 anos fica na separação de bens?",
             ["A lei impõe a separação de bens à pessoa maior de 70 anos (art. 1.641, II). Desde 2024, o Supremo "
              "Tribunal Federal admite afastar essa regra por escritura pública, no casamento e na união estável (Tema 1.236).",
              "Mesmo na separação obrigatória, o que foi comprado durante o casamento pode ser dividido (Súmula 377 "
              "do STF), desde que se prove o esforço comum para a compra, segundo o Superior Tribunal de Justiça "
              "(EREsp 1.623.858)."],
             ["separacao-total-de-bens-heranca-do-conjuge"]),
            ("Dá para mudar o regime depois de casado?",
             ["Sim, com autorização judicial, a pedido dos dois e com justificativa, sem prejudicar direitos de "
              "terceiros, como credores (art. 1.639, § 2º)."],
             ["mudar-regime-de-bens-depois-de-casado"]),
            ("Quando a separação de fato começa, o que vem depois é dividido?",
             ["Em regra, não. Para o Superior Tribunal de Justiça, os bens comprados depois da separação de fato não "
              "entram na partilha do divórcio. Por isso, a data em que o casal se separou de fato importa e deve ser provada."],
             ["separacao-de-fato-bens-depois"]),
            ("Como e quando a partilha é feita?",
             ["Com acordo, a partilha pode ser feita junto com o divórcio, por escritura em cartório com advogado, "
              "sem nascituro nem filhos incapazes (CPC, art. 733) ou, havendo filhos menores, depois que guarda, convivência e "
              "alimentos forem resolvidos na Justiça (Resolução CNJ 35/2007, art. 34, § 2º), ou por homologação na Justiça "
              "(CPC, art. 731).",
              "O divórcio não depende da partilha (Código Civil, art. 1.581). Sem acordo sobre os bens, a partilha é "
              "feita depois, na Justiça (CPC, art. 731, parágrafo único)."],
             ["divorcio-sem-partilha-de-bens", "@divorcio"]),
        ],
        "documentos": ["Certidão de casamento atualizada, com o regime de bens (ou prova da união estável)",
                       "Pacto antenupcial ou contrato de convivência, se houver",
                       "Matrículas dos imóveis, documentos dos veículos e contratos de financiamento",
                       "Contrato social e balanços de empresa da qual um dos dois seja sócio",
                       "Extratos de contas, aplicações e FGTS, e a lista das dívidas"],
        "faq": [
            ("Imóvel só no nome de um entra na partilha?",
             "Na comunhão parcial, sim, se foi comprado durante o casamento: o nome na escritura não decide (Código Civil, art. 1.660, I)."),
            ("Herança entra na partilha do divórcio?",
             "Na comunhão parcial, não: o que cada um recebe por herança ou doação fica fora (Código Civil, art. 1.659, I)."),
            ("Quem tem mais de 70 anos pode escolher o regime?",
             "Pode, por escritura pública, conforme decidiu o Supremo Tribunal Federal no Tema 1.236; sem ela, vale a separação obrigatória (Código Civil, art. 1.641, II)."),
            ("Posso me divorciar e dividir os bens depois?",
             "Sim. O divórcio pode ser concedido sem a partilha, que é feita depois (Código Civil, art. 1.581)."),
        ],
        "base": ["Código Civil, arts. 1.581, 1.639, 1.640, 1.641, 1.653, 1.658 a 1.661, 1.667, 1.668, 1.672, 1.687 e 1.725",
                 "Código de Processo Civil, arts. 731 e 733",
                 "Súmula 377 do STF", "STF, Tema 1.236 (ARE 1.309.642)",
                 "STJ, EREsp 1.623.858 (esforço comum na separação obrigatória)",
                 "STJ, REsp 1.399.199 (FGTS na partilha)"],
    },
    "inventario": {
        "pagina": "inventario-e-heranca.html",
        "area": "sucessoes",
        "foto": "inventario-em-cartorio",
        "titulo": "Inventário e herança: guia completo",
        "titulo_google": "Inventário e herança: quem herda, cartório ou Justiça, prazo e inventário on-line",
        "descricao": ("Guia completo do inventário e da herança: quem herda, cônjuge e companheiro, testamento, "
                      "inventário em cartório ou na Justiça, inventário on-line, prazo, imposto e dívidas do falecido, "
                      "com links para cada informativo."),
        "destaque": "A herança passa aos herdeiros no momento da morte; o inventário formaliza essa passagem.",
        "resumo": ("O inventário levanta os bens e as dívidas de quem faleceu e divide o que sobra entre os herdeiros. "
                   "Com todos de acordo, ele pode ser feito em cartório, inclusive por videoconferência."),
        "atualizado": "2026-12-06",
        "secoes": [
            ("Quem herda?",
             ["Com a morte, a herança passa desde logo aos herdeiros (Código Civil, art. 1.784). A lei segue uma "
              "ordem: primeiro os filhos e netos; não havendo, os pais e avós; depois o cônjuge; por fim, irmãos, "
              "sobrinhos e tios (art. 1.829).",
              "O cônjuge pode herdar junto com os filhos ou com os pais do falecido, conforme o regime de bens. "
              "Filhos de qualquer relação, de dentro ou de fora do casamento, herdam em igualdade."],
             ["@testamento", "filho-fora-do-casamento-tem-direito-a-heranca", "separacao-total-de-bens-heranca-do-conjuge"]),
            ("E quem vivia em união estável?",
             ["O companheiro tem os mesmos direitos de herança do cônjuge. O Supremo Tribunal Federal decidiu que "
              "a diferença que o Código Civil fazia entre os dois é inconstitucional e que vale para ambos a mesma "
              "regra do casamento (Tema 809).",
              "Para isso, a união precisa estar provada. Quando não há escritura feita em vida e os herdeiros "
              "discordam, o reconhecimento é pedido na Justiça."],
             ["uniao-estavel-divisao-de-bens"]),
            ("Dá para deixar tudo para uma pessoa só por testamento?",
             ["Não, quando há herdeiros necessários: filhos e netos, pais e avós e o cônjuge (art. 1.845). Metade "
              "da herança é deles por lei, a chamada legítima (art. 1.846). O testamento decide só sobre a outra metade.",
              "Doação feita em vida a um filho, em regra, é adiantamento da herança e entra na conta da divisão."],
             ["testamento-quem-tem-filhos", "doacao-de-pai-para-filho-adiantamento-de-heranca"]),
            ("Inventário em cartório ou na Justiça?",
             ["Com todos os herdeiros maiores, capazes e de acordo, o inventário pode ser feito por escritura em "
              "cartório, sempre com advogado (CPC, art. 610). Costuma ser bem mais rápido que o processo judicial.",
              "Desde 2024, o cartório também é possível com herdeiro menor ou incapaz, se a parte dele vier em "
              "fração de cada bem e o Ministério Público concordar (Resolução CNJ 35/2007, art. 12-A). Havendo "
              "testamento, o cartório depende de autorização prévia do juiz (art. 12-B).",
              "Sem acordo entre os herdeiros, o caminho é o inventário judicial."],
             ["inventario-em-cartorio"]),
            ("Dá para fazer o inventário on-line, com herdeiros em cidades diferentes?",
             ["Sim. A escritura pode ser feita por videoconferência, com assinatura digital, na plataforma "
              "e-Notariado dos cartórios (Provimento CNJ 149/2023, art. 287). Os herdeiros não precisam se reunir "
              "no mesmo lugar, e a lei permite escolher o cartório de notas (Resolução CNJ 35/2007, art. 1º).",
              "Na Justiça, o processo também é eletrônico, e os atos podem ser acompanhados a distância pelo advogado."],
             ["inventario-em-cartorio"]),
            ("Qual o prazo para abrir o inventário?",
             ["O inventário deve começar em até 2 meses da morte e terminar nos 12 meses seguintes; o juiz pode "
              "prorrogar esses prazos (CPC, art. 611).",
              "Enquanto o inventário não termina, os bens ficam em nome do falecido: não dá para vender, transferir "
              "ou financiar com segurança."],
             ["prazo-para-abrir-inventario"]),
            ("E o imposto sobre a herança?",
             ["O imposto é o ITCMD, cobrado pelos estados. Sobre imóveis, ele é devido ao estado onde o imóvel está; "
              "sobre dinheiro, aplicações e outros bens móveis, ao estado onde morava o falecido (Constituição, "
              "art. 155, § 1º). Desde a Emenda Constitucional 132/2023, ele é progressivo: quanto maior a parte "
              "recebida, maior a alíquota.",
              "No cartório, a escritura não depende mais do pagamento prévio do imposto: o tabelião informa o fisco "
              "e os herdeiros declaram que conhecem a obrigação (Resolução CNJ 35/2007, art. 15, com a Resolução "
              "CNJ 695/2026)."],
             []),
            ("O herdeiro paga as dívidas do falecido?",
             ["Só até o valor da herança (Código Civil, art. 1.792). As dívidas são pagas com os bens deixados; o "
              "salário e os bens próprios do herdeiro não respondem pelo que passar disso.",
              "Quem não quer a herança pode renunciar, por escritura pública ou termo no processo (art. 1.806)."],
             ["herdeiro-nao-paga-dividas-alem-da-heranca"]),
            ("E o saldo de FGTS e o salário que ficaram para receber?",
             ["Valores devidos pelo empregador e saldos de FGTS e PIS-PASEP não recebidos em vida são pagos aos "
              "dependentes habilitados na Previdência e, na falta deles, aos herdeiros por alvará, sem inventário "
              "(Lei 6.858/1980, art. 1º)."],
             []),
        ],
        "documentos": ["Certidão de óbito",
                       "Documentos pessoais do falecido, do cônjuge ou companheiro e dos herdeiros",
                       "Certidão de casamento ou prova da união estável",
                       "Lista dos bens e das dívidas, com documentos (matrículas, documentos de veículos, extratos)",
                       "Testamento, se houver"],
        "faq": [
            ("Preciso ir ao cartório pessoalmente para fazer o inventário?",
             "Não necessariamente. A escritura pode ser feita por videoconferência, com assinatura digital, pela plataforma e-Notariado (Provimento CNJ 149/2023, art. 287)."),
            ("Preciso de advogado para o inventário em cartório?",
             "Sim. O tabelião só lavra a escritura se todos os herdeiros estiverem assistidos por advogado ou defensor público (CPC, art. 610, § 2º)."),
            ("Tem herdeiro menor de idade. O inventário precisa ser na Justiça?",
             "Não necessariamente. Desde 2024, o cartório é possível se a parte do menor vier em fração de cada bem e o Ministério Público concordar (Resolução CNJ 35/2007, art. 12-A)."),
            ("Quem vivia em união estável herda?",
             "Sim, com os mesmos direitos do cônjuge, conforme decidiu o Supremo Tribunal Federal (Tema 809)."),
            ("Herdeiro paga dívida do falecido com o próprio dinheiro?",
             "Não. As dívidas são pagas até o limite do valor da herança (Código Civil, art. 1.792)."),
        ],
        "base": ["Código Civil, arts. 1.784, 1.792, 1.806, 1.829, 1.845 e 1.846",
                 "Código de Processo Civil, arts. 610 e 611",
                 "Constituição Federal, art. 155, I e § 1º, I, II e VI (Emenda Constitucional 132/2023)",
                 "STF, Tema 809 (RE 878.694)",
                 "Resolução CNJ 35/2007, arts. 1º, 12-A, 12-B e 15 (Resoluções CNJ 571/2024 e 695/2026)",
                 "Provimento CNJ 149/2023 (Código Nacional de Normas), art. 287 (escritura por videoconferência)",
                 "Lei 6.858/1980, art. 1º (valores não recebidos em vida)"],
    },
}
