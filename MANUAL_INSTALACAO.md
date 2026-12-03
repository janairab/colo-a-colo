# MANUAL DE INSTALAÇÃO — COLO A COLO


## 1. Introdução

Este manual apresenta os procedimentos necessários para instalar, configurar e executar a aplicação Colo a Colo em um computador com Windows.

A aplicação foi desenvolvida em Python, utilizando Flask para a parte web e SQLite para o armazenamento dos dados.


## 2. Requisitos necessários

Antes de iniciar a instalação, é necessário ter:

- Windows 10 ou superior;
- Python 3.12 ou superior;
- Git;
- Um navegador web atualizado;
- Conexão com a Internet durante a instalação das dependências.

O SQLite não necessita de instalação independente, pois é suportado pela biblioteca padrão do Python.


## 3. Obter o projeto

O código-fonte está disponível no GitHub.

Acesse o repositório:

https://github.com/janairab/colo-a-colo

Existem duas formas de obter o projeto.


**Opção A — Clonar o repositório**

Abrir o PowerShell e executar:
git clone https://github.com/janairab/colo-a-colo.git


Entrar na pasta do projeto:
cd colo-a-colo


**Opção B — Baixar o projeto**

1. Acesse o repositório no GitHub.
2. Clique em Code.
3. Selecione Download ZIP.
4. Extraia o conteúdo do arquivo.
5. Abra a pasta do projeto no Visual Studio Code.


## 4. Verificar a instalação do Python

No PowerShell, executar:
py --version 
ou 
python --version

Será apresentada a versão do Python instalada.

Caso o comando não funcione, verifique se o Python está instalado e configurado corretamente no sistema.


## 5. Criar o ambiente virtual

O ambiente virtual permite instalar as dependências do projeto sem interferir em outros projetos Python existentes no computador.

Na pasta principal do projeto, executar:
py -3.12 -m venv .venv
ou
python -3.12 -m venv .venv


## 6. Ativar o ambiente virtual

Executar:
.\.venv\Scripts\Activate.ps1

Após a ativação, deverá aparecer "(.venv)" no início da linha de comando.

**Observação:** Caso o PowerShell bloqueie a ativação do ambiente virtual, executar:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

Em seguida, repetir o comando de ativação.


## 7. Atualizar o instalador de pacotes

Com o ambiente virtual ativo, executar:

python -m pip install --upgrade pip



## 8. Instalar as dependências

Na pasta principal do projeto, executar:

python -m pip install -e .

Esse comando instala o projeto e as dependências declaradas no arquivo "pyproject.toml".
Entre as principais dependências está o Flask.


## 9. Executar a aplicação

Com o ambiente virtual ativo, executar:

python -m flask --app colo_a_colo.main run --debug

Se a inicialização for bem-sucedida, o Flask apresentará um endereço local semelhante a:

http://127.0.0.1:5001



## 10. Acessar a aplicação

1. Abra o navegador.
2. Digite o endereço:

   http://127.0.0.1:5001

3. Acesse a aplicação Colo a Colo.
4. Crie uma conta de Cuidador, caso ainda não exista.
5. Inicie a sessão com o e-mail e a senha cadastrados.


## 11. Banco de dados

A aplicação utiliza SQLite para armazenar os dados.
O arquivo do banco de dados está localizado na pasta:

data/colo_a_colo.db

A estrutura das tabelas é preparada pela aplicação durante a inicialização do banco de dados.

**Importante:** Não exclua nem substitua o arquivo do banco de dados durante a utilização normal da aplicação, pois ele contém os dados cadastrados.


## 12. Encerrar a aplicação

Para interromper o servidor Flask:

1. Volte à janela do PowerShell em que a aplicação está sendo executada.
2. Pressione "Ctrl + C".

Para desativar o ambiente virtual:
deactivate


## 13. Executar o projeto novamente

Nas próximas utilizações, não será necessário repetir todo o processo de instalação.

**Basta:**

1. Abrir a pasta do projeto.
2. Abrir o PowerShell nessa pasta.
3. Ativar o ambiente virtual, caso não ative automáticamente:
.\.venv\Scripts\Activate.ps1

4. Iniciar a aplicação:

python -m flask --app colo_a_colo.main run --debug

5. Abrir o navegador no endereço:

text
http://127.0.0.1:5001


## 14. Solução de problemas

**Problema: Python não reconhecido**
Verifique se o Python está instalado e se foi adicionado ao PATH do Windows.

**Problema: Flask não encontrado**
Confirme se o ambiente virtual está ativo e repita a instalação das dependências:

python -m pip install -e .

**Problema: Não é possível ativar o ambiente virtual**
Execute o comando de autorização temporária indicado na seção 6.

**Problema: A aplicação não inicia**
Verifique se o terminal está na pasta principal do projeto, se o ambiente virtual está ativo e se as dependências foram instaladas corretamente.


## 15. Considerações finais

A aplicação foi desenvolvida para funcionar localmente por meio do servidor de desenvolvimento do Flask.

A manutenção do banco de dados e dos arquivos do projeto é importante para preservar os registros e o funcionamento da aplicação.

---

**COLO A COLO 💙**

Amor em forma de rotina