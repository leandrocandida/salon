# 💇‍♀️ Tania Mara Cachos - Sistema de Gestão de Salão

Sistema completo para gerenciamento de salão de beleza desenvolvido em Python Flask.

## 🚀 Instalação Rápida

### 🪟 Windows
**Instalação automática:**
1. Execute `install.bat` (duplo clique)
2. Execute `start.bat` para iniciar o sistema
3. Acesse http://localhost:5000

📖 [Guia completo para Windows](WINDOWS.md)

### 🐧 Linux / Mac
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python setup_db.py
python run.py
```

## 📋 Funcionalidades

- ✅ **Gestão de Clientes** - Cadastro completo com histórico
- ✅ **Agenda de Atendimentos** - Calendário interativo
- ✅ **Gestão de Serviços** - Procedimentos, duração e preços
- ✅ **Controle de Estoque** - Produtos e quantidades
- ✅ **Gestão Financeira** - Contas a pagar/receber
- ✅ **Gestão de Usuários** - Profissionais e permissões
- ✅ **Relatórios** - Desempenho por profissional
- ✅ **Autenticação** - Login seguro

## 🔐 Credenciais Padrão

```
Usuário: admin
Senha: secret123
```

## 🛠️ Tecnologias

- Python 3.8+
- Flask
- SQLite
- Bootstrap 5
- Font Awesome

## 📁 Estrutura

```
salon/
├── install.bat          # 🪟 Instalador Windows
├── start.bat           # 🪟 Iniciar Windows
├── stop.bat            # 🪟 Parar Windows
├── run.py              # Arquivo principal
├── setup_db.py         # Setup do banco
└── salon/
    ├── models.py       # Modelos
    ├── clients.py      # Clientes
    ├── appointments.py # Agenda
    ├── services.py     # Serviços
    └── templates/      # Interface
```

Agenda e serviços
- A agenda agora mostra um calendário integrado (FullCalendar).
- **Modal interativo**: Clique/arraste no calendário para criar agendamentos sem sair da página.
- **Edição rápida**: Clique em um evento existente para editar ou excluir diretamente no modal.
- **Validação de conflitos**: O sistema valida automaticamente sobreposição de horários e impede agendamentos conflitantes.
- Crie serviços em `/services` (duração, preço) e selecione o serviço quando criar um agendamento.
- **Timezone**: Configure o timezone da aplicação via variável de ambiente `TIMEZONE` (padrão: `America/Sao_Paulo`).

Testes rápidos
1. Acesse `/services` e crie um serviço (ex: Corte, 30 min).
2. Acesse `/appointments` para ver o calendário.
3. **Novo**: Clique em um horário no calendário — um modal abrirá instantaneamente com o formulário pré-preenchido.
4. Salve o agendamento e veja-o aparecer no calendário imediatamente (sem reload).
5. **Editar**: Clique no evento criado para abrir o modal de edição ou excluir.
6. **Validação**: Tente criar um agendamento que conflite — o sistema alertará sobre o conflito.
