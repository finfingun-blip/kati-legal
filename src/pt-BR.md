=== privacy
# Política de Privacidade do Kati

**Data de vigência:** {DATE}
**App:** Kati AI Photo Editor (Android, pacote `com.kati.photo`)
**Fornecedor:** Nakarin Kachatan (Lingora Lab), Tailândia ("nós")
**Contato:** {EMAIL}

O Kati é um editor de fotos. A maioria dos recursos funciona totalmente no seu celular. Esta política explica o que sai do seu celular, por quê e como você pode apagar.

## 1. Resumo
- **Edição no aparelho:** edição, ferramentas de beleza, looks de rosto, ajuste de corpo, remoção de fundo, fotos 3x4, filtros e colagens funcionam no seu celular. Essas fotos **não são enviadas para o nosso servidor**.
- **Foto de perfil com IA:** somente quando você usa o **Foto de perfil com IA**, a foto que você escolhe é enviada ao nosso servidor e ao nosso fornecedor de IA (a OpenAI, ou a fal como reserva quando a OpenAI está indisponível ou sobrecarregada) para criar o resultado. Ela é apagada após o processamento.
- **Sem conta:** não pedimos seu nome, e-mail ou telefone. O app usa um ID anônimo criado na instalação.
- **Pagamentos:** o Google Play cuida de todos os pagamentos. Nunca vemos os dados do seu cartão.
- **Estatísticas de uso:** contagens anônimas de quais ferramentas são usadas, para melhorar o app. Você pode desativar nas Configurações.
- **Relatórios de falhas:** se o app fechar inesperadamente, um relatório técnico sem fotos nem dados pessoais nos ajuda a corrigir. Segue a mesma chave das estatísticas de uso.
- **Apague quando quiser:** em **Eu → Configurações → Apagar meus dados**.

## 2. Acesso a fotos e permissões
- O Kati usa o seletor de fotos do Android. O app vê **somente as fotos que você escolhe**, não a galeria inteira.
- **Câmera:** usada somente quando você abre a câmera dentro do Kati.
- **Salvar:** as fotos salvas vão para `Pictures/Kati`, e os PDFs de fotos 3x4 para `Documents/Kati`.
- O Kati não pede permissão para ler todas as suas fotos ou arquivos.
- **Backup do Android:** na versão atual (0.1.0), as fotos guardadas dentro do app (as cópias pequenas de "antes", as fotos tiradas com a câmera do Kati e as máscaras de recorte) podem entrar no backup do Android para **o seu próprio Google Drive**, se o backup estiver ativado no celular. Elas não são enviadas para o nosso servidor. A próxima versão vai excluí-las. Você pode desativar o backup nas configurações do celular.

## 3. Dados que tratamos
### 3.1 Fotos usadas na Foto de perfil com IA
- **O que enviamos:** a única foto que você escolhe para um estilo da Foto de perfil com IA.
- **Para onde vai:** nosso servidor no Google Cloud em Bangkok, Tailândia, e depois a OpenAI (nosso fornecedor principal de imagens com IA) para criar o resultado. Quando a OpenAI está indisponível ou sobrecarregada, a mesma foto vai para a fal (fal.ai, nosso fornecedor reserva, que usa o modelo de imagens FLUX).
- **Por quanto tempo guardamos:** apagamos a foto e o resultado do nosso servidor logo após o processamento. Não usamos suas fotos para treinar modelos. A OpenAI trata a imagem conforme a política de dados da API dela e pode manter dados da API por tempo limitado para monitorar abusos antes de apagá-los. Quando a fal é usada, pedimos que ela não guarde a solicitação e apague o arquivo do resultado em até 10 minutos; a fal trata a imagem conforme a [política de privacidade](https://fal.ai/privacy) dela e pode manter alguns registros do serviço.
- **Denunciar um resultado:** se você tocar em "Denunciar este resultado", recebemos apenas o estilo, o motivo que você escolheu e o número do pedido. Nunca a foto.
- **Base legal (EEE/Reino Unido; LGPD):** execução do serviço que você pediu.

### 3.2 ID anônimo do app e fotos com IA
- Usamos o Firebase Anonymous Authentication para criar um ID aleatório para a sua instalação.
- Nosso servidor guarda esse ID com suas fotos com IA restantes e o histórico da Foto de perfil com IA (nomes de estilo e datas, não fotos).
- Assim suas fotos com IA continuam depois de reabrir o app. O ID não está ligado ao seu nome nem à sua conta Google.

### 3.3 Compras (Kati Premium)
- O Google Play processa as compras.
- Para liberar as fotos com IA do Premium, nosso servidor recebe do app o token de compra e o ID do produto e os confere com o Google Play.
- Guardamos o status da assinatura, o plano e a data de renovação com o seu ID anônimo.
- Não recebemos seus dados de pagamento.
- **Pacotes de fotos com IA:** compras únicas pelo Google Play (não são assinatura e não renovam automaticamente). Nosso servidor recebe o token de compra e o ID do produto, confere com o Google Play e adiciona as fotos ao seu ID anônimo. As fotos do pacote não expiram. Para você restaurar os pacotes depois de apagar o app ou trocar de celular, nosso servidor também guarda o número do pedido do Google Play de cada pacote com seu ID anônimo.

### 3.4 Integridade do app e configurações
- **Integridade do app:** usamos o Firebase App Check para confirmar que as solicitações vêm do app original. Isso ajuda a evitar abuso das fotos com IA.
- **Configurações remotas:** usamos o Firebase Remote Config para ligar ou desligar recursos. Isso baixa configurações para o seu celular e não envia seus dados pessoais.
- **Registros do servidor:** quando o app acessa nosso servidor, o registro guarda o endereço IP, o horário e detalhes técnicos da solicitação. Os registros são mantidos por no máximo 30 dias e depois apagados automaticamente. Eles nunca contêm fotos.

### 3.5 Registros contra abuso
- Para evitar abuso da Foto de perfil com IA e restaurações de pacotes ou reembolsos repetidos, nosso servidor mantém um contador mínimo ligado ao seu ID anônimo e às verificações de integridade do aparelho.
- Esse contador é mantido mesmo depois de usar "Apagar meus dados". Sem ele, alguém poderia redefinir o app várias vezes para burlar esses limites.
- O contador não contém fotos nem dados pessoais.

### 3.6 Estatísticas de uso (Firebase Analytics)
- **O que coletamos:** eventos anônimos como abrir o app, abrir ou aplicar uma ferramenta (só o nome), salvar (o número de ferramentas usadas), abrir a página Premium ou a folha de pacotes (de qual tela) e uma compra concluída.
- **Compras:** quando uma compra é concluída, o Google Analytics registra automaticamente o ID do produto, o nome, o preço, a moeda e a quantidade, e se é uma assinatura, um teste grátis ou um preço de lançamento. Ele não recebe os dados do seu cartão nem de pagamento.
- **Nunca coletamos:** suas fotos, o texto que você digita, nomes de arquivos ou sua localização por GPS. Sem ID de publicidade, sem Google Signals e sem ID de usuário ligado a você.
- **Localização aproximada:** não coletamos sua localização por GPS. O Google Analytics estima seu país e sua cidade aproximados a partir do endereço IP. Isso para quando você desativa a opção de estatísticas abaixo.
- **Por quê:** para saber quais ferramentas as pessoas usam e onde o app pode melhorar. Base legal (EEE/Reino Unido): seu consentimento. Em outros lugares: nosso interesse legítimo em melhorar o app.
- **EEE, Reino Unido e Suíça:** nada é coletado a menos que você concorde no formulário de consentimento do Google.
- **Desativar:** **Eu → Configurações → Enviar estatísticas de uso anônimas**. O envio para na hora. "Excluir meus dados" também redefine o ID de estatísticas.
- **Guardadas por:** 2 meses no Google Analytics e depois excluídas.

### 3.7 Relatórios de falhas (Firebase Crashlytics)
- **O que coletamos:** quando o app fecha inesperadamente ou uma ferramenta falha: o modelo do celular, a versão do Android, a versão do app, o ponto do código do app onde o problema aconteceu e só estes detalhes: a ferramenta aberta, o tamanho da foto em pixels (por exemplo, 4000×3000), a memória total do celular e se foi usada a GPU ou a CPU. O Crashlytics também adiciona um ID de instalação aleatório que não está ligado ao seu nome nem à sua conta.
- **Nunca coletamos:** suas fotos, o texto que você digita, nomes ou caminhos de arquivos ou sua localização. Sem ID de usuário.
- **Por quê:** para encontrar e corrigir falhas. Base legal (EEE/Reino Unido): seu consentimento. Em outros lugares: nosso interesse legítimo em que o app funcione bem.
- **A mesma chave das estatísticas de uso:** desativar **Enviar estatísticas de uso anônimas** também interrompe os relatórios de falhas e exclui os que ainda não foram enviados. No EEE, Reino Unido e Suíça nada é enviado a menos que você concorde no formulário de consentimento do Google.
- **Guardados por:** 90 dias no Firebase Crashlytics e depois excluídos.

## 4. O que não fazemos
- Não vendemos seus dados pessoais.
- Não enviamos sua galeria nem qualquer foto que você não escolheu para a Foto de perfil com IA.
- Não usamos suas fotos para treinar modelos de IA.
- Não usamos dados faciais para identificar você. Os pontos do rosto usados pelas ferramentas de beleza são calculados no seu celular e não são guardados nem enviados.
- Não usamos IDs de publicidade, e o Kati não mostra anúncios.

## 5. Compartilhamento
- **Prestadores de serviço** que ajudam a operar o app: Google (Firebase, Cloud Run, Google Play), OpenAI (criação de imagens da Foto de perfil com IA) e fal (criação de imagens com IA reserva, quando a OpenAI está indisponível ou sobrecarregada).
- **Relatórios de falhas** são processados para nós pelo Google (Firebase Crashlytics).
- **Motivos legais:** podemos compartilhar dados se a lei exigir.
- **Compartilhamento que você escolhe:** quando você compartilha uma foto ou um clipe de antes/depois com outro app, como TikTok, Instagram, Facebook ou X, vale a política de privacidade desse app.

## 6. Transferências internacionais
- Nosso servidor fica na Tailândia. Google, OpenAI e fal podem tratar dados em outros países, incluindo os Estados Unidos.
- Quando exigido, essas transferências são protegidas pelas cláusulas contratuais padrão dos fornecedores.

## 7. Retenção
| Dados | Por quanto tempo guardamos |
|---|---|
| Foto e resultado da Foto de perfil com IA | Apagados logo após o processamento no nosso servidor |
| Histórico da Foto de perfil com IA | Até você apagar ou usar "Apagar meus dados" |
| Fotos com IA do Premium e status da assinatura | Mantidos até você pedir a exclusão; ainda não há exclusão automática. As fotos com IA do Premium voltam quando você restaura a compra |
| Pacotes de fotos com IA: fotos restantes e números de pedido do Google Play | Mantidos para você poder restaurá-los, até você pedir a exclusão; ainda não há exclusão automática |
| Denúncias de resultado (estilo, motivo, número do pedido) | Mantido até você pedir a exclusão; ainda não há exclusão automática |
| Contador contra abuso | Mantido até você pedir a exclusão; ainda não há exclusão automática |
| Registros do servidor (com endereço IP) | No máximo 30 dias; depois são apagados automaticamente |
| Estatísticas de uso | 2 meses (Google Analytics), depois excluídas |
| Relatórios de falhas | 90 dias (Firebase Crashlytics), depois excluídos |
| Dados no seu celular | Até você apagar ou desinstalar o app |

## 8. Suas escolhas e direitos
- **Apagar:** no app, vá em **Eu → Configurações → Apagar meus dados**. Isso remove favoritos, configurações e o histórico da Foto de perfil com IA no seu celular e no nosso servidor, e redefine o ID de estatísticas. Suas fotos salvas, a assinatura Premium, as fotos com IA restantes e os números de pedido dos pacotes são mantidos. Veja [Como apagar seus dados](delete.html).
- **Estatísticas de uso:** desative em **Eu → Configurações → Enviar estatísticas de uso anônimas**.
- **Relatórios de falhas:** desativados pela mesma chave. "Apagar meus dados" também exclui os relatórios de falhas ainda não enviados.
- **Desinstalar:** desinstalar o app remove todos os dados dele do seu celular.
- **Seus direitos:** dependendo de onde você mora (por exemplo, a LGPD no Brasil ou o GDPR no EEE/Reino Unido), você pode ter direito de acessar, corrigir, apagar, se opor ou limitar o tratamento dos seus dados, e de reclamar à autoridade de proteção de dados (no Brasil, a ANPD).
- Para exercer esses direitos, envie um e-mail para {EMAIL} com o assunto "Kati privacy".

## 9. Crianças
- O Kati não é destinado a crianças menores de 13 anos, ou abaixo da idade mínima do seu país.
- Não coletamos dados de crianças de propósito. Se você acredita que uma criança usou a Foto de perfil com IA, fale conosco e apagaremos os dados relacionados.

## 10. Segurança
- **Em trânsito:** os dados são criptografados com HTTPS.
- **No servidor:** o acesso é limitado e as chaves ficam no Google Secret Manager.
- Nenhum método é 100% seguro, mas mantemos o mínimo possível de dados.

## 11. Alterações
Se mudarmos esta política, atualizaremos a data de vigência e, em mudanças importantes, avisaremos você no app.

## 12. Contato
Nakarin Kachatan (Lingora Lab) · Tailândia · {EMAIL}

=== terms
# Termos de Uso do Kati

**Data de vigência:** {DATE}
**Fornecedor:** Nakarin Kachatan (Lingora Lab), Tailândia ("nós")
**Contato:** {EMAIL}

Ao baixar ou usar o Kati ("o app"), você concorda com estes Termos. Se não concordar, não use o app. Nossa [Política de Privacidade](privacy.html) explica como tratamos os dados.

## 1. Quem pode usar o Kati
- Você precisa ter pelo menos 13 anos, ou a idade mínima do seu país.
- Se tiver menos de 18 anos, precisa da permissão dos pais ou responsável para comprar o Kati Premium.

## 2. Suas fotos
- **Você continua dono.** As fotos que você edita e os resultados que cria são seus.
- **O que podemos fazer com elas:** usamos suas fotos apenas para oferecer os recursos que você pede. A maior parte da edição acontece no seu celular.
- **Foto de perfil com IA:** ao usar a Foto de perfil com IA, você dá a nós e aos nossos fornecedores de IA uma permissão limitada para tratar a foto escolhida, apenas para criar seu resultado. Depois a apagamos, como descrito na Política de Privacidade.
- **Sua responsabilidade:** você precisa ter o direito de usar cada foto que edita, incluindo o consentimento das pessoas que aparecem nela.

## 3. Uso aceitável
Você concorda em não usar o Kati para:
- editar ou compartilhar fotos de outras pessoas de forma que as assedie, humilhe ou engane, ou sem permissão quando o consentimento for necessário;
- criar conteúdo sexual envolvendo menores de 18 anos, ou conteúdo sexual de uma pessoa real sem o consentimento dela;
- se passar por outra pessoa, criar documentos de identidade falsos ou cometer fraude. As ferramentas de foto 3x4 servem apenas para fazer suas próprias fotos verdadeiras para processos oficiais;
- violar a lei ou os direitos autorais, marcas ou privacidade de qualquer pessoa;
- fazer engenharia reversa, copiar ou revender o app, abusar das fotos com IA ou tentar burlar compras ou verificações de segurança.

Podemos suspender os recursos de IA de uma instalação que descumpra estas regras. Você pode denunciar um resultado de IA com "Denunciar este resultado".

## 4. Imagens editadas e resultados de IA
- As ferramentas de beleza, formato do rosto, ajuste de corpo e IA mudam a aparência das pessoas. Os resultados são edições criativas, não um retrato fiel da realidade. Pense bem antes de compartilhar.
- Os resultados de IA são criados automaticamente e podem ter erros. Não garantimos nenhum resultado específico.
- **Fotos 3x4 e de documento:** seguimos as regras de tamanho publicadas, mas cada órgão decide o que aceita. Confira os requisitos atuais do órgão onde você vai entregar. Não somos responsáveis se uma foto for recusada.

## 5. Kati Premium e fotos com IA
- **Assinaturas:** o Kati Premium é vendido pelo Google Play como assinatura com renovação automática (semanal, mensal ou anual). O preço aparece no app e no Google Play antes da compra.
- **Cobrança:** o Google Play cobra sua conta na confirmação da compra e no início de cada período de renovação, a menos que você cancele pelo menos 24 horas antes do fim do período.
- **Cancelamento:** você pode cancelar quando quiser em Google Play → Pagamentos e assinaturas. O Premium continua até o fim do período pago.
- **Reembolsos:** seguem a política de reembolso do Google Play. Não podemos fazer reembolsos diretamente.
- **Testes grátis:** se houver teste grátis, ele vira assinatura paga ao terminar, a menos que você cancele antes.
- **Fotos com IA e testes grátis:** um teste grátis não inclui fotos com IA. Elas começam no primeiro período pago.
- **Fotos com IA:** o Premium libera fotos com IA a cada período de cobrança (mensal ou semanal), conforme mostrado no app. Fotos com IA do Premium não aproveitadas não passam para o período seguinte. Fotos com IA não têm valor em dinheiro e não podem ser transferidas a outra pessoa nem vendidas. As fotos com IA do Premium voltam numa nova instalação quando você restaura a compra.
- **Pacotes de fotos com IA:** os pacotes são compras únicas pelo Google Play, não assinaturas, e não renovam. O Google Play mostra o preço antes da compra. As fotos do pacote não expiram, não têm valor em dinheiro e não podem ser transferidas a outra pessoa. Se você apagar o app ou trocar de celular, pode restaurar as fotos restantes do pacote com o número do pedido do Google Play em **Eu → Configurações → Restaurar pacotes de fotos com IA**. Pacotes com preço de membro são só para membros Premium: se um for comprado sem Premium, não dá fotos e é reembolsado pelo Google Play. Um pagamento pendente dá as fotos quando o Google Play confirma.
- **Mudanças:** podemos mudar recursos ou preços do Premium no futuro. Mudanças de preço seguirão as regras de aviso a assinantes do Google Play.

## 6. Versão grátis
- A versão grátis pode adicionar um logo da Kati às fotos salvas.
- Algumas ferramentas deixam você testar recursos Premium antes de salvar. Para salvar é preciso ter Premium.

## 7. Nosso app
- O Kati, seu design, logotipo e mascote (Mochi) pertencem a nós.
- Damos a você uma licença pessoal, não exclusiva e intransferível para usar o app para fins pessoais não comerciais, além do uso comercial das suas próprias fotos editadas, como fotos de produtos para sua loja.
- O Kati inclui componentes de código aberto com licenças próprias, listados em Configurações → Licenças de código aberto.

## 8. Serviços de terceiros
- O Kati usa serviços do Google (Google Play, Firebase), da OpenAI e da fal.
- Quando você compartilha em apps como TikTok, Instagram, Facebook ou X, valem os termos deles. Não somos responsáveis por esses serviços.

## 9. Isenção de garantias
O Kati é oferecido "no estado em que se encontra" e "conforme disponível". Na medida permitida por lei, não garantimos que o app esteja livre de erros, sempre disponível ou adequado a uma finalidade específica.

## 10. Limitação de responsabilidade
- Na medida permitida por lei, não respondemos por perdas indiretas ou consequenciais, nem pela perda de dados ou fotos. Faça backup das fotos importantes para você.
- Nossa responsabilidade total perante você se limita ao valor pago pelo Kati Premium e por pacotes de fotos com IA nos 12 meses anteriores à reclamação.
- Nada nestes Termos limita direitos que você tem pelo Código de Defesa do Consumidor ou por outras leis de proteção ao consumidor que não podem ser renunciados.

## 11. Encerrar o uso
- Você pode parar de usar o Kati a qualquer momento desinstalando o app. Lembre-se de cancelar também a assinatura no Google Play.
- Podemos deixar de oferecer o app ou alguns recursos. Se encerrarmos um recurso pago, tentaremos avisar com antecedência razoável.

## 12. Mudanças nestes Termos
- Podemos atualizar estes Termos. Mudaremos a data de vigência e, em mudanças importantes, avisaremos você no app.
- Se continuar usando o Kati depois que as mudanças entrarem em vigor, você aceita os novos Termos.

## 13. Lei aplicável
- Estes Termos são regidos pelas leis da Tailândia.
- Se você é consumidor e mora em outro país, continua com a proteção da lei local.

## 14. Contato
Nakarin Kachatan (Lingora Lab) · Tailândia · {EMAIL}

=== delete
# Como apagar seus dados do Kati

**App:** Kati AI Photo Editor (pacote `com.kati.photo`) · **Fornecedor:** Nakarin Kachatan (Lingora Lab)

## Apagar no app
1. Abra o Kati e toque em **Eu** na parte de baixo.
2. Toque em **Configurações** (a engrenagem).
3. Role para baixo e toque em **Apagar meus dados**.
4. Leia a lista e toque em **Apagar dados**. É preciso estar conectado à internet.

## O que é apagado
- Favoritos (filtros, looks, receitas) e todas as configurações no seu celular.
- O histórico da Foto de perfil com IA, no seu celular e no nosso servidor.
- O ID anônimo de estatísticas de uso (um novo é criado).
- Os relatórios de falhas no seu celular que ainda não foram enviados.

## O que é mantido
- As fotos que você salvou no celular (apague pela galeria).
- Sua assinatura Premium (gerencie ou cancele em Google Play → Pagamentos e assinaturas).
- Suas fotos com IA restantes, seus pacotes de fotos com IA e os números de pedido do Google Play (para você poder restaurá-los), e um contador mínimo contra abuso, sem fotos nem dados pessoais (mantido até você pedir a exclusão; ainda não há exclusão automática).
- Registros do servidor com seu endereço IP (apagados automaticamente em até 30 dias).
- Na versão atual (0.1.0), uma cópia das fotos guardadas dentro do app que o Android pode ter salvo no seu próprio Google Drive. Você pode apagá-la nas configurações de backup do Google Drive.

As fotos da Foto de perfil com IA nunca são guardadas: são apagadas do nosso servidor logo depois que a imagem fica pronta.

## Sem o app
Se você não tem mais o app, envie um e-mail para **{EMAIL}** com o assunto "Kati delete my data". Respondemos em até 30 dias. Desinstalar o app remove todos os dados dele do seu celular.

[Política de Privacidade](privacy.html) · [Termos de Uso](terms.html)
