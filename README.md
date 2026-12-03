# Colo a Colo 💙

**Aplicação web para acompanhamento da rotina diária do bebê**

Projeto desenvolvido no âmbito da UFCD 5425 — Projeto de Tecnologias e Programação de Sistemas de Informação, do IEFP.

## 1. Apresentação

O Colo a Colo é uma aplicação web desenvolvida para ajudar mães, pais e cuidadores a organizar e acompanhar a rotina diária de seus bebês.

A aplicação permite centralizar informações importantes sobre os cuidados diários, facilitando o registro e a consulta dos acontecimentos relacionados ao bebê.

O objetivo é oferecer uma ferramenta simples, intuitiva e organizada, que facilite o acompanhamento das atividades do dia a dia.

## 2. Objetivos

- Centralizar os registros da rotina diária do bebê.
- Facilitar o acompanhamento da alimentação, do sono, do banho e das trocas de fralda.
- Permitir o registro de acontecimentos com datas e horários específicos.
- Associar os registros ao respectivo bebê.
- Permitir que cada cuidador tenha sua própria conta.
- Facilitar a consulta das informações registradas.

## 3. Funcionalidades

O projeto contempla as seguintes funcionalidades:

- Cadastro de novos cuidadores.
- Autenticação por e-mail e senha.
- Encerramento de sessão.
- Cadastro e consulta dos bebês associados ao cuidador autenticado.
- Registro de alimentação, incluindo amamentação, mamadeira e alimentação sólida.
- Organização dos acontecimentos por meio de registros de rotina.
- Registros relacionados ao sono, banho e fralda.
- Consulta dos acontecimentos da rotina diária e do respectivo histórico.

As funcionalidades e seus respectivos formulários estão em desenvolvimento e integração, sendo a implementação validada por meio de testes.

## 4. Tecnologias utilizadas

| Tecnologia                    |                        Finalidade |
|-------------------------------|-----------------------------------|
| Python 3.12 ou superior       |          Linguagem de programação |
| Flask 3.1                     |     Desenvolvimento aplicação web |
| SQLite                        |               Gerenciamento do BD |
| HTML5                         |             Estrutura das páginas |
| CSS3                          |        Estilização e apresentação |
| JavaScript                    |        Interatividade das páginas |
| Werkzeug                      | Proteção e verificação das senhas |
| Git                           |               Controle de versões |
| GitHub                        |        Hospedagem do código-fonte |

## 5. Banco de dados

O projeto utiliza SQLite, um banco de dados relacional que dispensa a instalação de um servidor de banco de dados independente.

A estrutura contempla entidades relacionadas a:

- Cuidador
- Bebê
- Registro diário
- Rotina
- Alimentação
- Sono
- Banho
- Fralda

Os registros são relacionados aos respectivos bebês, permitindo organizar os acontecimentos e consultar as informações posteriormente.

## 6. Organização do projeto

O projeto utiliza uma estrutura organizada por responsabilidades:

- 'src/colo_a_colo/': contém o código principal da aplicação.
- 'domain/': contém as classes e regras de negócio.
- 'routes/': contém as rotas responsáveis pelas funcionalidades da aplicação.
- 'templates/': contém os arquivos HTML.
- 'static/': contém os arquivos CSS, JavaScript e imagens.
- 'data/': destinada ao armazenamento do banco de dados SQLite.
- 'docs/': contém a documentação e os materiais técnicos.
- 'testes/': contém os arquivos relacionados aos testes.

Na raiz do projeto também estão os arquivos de configuração e documentação, incluindo 'pyproject.toml' e este README.

## 7. Instalação e execução

Para instalar e executar o projeto em um computador com Windows, consulte o documento:

**MANUAL_INSTALACAO.md**

O manual apresenta os requisitos necessários, a criação do ambiente virtual, a instalação das dependências e os comandos para iniciar a aplicação.

## 8. Público-alvo

A aplicação é destinada a mães, pais e cuidadores que desejam organizar e acompanhar os acontecimentos da rotina diária de seus bebês.

## 9. Âmbito e limitações

O Colo a Colo é uma ferramenta de organização e acompanhamento da rotina diária.

Não se destina a fornecer aconselhamento médico, avaliar o estado de saúde do bebê ou substituir consultas e acompanhamento por profissionais de saúde.

## 10. Autor

Projeto desenvolvido no âmbito da UFCD 5425 — Projeto Final.

**Repositório:** [GitHub — janairab/colo-a-colo](https://github.com/janairab/colo-a-colo)