# 💇‍♀️ Tania Mara Cachos - Sistema de Gestão de Salão

Sistema completo para gerenciamento de salão de beleza desenvolvido em Python Flask.

## 🖥️ Instalação no Windows

### Pré-requisitos

1. **Python 3.8 ou superior**
   - Baixe em: https://www.python.org/downloads/
   - ⚠️ **IMPORTANTE**: Durante a instalação, marque a opção "Add Python to PATH"

### Instalação Automática

1. **Baixe ou clone este repositório**

2. **Execute o instalador**
   - Duplo clique em `install.bat`
   - Aguarde a instalação das dependências
   - O banco de dados será criado automaticamente

### Iniciando o Sistema

**Método 1: Duplo clique**
- Duplo clique no arquivo `start.bat`

**Método 2: Linha de comando**
```cmd
start.bat
```

**Método 3: Manual**
```cmd
.venv\Scripts\activate
python run.py
```

### Acessando o Sistema

Após iniciar o sistema, abra seu navegador e acesse:
```
http://localhost:5000
```

### Credenciais Padrão

```
Usuário: admin
Senha: secret123
```

⚠️ **Recomendação**: Altere a senha após o primeiro acesso!

## 📋 Funcionalidades

### ✅ Gestão de Clientes
- Cadastro completo de clientes
- Histórico de atendimentos
- Busca avançada
- Perfil detalhado com estatísticas

### ✅ Agenda de Atendimentos
- Calendário visual interativo
- Agendamento por profissional
- Status de atendimento (Agendado/Concluído/Cancelado)
- Notificações e lembretes

### ✅ Gestão de Serviços
- Cadastro de serviços e procedimentos
- Duração e precificação
- Categorização

### ✅ Controle de Estoque
- Gerenciamento de produtos
- Controle de quantidade
- Alertas de estoque baixo

### ✅ Gestão Financeira
- Contas a pagar e receber
- Controle de fluxo de caixa
- Relatórios financeiros

### ✅ Gestão de Usuários/Profissionais
- Cadastro de profissionais
- Controle de acesso
- Relatórios de desempenho

### ✅ Relatórios
- Serviços por profissional
- Faturamento
- Estatísticas de atendimento

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3 + Flask
- **Banco de Dados**: SQLite (incluso)
- **Frontend**: Bootstrap 5 + Font Awesome
- **Autenticação**: Flask-Login

## 📁 Estrutura do Projeto

```
salon/
├── install.bat          # Instalador automático
├── start.bat           # Iniciador do sistema
├── run.py              # Arquivo principal
├── setup_db.py         # Configuração do banco
├── requirements.txt    # Dependências Python
├── app.db             # Banco de dados SQLite
└── salon/
    ├── __init__.py
    ├── models.py       # Modelos de dados
    ├── auth.py         # Autenticação
    ├── clients.py      # Gestão de clientes
    ├── appointments.py # Agendamentos
    ├── services.py     # Serviços
    ├── users.py        # Usuários
    ├── inventory.py    # Estoque
    ├── accounts.py     # Financeiro
    ├── static/         # CSS, JS, imagens
    └── templates/      # Templates HTML
```

## 🔧 Resolução de Problemas

### Python não reconhecido
**Erro**: `'python' is not recognized as an internal or external command`

**Solução**:
1. Reinstale o Python marcando "Add Python to PATH"
2. Ou adicione manualmente o Python ao PATH do Windows

### Porta 5000 em uso
**Erro**: `Address already in use`

**Solução**:
1. Feche outros programas usando a porta 5000
2. Ou edite `run.py` e altere a porta:
```python
app.run(debug=True, port=5001)
```

### Erro ao instalar dependências
**Solução**:
```cmd
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 🔄 Atualizando o Sistema

1. Faça backup do arquivo `app.db`
2. Baixe a nova versão
3. Substitua os arquivos (exceto `app.db`)
4. Execute:
```cmd
.venv\Scripts\activate
pip install -r requirements.txt --upgrade
```

## 💾 Backup dos Dados

**Importante**: Faça backup regular do arquivo `app.db`

```cmd
copy app.db backup\app_backup_%date:~-4,4%%date:~-7,2%%date:~-10,2%.db
```

## 🌐 Acesso em Rede Local

Para acessar de outros computadores na mesma rede:

1. Edite `run.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

2. No firewall do Windows, permita conexões na porta 5000

3. Descubra seu IP local:
```cmd
ipconfig
```

4. Acesse de outros dispositivos:
```
http://SEU_IP_LOCAL:5000
```

## 📞 Suporte

Para problemas ou dúvidas:
- Verifique a documentação
- Consulte os logs de erro
- Entre em contato com o desenvolvedor

## 📝 Licença

Sistema desenvolvido para uso interno e comercial.

---

**Desenvolvido com ❤️ para Tania Mara Cachos**
