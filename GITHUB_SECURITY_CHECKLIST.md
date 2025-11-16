# 🔐 Checklist de Segurança para GitHub

Use este checklist antes de fazer push para GitHub para garantir que NENHUM dado pessoal será exposto.

## ✅ Antes de fazer qualquer commit

- [ ] Revisar `.gitignore` está no lugar
- [ ] Nenhum arquivo `.mbox` será commitado
- [ ] Nenhum dado pessoal em comentários do código
- [ ] Remover paths com dados pessoais do código

## 📋 Itens Verificados

### 1️⃣ Arquivos que NÃO devem ser commitados

```bash
# Verificar se esses arquivos existem mas NÃO serão adicionados:

# ❌ Emails
*.mbox
*.eml
*.mail

# ❌ Contatos
*.vcf
Starred in Android/

# ❌ Dados
email_data.json

# ❌ Configuração pessoal
config.local.py
.env
```

**Como verificar:**
```bash
git status  # Nenhum arquivo .mbox deve aparecer em "Changes not staged for commit"
```

### 2️⃣ Código limpo

- [ ] Nenhum path absoluto com `/Users/feliphequeiroz/` no código
- [ ] Nenhum email pessoal em comentários
- [ ] Nenhuma informação sensível em print statements
- [ ] Placeholder para config: `/seu/caminho/arquivo.mbox`

**Como verificar:**
```bash
# Buscar por paths pessoais
grep -r "feliphequeiroz" .

# Buscar por emails reais
grep -r "@botconversa.com.br" .
```

Resultado esperado: **NENHUMA correspondência** (exceto em comentários explicativos)

### 3️⃣ Documentação segura

- [ ] README não expõe dados pessoais
- [ ] Exemplos usam nomes genéricos (João, Maria, etc)
- [ ] Nenhuma screenshot com dados reais
- [ ] Caminhos são relativos ou placeholders

### 4️⃣ Git configurado corretamente

- [ ] `.gitignore` está no root do projeto
- [ ] `.gitignore` foi adicionado ao git: `git add .gitignore`
- [ ] Nenhum arquivo `.mbox` em cache do git

**Para limpar cache do Git:**
```bash
# Se acidentalmente adicionou um arquivo, remova do cache:
git rm --cached "Todos os e-mails, incluindo Spam e Lixeira-002.mbox"
git commit -m "Remove email archive from tracking"

# Verificar que não será mais rastreado:
git ls-files | grep ".mbox"  # Deve estar vazio
```

## 🚀 Procedimento de Deploy

### Step 1: Verificação Final
```bash
# Na raiz do projeto
git status

# Resultado esperado:
# - Nenhum arquivo .mbox
# - Nenhum arquivo .vcf
# - Apenas arquivos de código/documentação
```

### Step 2: Adicionar arquivos com segurança
```bash
# Adicionar seletivamente (não use 'git add .')
git add email_analyzer.py
git add onboarding.html
git add README.md
git add .gitignore
git add .github/copilot-instructions.md

# Verificar o que será commitado
git diff --cached
```

### Step 3: Commit
```bash
git commit -m "Initial commit: Email Archive Analyzer

- Interactive email analysis tool
- Support for MBOX files
- Local-only processing (100% private)
- No external dependencies"
```

### Step 4: Verificação antes do push
```bash
# Listar arquivos que serão pushed
git ls-files

# Verificar NÃO contém:
# - *.mbox
# - *.vcf
# - email_data.json
# - Takeout/
# - Starred/
```

### Step 5: Push
```bash
git push origin main
```

### Step 6: Verificação no GitHub
1. Abra seu repo no GitHub
2. Verifique files listados:
   - ✅ `email_analyzer.py`
   - ✅ `onboarding.html`
   - ✅ `README.md`
   - ✅ `.gitignore`
   - ❌ Nenhum arquivo `.mbox`
   - ❌ Nenhuma pasta `Takeout/`

## 🔒 Proteção Adicional

### Configuração de Git global (recomendado)
```bash
# Configurar Git para sempre pedir confirmação antes de commits grandes
git config --global core.safecrlf true

# Adicionar hook pré-commit (opcional - mais seguro)
# Previne commits com arquivos sensíveis
```

### .gitignore Advanced
Se você usar outros clientes de email:
```bash
# Thunderbird
*.msf
*.mork

# Outlook
*.pst
*.ost

# Apple Mail
~/Library/Mail/

# Adicione suas extensões sensíveis aqui
```

## ⚠️ Emergência: Remover dados acidentalmente commitados

Se você acidentalmente fez push com um arquivo sensível:

```bash
# ❌ NUNCA faça apenas delete local e re-push!

# 1. Remover do histórico:
git filter-branch --tree-filter 'rm -f "Todos os e-mails, incluindo Spam e Lixeira-002.mbox"' HEAD

# 2. Force push (CUIDADO - reescreve histórico):
git push --force origin main

# 3. Notificar: Se foi um repo público, avise que houve vazamento!
```

**Melhor: prevenir desde o início com `.gitignore` correto**

## 📝 Template de Commit Seguro

```bash
git commit -m "Add feature X

- Describe changes
- No personal data included
- All sensitive files ignored per .gitignore
- Ready for public repository"
```

## 🎯 Checklist Final Antes do Push

```
SEGURANÇA:
[ ] .gitignore existe e está adicionado
[ ] Nenhum arquivo .mbox/vcf/pst será pushed
[ ] Nenhum path pessoal no código
[ ] Nenhum email real em comments
[ ] README não expõe dados

QUALIDADE:
[ ] Código testado e funciona
[ ] Documentação completa
[ ] Exemplos usam dados fictícios
[ ] Readme tem instruções claras

GIT:
[ ] git status mostra só arquivos seguros
[ ] git diff --cached está revisado
[ ] Mensagem de commit é descritiva
[ ] Nenhum arquivo não-intencional
```

---

## 📞 Se você acidentalmente...

### ...commitou seu arquivo .mbox
**AÇÃO IMEDIATA:**
1. `git rm --cached *.mbox`
2. Adicionar a `.gitignore`
3. `git commit --amend`
4. Force push: `git push --force`
5. Se já era público: regenere senhas/tokens

### ...expôs um email pessoal
1. Remove os dados do repositório
2. Force push a branch
3. Notifique qualquer pessoa que tivesse acesso
4. Considere regenerar credenciais

### ...não tem certeza se está seguro
```bash
# Auditoria completa de segurança:
git ls-files | grep -E "\.(mbox|vcf|pst|eml)" 
# Deve retornar vazio!

git log -p | grep -E "(@hotmail|@gmail|@outlook)" | head -5
# Se encontrar emails reais, há problema!
```

---

**Lembre-se: É melhor ser paranóico agora do que se arrepender depois! 🔐**

---

## Referências Úteis

- [Git Documentation - .gitignore](https://git-scm.com/docs/gitignore)
- [GitHub - Removing Sensitive Data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [OWASP - Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
