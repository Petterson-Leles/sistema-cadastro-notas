# 📚 Sistema de Cadastro de Notas

Aplicação desktop em **Python + Tkinter** para cadastrar alunos, lançar quatro notas e consultar o boletim com a média calculada automaticamente.

Projeto de estudo de lógica de programação: começou como um programa de terminal com listas e ganhou uma interface gráfica.

## ✨ Funcionalidades

- **Cadastro de aluno** com nome e 4 notas, validando campos vazios e valores não numéricos
- **Consulta de boletim individual** pelo nome do aluno
- **Relatório geral** numa tabela (`ttk.Treeview`) com todas as notas e a média, atualizado a cada cadastro

## 🛠️ Tecnologias

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-informational?style=flat-square)

## ▶️ Como rodar

Precisa do Python 3 (o Tkinter já vem junto no Windows e no macOS).

```bash
git clone https://github.com/Petterson-Leles/sistema-cadastro-notas.git
cd sistema-cadastro-notas
python main.py
```

## 🧠 O que pratiquei

- Estruturas de dados com listas paralelas
- Funções, tratamento de erros (`try/except`) e validação de entrada
- Organização de interface com `LabelFrame`, `grid` e `pack`

## 🚀 Próximos passos

- [ ] Trocar as listas paralelas por um dicionário ou uma classe `Aluno`
- [ ] Salvar os dados em arquivo (JSON/CSV) ou num banco SQLite
- [ ] Editar e excluir alunos pela tabela
- [ ] Separar a lógica (back-end) da interface

---

Feito por [Petterson Leles](https://github.com/Petterson-Leles)
