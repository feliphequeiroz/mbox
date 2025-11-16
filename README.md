# 📬 Email Archive Analyzer

Ferramenta Python interativa para explorar, buscar e analisar seus emails em formato MBOX (compatível com Google Takeout, Thunderbird, etc).

## 🎯 Objetivo

Facilitar a análise de grandes arquivos de email localmente, com total segurança e privacidade - todos os dados permanecem em seu computador.

## ✨ Características

- 📊 **Estatísticas** - Veja insights sobre seu arquivo de email
- 👤 **Remetentes** - Identifique quem mais te enviou mensagens  
- 🔍 **Busca por Pessoa** - Encontre todos os emails de alguém
- 📝 **Busca por Assunto** - Procure por termos nos títulos
- 📈 **Análise Detalhada** - Compreenda padrões de comunicação
- 💬 **Visualizar Conversas** - Veja emails formatados por remetente
- ⚡ **Rápido** - Processa milhares de emails em segundos
- 🛡️ **Seguro** - Funciona 100% localmente

## 🚀 Quick Start

### Requisitos
- Python 3.7+
- Um arquivo `.mbox` com seus emails

### Instalação

1. **Clone o repositório:**
```bash
git clone https://github.com/seu-usuario/email-archive-analyzer.git
cd email-archive-analyzer
```

2. **Prepare seu arquivo MBOX:**
   - Exporte de Gmail via [Google Takeout](https://takeout.google.com)
   - Ou exporte de Thunderbird, Outlook, etc.
   - Coloque o arquivo `.mbox` no diretório do projeto

3. **Configure o caminho do arquivo:**
   - Abra `email_analyzer.py`
   - Localize a função `menu()` 
   - Atualize o caminho: `mbox_file = "/seu/caminho/arquivo.mbox"`

4. **Execute:**
```bash
python3 email_analyzer.py
```

## 📖 Como Usar

Após executar, escolha uma opção:

| Opção | Descrição |
|-------|-----------|
| **1** | 📊 Ver estatísticas gerais |
| **2** | 👤 Listar top 10 remetentes |
| **3** | 🔍 Buscar emails de uma pessoa |
| **4** | 📝 Buscar por assunto |
| **5** | �� Análise detalhada de remetente |
| **6** | 💬 Visualizar conversa com pessoa |
| **7** | ❌ Sair |

## 📁 Estrutura do Projeto

```
email-archive-analyzer/
├── email_analyzer.py          # Script principal
├── onboarding.html            # Guia completo em HTML
├── README.md                  # Este arquivo
├── .gitignore                 # Arquivos ignorados pelo Git
└── requirements.txt           # Dependências (Python built-in)
```

## 🔐 Segurança & Privacidade

- ✅ **Sem dependências externas** - Usa apenas módulos do Python padrão
- ✅ **100% local** - Nada é enviado para nenhum servidor
- ✅ **Arquivo ignorado** - `.gitignore` previne que `.mbox` seja commitado
- ✅ **Dados protegidos** - Mantenha seu arquivo `.mbox` seguro e com backup

### ⚠️ Importante

**NUNCA comite seu arquivo `.mbox` para GitHub!**

O arquivo `.gitignore` está configurado para prevenir isso, mas sempre verifique antes de fazer push.

## 🛠️ Troubleshooting

### "ModuleNotFoundError"
Certifique-se de estar usando `python3` (não `python`):
```bash
python3 --version  # Deve ser 3.7+
```

### "FileNotFoundError"
Verifique o caminho do arquivo `.mbox`:
```bash
ls -la *.mbox  # Lista arquivos MBOX no diretório atual
```

## 📚 Documentação Completa

Abra `onboarding.html` em seu navegador para guia interativo completo.

```bash
# macOS
open onboarding.html

# Linux
xdg-open onboarding.html
```

## 🎯 Próximas Ações

1. **Preparar seu arquivo MBOX** (via Google Takeout)
2. **Atualizar caminho em `email_analyzer.py`**
3. **Executar:** `python3 email_analyzer.py`
4. **Ler guia:** `onboarding.html`

---

**Desenvolvido com ❤️ para proteger sua privacidade**
