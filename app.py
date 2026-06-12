from flask import Flask, render_template, request, redirect, url_for, flash
import json
import os

app = Flask(__name__)

app.secret_key = 'cinema'

ARQUIVO = 'database/dados.json'

def carregar_dados():

    if not os.path.exists(ARQUIVO):
        return {"guardados": []}

    with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:

        try:
            return json.load(arquivo)

        except:
            return {"guardados": []}
        
def salvar_dados(dados):

    with open(ARQUIVO, 'w', encoding='utf-8') as arquivo:

        json.dump(
            dados,
            arquivo,
            indent=4,
            ensure_ascii=False
        )

filmes = [

   {
    "id": 1,
    "nome": "Pantera Negra",
    "ano": 2018,
    "categoria": "Ação",
    "avaliacao": 7.3,
    "sinopse": "T'Challa retorna a Wakanda para assumir o trono após a morte de seu pai, mas precisa enfrentar inimigos que ameaçam o futuro de seu povo e o equilíbrio do reino."
},

{
    "id": 2,
    "nome": "Matrix",
    "ano": 1999,
    "categoria": "Ficção Científica",
    "avaliacao": 8.7,
    "sinopse": "Neo descobre que o mundo em que vive é uma simulação criada por máquinas e passa a lutar ao lado de rebeldes pela liberdade da humanidade."
},

{
    "id": 3,
    "nome": "Gladiador",
    "ano": 2000,
    "categoria": "Ação",
    "avaliacao": 8.5,
    "sinopse": "Após ser traído pelo novo imperador romano, Maximus se torna gladiador e busca vingança pela morte de sua família."
},

{
    "id": 4,
    "nome": "Forrest Gump",
    "ano": 1994,
    "categoria": "Drama",
    "avaliacao": 8.8,
    "sinopse": "Forrest Gump vive acontecimentos marcantes da história dos Estados Unidos enquanto enfrenta desafios pessoais e busca o amor de Jenny."
},

{
    "id": 5,
    "nome": "Vingadores: Ultimato",
    "ano": 2019,
    "categoria": "Ação",
    "avaliacao": 8.4,
    "sinopse": "Os heróis restantes se unem para tentar desfazer o estalo de Thanos e restaurar metade da vida no universo."
},

{
    "id": 6,
    "nome": "A Origem",
    "ano": 2010,
    "categoria": "Ficção Científica",
    "avaliacao": 8.8,
    "sinopse": "Dom Cobb invade sonhos para roubar segredos, mas recebe a missão arriscada de implantar uma ideia na mente de um alvo."
},

{
    "id": 7,
    "nome": "Coringa",
    "ano": 2019,
    "categoria": "Drama",
    "avaliacao": 8.4,
    "sinopse": "Arthur Fleck sofre com rejeição e problemas mentais até se transformar no criminoso conhecido como Coringa."
},

{
    "id": 8,
    "nome": "Titanic",
    "ano": 1997,
    "categoria": "Romance",
    "avaliacao": 7.9,
    "sinopse": "Jack e Rose se apaixonam durante a viagem do Titanic enquanto enfrentam diferenças sociais e uma tragédia iminente."
},

{
    "id": 9,
    "nome": "Toy Story",
    "ano": 1995,
    "categoria": "Animação",
    "avaliacao": 8.3,
    "sinopse": "Woody e Buzz Lightyear começam como rivais, mas precisam trabalhar juntos para voltar para casa em segurança."
},

{
    "id": 10,
    "nome": "Whiplash: Em Busca da Perfeição",
    "ano": 2014,
    "categoria": "Drama",
    "avaliacao": 8.5,
    "sinopse": "Um jovem baterista enfrenta um professor extremamente exigente em busca da perfeição musical."
},

{
    "id": 11,
    "nome": "Mad Max: Estrada da Fúria",
    "ano": 2015,
    "categoria": "Ação",
    "avaliacao": 8.1,
    "sinopse": "Max e Furiosa tentam escapar de um tirano em um mundo pós-apocalíptico marcado por perseguições intensas."
},

{
    "id": 12,
    "nome": "O Senhor dos Anéis: A Sociedade do Anel",
    "ano": 2001,
    "categoria": "Fantasia",
    "avaliacao": 8.8,
    "sinopse": "Frodo inicia uma perigosa jornada para destruir o Um Anel e impedir o retorno do mal à Terra Média."
},

{
    "id": 13,
    "nome": "O Senhor dos Anéis: O Retorno do Rei",
    "ano": 2003,
    "categoria": "Fantasia",
    "avaliacao": 9.0,
    "sinopse": "Enquanto a guerra pela Terra Média cresce, Frodo se aproxima de seu destino para destruir o Anel."
},

{
    "id": 14,
    "nome": "Harry Potter e a Pedra Filosofal",
    "ano": 2001,
    "categoria": "Fantasia",
    "avaliacao": 7.6,
    "sinopse": "Harry Potter descobre que é um bruxo e inicia sua vida em Hogwarts ao lado de novos amigos."
},

{
    "id": 15,
    "nome": "Harry Potter e o Prisioneiro de Azkaban",
    "ano": 2004,
    "categoria": "Fantasia",
    "avaliacao": 8.0,
    "sinopse": "Harry descobre segredos sobre Sirius Black enquanto perigos rondam Hogwarts durante o novo ano letivo."
},

{
    "id": 16,
    "nome": "Up: Altas Aventuras",
    "ano": 2009,
    "categoria": "Animação",
    "avaliacao": 8.3,
    "sinopse": "Carl realiza o sonho de viajar em uma casa voadora e acaba vivendo aventuras ao lado de um jovem escoteiro."
},

{
    "id": 17,
    "nome": "Corra!",
    "ano": 2017,
    "categoria": "Terror",
    "avaliacao": 7.8,
    "sinopse": "Chris visita a família de sua namorada e percebe que algo estranho e assustador está acontecendo naquela casa."
},

{
    "id": 18,
    "nome": "Homem-Aranha no Aranhaverso",
    "ano": 2018,
    "categoria": "Animação",
    "avaliacao": 8.4,
    "sinopse": "Miles Morales encontra diferentes versões do Homem-Aranha e precisa salvar o multiverso de uma ameaça."
},

{
    "id": 19,
    "nome": "Os Incríveis",
    "ano": 2004,
    "categoria": "Animação",
    "avaliacao": 8.0,
    "sinopse": "Uma família de super-heróis precisa voltar à ação para enfrentar um inimigo perigoso."
},

{
    "id": 20,
    "nome": "Interestelar",
    "ano": 2014,
    "categoria": "Ficção Científica",
    "avaliacao": 8.6,
    "sinopse": "Astronautas atravessam um buraco de minhoca em busca de um novo lar para salvar a humanidade."
},

{
    "id": 21,
    "nome": "Ilha do Medo",
    "ano": 2010,
    "categoria": "Suspense",
    "avaliacao": 8.2,
    "sinopse": "Um detetive investiga o desaparecimento de uma paciente em uma misteriosa ilha psiquiátrica."
},

{
    "id": 22,
    "nome": "Os Infiltrados",
    "ano": 2006,
    "categoria": "Suspense",
    "avaliacao": 8.5,
    "sinopse": "Polícia e máfia infiltram espiões uns nos outros em um perigoso jogo de identidade e sobrevivência."
},

{
    "id": 23,
    "nome": "V de Vingança",
    "ano": 2005,
    "categoria": "Ação",
    "avaliacao": 8.1,
    "sinopse": "Um vigilante mascarado luta contra um governo autoritário e inspira uma revolução pela liberdade."
},

{
    "id": 24,
    "nome": "Logan",
    "ano": 2017,
    "categoria": "Ação",
    "avaliacao": 8.1,
    "sinopse": "Wolverine vive isolado até precisar proteger uma jovem mutante perseguida por inimigos perigosos."
},

{
    "id": 25,
    "nome": "O Poderoso Chefão",
    "ano": 1972,
    "categoria": "Drama",
    "avaliacao": 9.2,
    "sinopse": "A família Corleone enfrenta conflitos dentro da máfia enquanto Michael é levado ao mundo do crime."
},

{
    "id": 26,
    "nome": "Os Suspeitos",
    "ano": 2013,
    "categoria": "Suspense",
    "avaliacao": 8.1,
    "sinopse": "O desaparecimento de duas crianças leva um pai desesperado a tomar atitudes extremas."
},

{
    "id": 27,
    "nome": "Ela",
    "ano": 2013,
    "categoria": "Romance",
    "avaliacao": 8.0,
    "sinopse": "Um homem solitário cria uma relação emocional inesperada com um sistema operacional inteligente."
},

{
    "id": 28,
    "nome": "Gravidade",
    "ano": 2013,
    "categoria": "Ficção Científica",
    "avaliacao": 7.7,
    "sinopse": "Dois astronautas lutam para sobreviver após um acidente deixá-los perdidos no espaço."
},

{
    "id": 29,
    "nome": "O Grande Truque",
    "ano": 2006,
    "categoria": "Suspense",
    "avaliacao": 8.5,
    "sinopse": "Dois mágicos rivais transformam sua competição em uma obsessão cheia de segredos perigosos."
},

{
    "id": 30,
    "nome": "Jogador Nº1",
    "ano": 2018,
    "categoria": "Ficção Científica",
    "avaliacao": 7.5,
    "sinopse": "Jovens competem em um gigantesco mundo virtual em busca de um prêmio milionário."
},

{
    "id": 31,
    "nome": "A Rede Social",
    "ano": 2010,
    "categoria": "Drama",
    "avaliacao": 7.8,
    "sinopse": "A criação do Facebook provoca conflitos, disputas judiciais e traições entre seus fundadores."
},

{
    "id": 32,
    "nome": "O Lobo de Wall Street",
    "ano": 2013,
    "categoria": "Comédia",
    "avaliacao": 8.2,
    "sinopse": "Jordan Belfort constrói um império financeiro marcado por fraudes, luxo e excessos."
},

{
    "id": 33,
    "nome": "Shrek",
    "ano": 2001,
    "categoria": "Comédia",
    "avaliacao": 7.9,
    "sinopse": "Um ogro embarca em uma aventura inesperada para recuperar a paz de seu pântano."
},

{
    "id": 34,
    "nome": "Braveheart",
    "ano": 1995,
    "categoria": "Ação",
    "avaliacao": 8.3,
    "sinopse": "William Wallace lidera uma revolta escocesa contra o domínio inglês em busca de liberdade."
},

{
    "id": 35,
    "nome": "O Silêncio dos Inocentes",
    "ano": 1991,
    "categoria": "Terror",
    "avaliacao": 8.6,
    "sinopse": "Uma agente do FBI procura a ajuda de um assassino preso para capturar outro serial killer."
},

{
    "id": 36,
    "nome": "Avatar",
    "ano": 2009,
    "categoria": "Ficção Científica",
    "avaliacao": 7.9,
    "sinopse": "Um ex-soldado chega ao planeta Pandora e se envolve no conflito entre humanos e nativos."
},

{
    "id": 37,
    "nome": "Deadpool",
    "ano": 2016,
    "categoria": "Comédia",
    "avaliacao": 8.0,
    "sinopse": "Deadpool usa humor irreverente e ação intensa enquanto busca vingança contra seus inimigos."
},

{
    "id": 38,
    "nome": "Duna",
    "ano": 2021,
    "categoria": "Ficção Científica",
    "avaliacao": 8.0,
    "sinopse": "Famílias nobres disputam o controle de um planeta desértico que possui um recurso valioso."
},

{
    "id": 39,
    "nome": "Top Gun: Maverick",
    "ano": 2022,
    "categoria": "Ação",
    "avaliacao": 8.3,
    "sinopse": "Maverick retorna para treinar novos pilotos em uma missão extremamente perigosa."
},

{
    "id": 40,
    "nome": "Batman: O Cavaleiro das Trevas",
    "ano": 2008,
    "categoria": "Ação",
    "avaliacao": 9.0,
    "sinopse": "Batman enfrenta o Coringa enquanto Gotham mergulha em caos e violência."
},

{
    "id": 41,
    "nome": "A Vida é Bela",
    "ano": 1997,
    "categoria": "Drama",
    "avaliacao": 8.6,
    "sinopse": "Um pai usa humor e imaginação para proteger o filho durante os horrores da guerra."
},

{
    "id": 42,
    "nome": "O Resgate do Soldado Ryan",
    "ano": 1998,
    "categoria": "Ação",
    "avaliacao": 8.6,
    "sinopse": "Soldados enfrentam os perigos da Segunda Guerra Mundial em uma missão de resgate."
},

{
    "id": 43,
    "nome": "Se Beber, Não Case!",
    "ano": 2009,
    "categoria": "Comédia",
    "avaliacao": 7.7,
    "sinopse": "Após uma noite caótica em Las Vegas, amigos tentam descobrir o paradeiro do noivo."
},

{
    "id": 44,
    "nome": "Django Livre",
    "ano": 2012,
    "categoria": "Ação",
    "avaliacao": 8.4,
    "sinopse": "Django une forças com um caçador de recompensas para resgatar sua esposa."
},

{
    "id": 45,
    "nome": "Clube da Luta",
    "ano": 1999,
    "categoria": "Drama",
    "avaliacao": 8.8,
    "sinopse": "Um homem cria um clube secreto de lutas que acaba saindo completamente do controle."
},

{
    "id": 46,
    "nome": "Procurando Nemo",
    "ano": 2003,
    "categoria": "Animação",
    "avaliacao": 8.2,
    "sinopse": "Marlin atravessa o oceano em busca de seu filho Nemo após ele ser capturado."
},

{
    "id": 47,
    "nome": "Os Miseráveis",
    "ano": 2012,
    "categoria": "Drama",
    "avaliacao": 7.6,
    "sinopse": "Jean Valjean tenta reconstruir sua vida enquanto é perseguido por um inspetor implacável."
},

{
    "id": 48,
    "nome": "O Sexto Sentido",
    "ano": 1999,
    "categoria": "Suspense",
    "avaliacao": 8.2,
    "sinopse": "Um psicólogo tenta ajudar um menino que afirma conseguir ver pessoas mortas."
},

{
    "id": 49,
    "nome": "Star Wars: O Império Contra-Ataca",
    "ano": 1980,
    "categoria": "Ficção Científica",
    "avaliacao": 8.7,
    "sinopse": "Luke Skywalker treina com Yoda enquanto o Império continua avançando pela galáxia."
},

{
    "id": 50,
    "nome": "O Iluminado",
    "ano": 1980,
    "categoria": "Terror",
    "avaliacao": 8.4,
    "sinopse": "Uma família isolada em um hotel enfrenta forças sobrenaturais e a loucura do pai."
}

]

#ROTA DA PÁGINA INICIAL
@app.route('/')
def home():

    return render_template('home.html')

#ROTA DA PÁGINA FILMES
@app.route('/filmes')
def filmes_page():

    filmes_filtrados = filmes

    return render_template(
        'filmes.html',
        filmes=filmes_filtrados
    )

#ROTA PARA GUARDAR OS FILMES (COM O POST)
@app.route('/guardar/<int:id>', methods=['POST'])
def guardar(id):

    dados = carregar_dados()

    for filme in filmes:

        if filme['id'] == id:

            ja_existe = any(f['id'] == id for f in dados['guardados'])

            if ja_existe:

                flash('Esse filme já está na lista.')

            else:

                dados['guardados'].append(filme)

                salvar_dados(dados)

                flash('Filme guardado com sucesso!')
            break

    return redirect(url_for('home'))

#SEGUNDA ROTA PARA GUARDAR UM FILME (CRIADA PARA OS FILMES EM ALTA)
#FUNCIONA USANDO LINK AO INVÉS DO FORMULÁRIO POST
@app.route('/guardar/<int:id>')
def guardar_filme(id):

    dados = carregar_dados()

    for filme in filmes:

        if filme['id'] == id:

            existe = False

            for guardado in dados['guardados']:

                if guardado['id'] == id:
                    existe = True

            if not existe:

                dados['guardados'].append(filme)

                salvar_dados(dados)

                flash('Filme guardado com sucesso!')

            else:

                flash('Esse filme já está na lista.')

    return redirect(url_for('filmes_page'))

#ROTA DA PÁGINA DE FILMES GUARDADOS
@app.route('/guardados')
def guardados():

    dados = carregar_dados()

    return render_template(
        'guardados.html',
        guardados=dados['guardados']
    )

#ROTA PARA REMOVER FILMES
@app.route('/remover/<int:id>')
def remover_filme(id):

    dados = carregar_dados()

    nova_lista = []

    for filme in dados['guardados']:

        if filme['id'] != id:

            nova_lista.append(filme)

    dados['guardados'] = nova_lista

    salvar_dados(dados)

    flash('Filme removido da lista!')

    return redirect(url_for('guardados'))

if __name__ == '__main__':

    app.run(debug=True)