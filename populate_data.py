import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'marcos_birthday.settings')
django.setup()

from participants.models import Family, Participant

# Limpar dados existentes
print("Limpando dados existentes...")
Participant.objects.all().delete()
Family.objects.all().delete()

# Nomes de famílias
family_names = [
    "Silva", "Santos", "Oliveira", "Souza", "Rodrigues", "Ferreira", "Alves",
    "Pereira", "Lima", "Gomes", "Ribeiro", "Martins", "Carvalho", "Rocha",
    "Almeida", "Costa", "Araújo", "Melo", "Barbosa", "Cardoso", "Nascimento",
    "Dias", "Castro", "Campos", "Freitas", "Mendes", "Moreira", "Teixeira",
    "Pinto", "Monteiro", "Nunes", "Vieira", "Correia", "Ramos"
]

# Primeiros nomes
first_names = [
    "João", "Maria", "José", "Ana", "Pedro", "Mariana", "Lucas", "Juliana",
    "Gabriel", "Beatriz", "Rafael", "Larissa", "Felipe", "Camila", "Bruno",
    "Fernanda", "Gustavo", "Patrícia", "Rodrigo", "Amanda", "Diego", "Júlia",
    "Thiago", "Aline", "Matheus", "Renata", "Daniel", "Carolina", "André",
    "Vanessa", "Fernando", "Gabriela", "Carlos", "Letícia", "Paulo", "Isabela",
    "Marcelo", "Débora", "Ricardo", "Jéssica", "Leonardo", "Tatiane", "Vinícius",
    "Bruna", "Henrique", "Simone", "Fábio", "Luciana", "Leandro", "Carla",
    "Alexandre", "Adriana", "Roberto", "Bianca", "Antônio", "Cristina", "Sérgio",
    "Michele", "Eduardo", "Priscila", "Marcos", "Natália", "Guilherme", "Raquel",
    "Maurício", "Sandra", "César", "Elaine", "Renato", "Márcia", "Cristiano",
    "Luciane", "Douglas", "Andréia", "Fábio", "Rosana", "Jorge", "Silvia",
    "Rogério", "Daniela", "Anderson", "Franciele", "William", "Karina",
    "Jonas", "Sabrina", "Tiago", "Regina", "Ivan", "Mônica", "Nelson",
    "Cláudia", "Francisco", "Viviane", "Miguel", "Denise", "Alberto", "Marta"
]

# Domínios de email
email_domains = ["gmail.com", "hotmail.com", "yahoo.com.br", "outlook.com", "uol.com.br"]

print("Criando 34 famílias...")
families = []
for family_name in family_names:
    family = Family.objects.create(
        name=f"Família {family_name}",
        is_confirmed=False
    )
    families.append(family)
    print(f"✓ Criada: Família {family_name}")

print("\nCriando 100 participantes distribuídos nas famílias...")
participant_count = 0
used_names = set()

for i, family in enumerate(families):
    # Cada família terá entre 2 e 4 membros
    if participant_count >= 100:
        break

    # Distribuir participantes de forma que totalize ~100
    if i < 20:
        num_members = 3  # Primeiras 20 famílias com 3 membros = 60
    elif i < 30:
        num_members = 4  # Próximas 10 famílias com 4 membros = 40
    else:
        num_members = 0  # Últimas 4 famílias sem membros para totalizar 100

    family_last_name = family.name.replace("Família ", "")

    for j in range(num_members):
        if participant_count >= 100:
            break

        # Gerar nome único
        while True:
            first_name = random.choice(first_names)
            full_name = f"{first_name} {family_last_name}"
            if full_name not in used_names:
                used_names.add(full_name)
                break

        # Gerar email
        email_base = full_name.lower().replace(" ", ".")
        email_base = email_base.replace("á", "a").replace("é", "e").replace("í", "i")
        email_base = email_base.replace("ó", "o").replace("ú", "u").replace("ã", "a")
        email_base = email_base.replace("õ", "o").replace("ç", "c").replace("â", "a")
        email_base = email_base.replace("ê", "e").replace("ô", "o")
        email = f"{email_base}@{random.choice(email_domains)}"

        # Gerar telefone
        phone = f"({random.randint(11, 99)}) {random.randint(90000, 99999)}-{random.randint(1000, 9999)}"

        participant = Participant.objects.create(
            family=family,
            name=full_name,
            email=email,
            phone=phone,
            will_attend=False
        )

        participant_count += 1
        print(f"✓ {participant_count}/100 - {full_name} ({family.name})")

print(f"\n{'='*60}")
print(f"✅ Dados criados com sucesso!")
print(f"{'='*60}")
print(f"📊 Total de famílias: {Family.objects.count()}")
print(f"👥 Total de participantes: {Participant.objects.count()}")
print(f"\n🔑 Acesse o admin em: http://127.0.0.1:8000/admin/")
print(f"   Usuário: admin")
print(f"   Senha: admin123")
print(f"\n🌐 Acesse o frontend em: http://localhost:5173")
print(f"{'='*60}")
