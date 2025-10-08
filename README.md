# 🎉 Sistema de Aniversário do Marcos

Sistema completo para gerenciamento de confirmação de presença e interação dos convidados em festa de aniversário.

## 📋 Descrição

Aplicação web full-stack desenvolvida com Django 6.0 (alpha) e Vue.js 3 que permite:
- Confirmação de presença por família
- Envio de mensagens e fotos pelos convidados
- Interface moderna com tema escuro e dourado
- Efeito parallax na imagem principal
- Sistema de bloqueio após confirmação

## 🛠️ Tecnologias Utilizadas

### Backend
- **Django 6.0a1** - Framework web Python
- **Django REST Framework 3.16.1** - API REST
- **Django CORS Headers 4.9.0** - Gerenciamento de CORS
- **Pillow 11.3.0** - Processamento de imagens
- **Python 3.13.5** - Linguagem de programação

### Frontend
- **Vue.js 3.4.0** - Framework JavaScript
- **Vite 5.2.0** - Build tool
- **Axios 1.7.0** - Cliente HTTP
- **Node.js 18.19.1** - Runtime JavaScript

## 🎨 Design

- **Paleta de cores**: Preto (#000) + Dourado (#ffd700)
- **Tema**: Escuro moderno e elegante
- **Responsivo**: Mobile-first design
- **Efeitos**: Parallax scroll, hover animations, dropdowns customizados

## 📁 Estrutura do Projeto

```
TesteDjangoV6/
├── marcos_birthday/          # Configurações Django
│   ├── settings.py          # Configurações do projeto
│   ├── urls.py              # URLs principais
│   └── wsgi.py
│
├── participants/            # App de participantes
│   ├── models.py           # Family, Participant
│   ├── serializers.py      # Serializers DRF
│   ├── views.py            # ViewSets da API
│   └── admin.py            # Admin do Django
│
├── chat/                   # App de mensagens/fotos
│   ├── models.py          # Message, Photo
│   ├── serializers.py     # Serializers DRF
│   ├── views.py           # ViewSets da API
│   └── admin.py           # Admin do Django
│
├── frontend/              # Aplicação Vue.js
│   ├── src/
│   │   ├── components/
│   │   │   ├── BirthdayHeader.vue      # Cabeçalho com imagem
│   │   │   ├── FamilyConfirmation.vue  # Confirmação de presença
│   │   │   └── MessagePhotoSection.vue # Envio de mensagens/fotos
│   │   ├── App.vue
│   │   └── main.js
│   ├── package.json
│   └── vite.config.js
│
├── media/                 # Uploads (fotos)
├── db.sqlite3            # Banco de dados SQLite
├── populate_data.py      # Script de dados mockados
├── manage.py
└── .gitignore
```

## 🗄️ Modelos de Dados

### Family (Família)
- `name` - Nome da família (único)
- `is_confirmed` - Confirmou presença?
- `confirmed_at` - Data/hora da confirmação
- `created_at`, `updated_at`

### Participant (Participante)
- `family` - FK para Family
- `name` - Nome do participante
- `email`, `phone` - Contatos (opcional)
- `will_attend` - Vai participar?
- `created_at`, `updated_at`

### Message (Mensagem)
- `participant` - FK para Participant
- `content` - Texto da mensagem
- `created_at`

### Photo (Foto)
- `participant` - FK para Participant
- `image` - Arquivo da imagem
- `caption` - Legenda (opcional)
- `created_at`

## 🚀 Como Rodar o Projeto

### Pré-requisitos
- Python 3.13.5 (gerenciado via pyenv)
- Node.js 18.19.1
- Git

### 1. Backend (Django)

```bash
# Configurar Python correto
pyenv local 3.13.5

# Instalar dependências
pip install Django==6.0a1 djangorestframework django-cors-headers Pillow

# Aplicar migrações
python manage.py migrate

# Criar superusuário (admin/admin123 já criado)
python manage.py createsuperuser

# Popular com dados mockados (100 participantes, 34 famílias)
python populate_data.py

# Rodar servidor
python manage.py runserver
```

**Backend rodando em**: http://127.0.0.1:8000
**Admin Django**: http://127.0.0.1:8000/admin/

### 2. Frontend (Vue.js)

```bash
# Entrar na pasta frontend
cd frontend

# Instalar dependências
npm install

# Rodar servidor de desenvolvimento
npm run dev
```

**Frontend rodando em**: http://localhost:5173

## 🔑 Credenciais de Acesso

### Admin Django
- **URL**: http://127.0.0.1:8000/admin/
- **Usuário**: admin
- **Senha**: admin123

## 📡 API Endpoints

### Famílias
- `GET /api/families/` - Lista todas as famílias
- `GET /api/families/{id}/` - Detalhes de uma família
- `POST /api/families/{id}/confirm/` - Confirmar presença
  ```json
  {
    "participant_ids": [1, 2, 3]
  }
  ```

### Mensagens
- `GET /api/messages/` - Lista todas as mensagens
- `POST /api/messages/` - Criar nova mensagem
  ```json
  {
    "participant": 1,
    "content": "Parabéns Marcos!"
  }
  ```

### Fotos
- `GET /api/photos/` - Lista todas as fotos
- `POST /api/photos/` - Fazer upload de foto (multipart/form-data)
  ```
  participant: 1
  image: [arquivo]
  caption: "Momento especial"
  ```

## 🎯 Funcionalidades Implementadas

### ✅ Confirmação de Presença
- Dropdown customizado para seleção de família
- Exibe ícone, nome da família e número de membros
- Badge verde para famílias já confirmadas
- Dropdown multiselect para escolher participantes
- Bloqueia nova confirmação após confirmado

### ✅ Mensagens e Fotos
- Só aparecem após confirmação da família
- Seletor de participante (quem está enviando)
- Textarea para mensagens
- Upload de fotos com legenda opcional
- Validação de família confirmada no backend

### ✅ Design Visual
- Imagem full-screen com efeito parallax (fade out ao scrollar)
- Título abaixo da imagem com borda dourada
- Cards de informações do evento (data, horário, local)
- Dropdowns completamente customizados
- Scrollbar personalizada (dourada)
- Totalmente responsivo (mobile + desktop)

## 🎨 Componentes Vue

### BirthdayHeader.vue
- Hero section com imagem em tela cheia
- Efeito parallax (imagem desaparece ao scrollar)
- Título e informações do evento
- Cards responsivos para data/hora/local

### FamilyConfirmation.vue
- Dropdown customizado de famílias
- Dropdown multiselect de participantes
- Botão de confirmação estilizado
- Validações e mensagens de erro

### MessagePhotoSection.vue
- Seletor de participante
- Área para escrever mensagens
- Upload de fotos com preview
- Feedback de sucesso/erro

## 📱 Responsividade

### Breakpoints
- **Mobile**: < 480px
- **Tablet**: 480px - 768px
- **Desktop**: > 768px

### Adaptações Mobile
- Grid de 1 coluna
- Fontes reduzidas
- Padding/margin otimizados
- Hero image ajustada
- Dropdowns em tela cheia

## 🔒 Regras de Negócio

1. **Confirmação única**: Família só pode confirmar presença uma vez
2. **Bloqueio de conteúdo**: Mensagens/fotos só após confirmação
3. **Validação no backend**: API valida se família está confirmada
4. **Seleção múltipla**: Permite escolher quais membros vão participar

## 📦 Dados Mockados

O script `populate_data.py` cria:
- **34 famílias** com sobrenomes brasileiros
- **100 participantes** distribuídos nas famílias
- Nomes, emails e telefones únicos
- Dados prontos para teste

## 🐛 Troubleshooting

### Erro de versão do Node.js
- Projeto usa Vite 5.2.0 (compatível com Node 18+)
- Se aparecer erro, verificar versão do Node

### Erro de CORS
- Configurado em `settings.py`: `CORS_ALLOWED_ORIGINS`
- Frontend deve rodar em `localhost:5173`

### Imagem não carrega
- Verificar URL da imagem em `BirthdayHeader.vue`
- URL atual: `https://cdn.temfestinha.com/...`

### Parallax não funciona
- Verificar se `handleScroll` está registrado
- Console do navegador para debug

## 🔄 Próximos Passos / Melhorias Futuras

- [ ] Galeria de fotos enviadas
- [ ] Feed de mensagens em tempo real
- [ ] Notificações por email
- [ ] QR Code para cada família
- [ ] Dashboard de estatísticas no admin
- [ ] Exportação de lista de confirmados
- [ ] Sistema de autenticação por token
- [ ] PWA para instalação mobile
- [ ] Tradução i18n

## 📝 Notas Importantes

- Django 6.0a1 é versão **alpha** (uso apenas para desenvolvimento)
- Python 3.12+ requerido para Django 6.0
- Banco SQLite adequado apenas para desenvolvimento
- Configurar `.env` para produção com SECRET_KEY segura
- Usar PostgreSQL em produção
- Configurar armazenamento de mídia (S3, Cloudinary, etc.)

## 👨‍💻 Desenvolvido por

**Eduardo Spinelli**
Projeto: Sistema de Aniversário
Data: Outubro 2025

---

## 📄 Licença

Este é um projeto privado para uso pessoal.

---

**🎂 Parabéns Marcos! 🎂**
