## Sobre o Projeto

Este projeto consiste em uma interface gráfica de autenticação desenvolvida em **Python** utilizando a biblioteca **CustomTkinter**. A aplicação foi criada durante a graduação em **Análise e Desenvolvimento de Sistemas (ADS)** com o objetivo de praticar conceitos de programação orientada a eventos, construção de interfaces desktop (GUI) e validação de entradas do usuário.

### Principais aprendizados aplicados
- Estruturação de janelas, rótulos, campos de entrada e botões com `CustomTkinter`.
- Tratamento de eventos de clique e atalhos de teclado (`Enter`).
- Validação básica de formulário e exibição de feedback visual dinâmico.


# Sistema de Login (Python + CustomTkinter)

Interface gráfica simples de autenticação desenvolvida em Python com a biblioteca **CustomTkinter**. Projeto criado para fins de estudo e prática de desenvolvimento de interfaces desktop.

## Funcionalidades

- Tema escuro (`Dark`) configurado com paleta azul (`blue`).
- Campos de entrada para usuário e senha (com ocultação de caracteres).
- Validação de credenciais e aviso para campos vazios com feedback visual dinâmico.
- Suporte para submissão através da tecla `Enter`.

## Estrutura do Projeto

sistema-login-customtkinter/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore


## Pré-requisitos

- Python 3.8 ou superior

## Instalação e Execução

1. Clone este repositório:
 
   git clone https://github.com/seu-usuario/sistema-login-customtkinter.git
   cd sistema-login-customtkinter

2. (Opcional) Crie e ative um ambiente virtual:
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Linux / macOS
   source .venv/bin/activate
  

3. Instale as dependências:
   pip install -r requirements.txt
   ```

4. Execute a aplicação:
   python app.py

## Credenciais de Teste

Por se tratar de um protótipo de estudo sem conexão com banco de dados, utilize os seguintes dados para testar o acesso:

- **Usuário:** `sousa`
- **Senha:** `123456`

## Nota de Segurança

Este projeto tem caráter exclusivamente didático. Em aplicações reais, nunca armazene senhas em texto simples diretamente no código-fonte.