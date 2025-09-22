# 📦 Sistema de Gerenciamento de Estoque em Python

## 📝 Descrição

Este é um projeto de um sistema simples para gerenciamento de estoque, desenvolvido em Python e operado inteiramente via linha de comando (CLI). Ele permite ao usuário adicionar, remover e listar produtos, com todos os dados sendo salvos localmente em um arquivo `estoque.json` para garantir a persistência das informações entre as sessões de uso.

Este projeto foi criado como uma forma de aplicar e solidificar conceitos fundamentais de programação em um cenário prático e similar a uma necessidade de negócio real.

## ✨ Funcionalidades

-   ➕ **Adicionar Produtos:** Permite o registro de novos itens no estoque, solicitando nome, categoria e quantidade.
-   ➖ **Remover Produtos:** Exclui um produto do estoque através de seu nome.
-   📋 **Exibir Relatório:** Lista todos os produtos cadastrados, suas informações e a contagem total de itens no estoque.
-   💾 **Persistência de Dados:** Salva automaticamente todas as alterações no arquivo `estoque.json` ao finalizar o programa e carrega os dados existentes ao iniciar.

## 🛠️ Tecnologias Utilizadas

-   **Python **
-   Módulo nativo `json` para manipulação e persistência de dados.

## 💻 Como Usar

Após iniciar o programa, você poderá usar os seguintes comandos:

-   `registrar`: Para adicionar um novo produto ao estoque.
-   `remover`: Para excluir um produto existente.
-   `relatorio`: Para visualizar a lista completa de produtos.
-   `finalizar`: Para encerrar o programa e salvar todas as alterações.
