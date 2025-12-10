# Sistema para Salão de Cabelo

Aplicação web simples (Flask) para gerenciar estoque, contas a pagar/receber e agenda de um salão de cabelo. Possui autenticação por login e senha.

Funcionalidades
- Autenticação (login / registro)
- Controle de estoque (produtos)
- Contas a pagar / receber
- Agenda de atendimentos com calendário interativo
- Cadastro de serviços (nome, duração, preço)
- Validação de conflitos de horários
- Suporte a timezone (configurável)

Como usar (rápido)

1. criar virtualenv e instalar dependências

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. criar banco de dados e rodar

```bash
# alternativa curta sem alembic (usa sqlite e cria tabelas direto):
python setup_db.py  # cria banco e cria usuário admin:admin@example.com / secret123

# ou com flask-migrate/Alembic (mais recomendado para produção):
export FLASK_APP=run.py
flask db init     # primeira vez
flask db migrate
flask db upgrade
python run.py
```
```

3. acessar http://localhost:5000

**Configuração de Timezone (opcional)**

Por padrão, o sistema usa `America/Sao_Paulo`. Para alterar:

```bash
export TIMEZONE=America/Sao_Paulo  # ou outro timezone válido
python run.py
```

Nota: Ainda em desenvolvimento — interface mínima para começar. Sinta-se à vontade para abrir issues/planos para melhorias (relatórios, permissões, backups, etc).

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
