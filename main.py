import customtkinter as ctk
import json

# aparência
ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('blue')

# janela
app = ctk.CTk()
app.title('🛒 Lista Inteligente')
app.geometry('500x600')

# ------------------ DADOS ------------------
itens = []

# ------------------ FUNÇÕES ------------------

def salvar_dados():
    with open('dados.json', 'w') as f:
        json.dump(itens, f, indent=4)


def carregar_dados():
    global itens
    try:
        with open('dados.json', 'r') as f:
            itens = json.load(f)
    except:
        itens = []


def remover_item(item):
    itens.remove(item)
    salvar_dados()
    atualizar_lista()

def gerar_lista_compra():
    produtos = {}

    # agrupar os produtos
    for item in itens:
        produtos.setdefault(item['produto'], []).append(item)

    lista_final = []

    # pegar o menor preço de cada produto
    for produto, lista in produtos.items():
        menor_item = min(lista, key=lambda x: x['preco'])
        lista_final.append(menor_item)

    return lista_final

def mostrar_lista_compra():
    # limpar a tela
    for widget in frame_lista.winfo_children():
        widget.destroy()

    titulo = ctk.CTkLabel(
        frame_lista,
        text=' Melhor Compra por Mercado',
        font=('Arial', 18, 'bold')
    )
    titulo.pack(padx=10)

    lista = gerar_lista_compra()
    mercados = agrupar_por_mercado(lista)

    total_geral = 0

    # mostrar por mercado
    for mercado, itens_mercado in mercados.items():

        titulo_mercado = ctk.CTkLabel(
            frame_lista,
            text=f' {mercado}',
            font=('Arial', 16, 'bold')
        )
        titulo_mercado.pack(anchor='w', padx=10, pady=(10, 2))

        total_mercado = 0

        for item in itens_mercado:
            qtd = item.get('quantidade', 1)
            preco = item['preco']
            total = preco * qtd

            total_mercado += total
            total_geral += total

            texto = f'{item['produto']} ({qtd}x) -> R$ {total:.2f}'

            label = ctk.CTkLabel(frame_lista, text=texto)
            label.pack(anchor='w', padx=20, pady=2)

        # total por mercado
        label_total_mercado = ctk.CTkLabel(
            frame_lista,
            text=f'Subtotal: R$ {total_mercado:.2f}',
            text_color='#00C853'
        )
        label_total_mercado.pack(anchor='w', padx=20, pady=(0, 5))
    
    # total geral
    label_total = ctk.CTkLabel(
        frame_lista,
        text=f' Total Geral: R$ {total_geral:.2f}',
        font=('Arial', 16, 'bold'),
        text_color='#00C853'

    )
    label_total.pack(padx=10)

# função para agrupar por mercado
def agrupar_por_mercado(lista):
    mercados = {}

    for item in lista:
        mercado = item['mercado']
        mercados.setdefault(mercado, []).append(item)

    return mercados

# decidir qual melhor mercado para compra única
# essa função:
    # soma todos os produtos por mercado
    # calcula total por mercado
    # retorna o mercado mais barato
def calcular_melhor_mercado_unico():
    mercados = {}

    for item in itens:
        mercado = item['mercado']
        qtd = item.get('quantidade', 1)
        preco = item['preco']

        total = preco * qtd

        mercados[mercado] = mercados.get(mercado, 0) + total

    # encontrar o menor total
    melhor_mercado = min(mercados, key=mercados.get)

    return melhor_mercado, mercados

def mostrar_melhor_mercado():
    # limpar tela
    for widget in frame_lista.winfo_children():
        widget.destroy()

    titulo = ctk.CTkLabel(
        frame_lista,
        text=' Melhor Mercado Para Compra Única',
        font=('Arial', 18, 'bold')
    )
    titulo.pack(padx=10)

    melhor, mercados = calcular_melhor_mercado_unico()

    # mostrar todos
    for mercado, total in mercados.items():
        cor='white'
        if mercado == melhor:
            cor='#00C853'

        label = ctk.CTkLabel(
            frame_lista,
            text=f' {mercado} -> R$ {total:.2f}',
            text_color=cor
        )
        label.pack(anchor='w', padx=10, pady=3)

    # destaque final
    destaque = ctk.CTkLabel(
        frame_lista,
        text=f' Melhor opção: {melhor}',
        font=('Arial', 16, 'bold'),
        text_color='#00C853'
    )
    destaque.pack(pady=10)

# função para total otimizado
def calcular_total_otimizado():
    lista = gerar_lista_compra()

    total = 0
    for item in lista:
        qtd = item.get('quantidade', 1)
        total += item['preco'] * qtd
    
    return total

# função para comparação de cenários
def comparar_cenarios():
    # limpar tela
    for widget in frame_lista.winfo_children():
        widget.destroy()

    titulo = ctk.CTkLabel(
        frame_lista,
        text=' Comparação de Cenários',
        font=('Arial', 18, 'bold')
    )
    titulo.pack(padx=10)

    # calcular totais
    total_otimizado = calcular_total_otimizado()
    melhor_mercado, mercados = calcular_melhor_mercado_unico()
    total_unico = mercados[melhor_mercado]

    economia = total_unico - total_otimizado

    # exibir os valores
    label1 = ctk.CTkLabel(
        frame_lista,
        text=f' Melhor preço por produto -> R$ {total_otimizado:.2f}'
    )
    label1.pack(anchor='w', padx=10, pady=5)

    label2 = ctk.CTkLabel(
        frame_lista,
        text=f' Melhor mercado único ({melhor_mercado}) -> R$ {total_unico:.2f}'
    )
    label2.pack(anchor='w', padx=10, pady=5)

    # destacando a economia
    cor = '#00C853' if economia > 0 else 'red'

    label3 = ctk.CTkLabel(
        frame_lista,
        text=f' Economia: R$ {economia:.2f}'
    )
    label3.pack(pady=10)

def atualizar_lista():
    # limpar tela
    for widget in frame_lista.winfo_children():
        widget.destroy()

    # agrupar produtos
    produtos = {}
    for item in itens:
        produtos.setdefault(item['produto'], []).append(item)

    # 🔥 calcular economia total
    economia_total = 0
    for lista in produtos.values():
        menor = min(i['preco'] for i in lista)
        maior = max(i['preco'] for i in lista)
        economia_total += (maior - menor)

    # 🔹 mostrar total
    label_total = ctk.CTkLabel(
        frame_lista,
        text=f"💰 Economia Total: R$ {economia_total:.2f}",
        font=('Arial', 16, 'bold'),
        text_color="#00C853"
    )
    label_total.pack(anchor='w', padx=10, pady=10)

    # 🔹 renderizar produtos
    for produto, lista in produtos.items():

        titulo = ctk.CTkLabel(
            frame_lista,
            text=f"📦 {produto}",
            font=("Arial", 18, "bold")
        )
        titulo.pack(anchor='w', padx=10, pady=(10, 2))

        menor_preco = min(i['preco'] for i in lista)
        maior_preco = max(i['preco'] for i in lista)
        economia = maior_preco - menor_preco

        label_economia = ctk.CTkLabel(
            frame_lista,
            text=f"💰 Economia: R$ {economia:.2f}",
            text_color="#00C853"
        )
        label_economia.pack(anchor='w', padx=20, pady=(0, 5))

        # itens
        for item in lista:
            preco = item['preco']
            mercado = item['mercado']

            texto = f"R$ {preco:.2f} - {mercado}"

            # card
            linha = ctk.CTkFrame(frame_lista, corner_radius=10)
            linha.pack(fill='x', padx=10, pady=5)

            container = ctk.CTkFrame(linha, fg_color='transparent')
            container.pack(fill='x', padx=10, pady=8)

            cor = "#FFFFFF"
            if preco == menor_preco:
                cor = "#00C853"

            label = ctk.CTkLabel(
                container,
                text=texto,
                text_color=cor
            )
            label.pack(side='left')

            btn = ctk.CTkButton(
                container,
                text="🗑️",
                width=40,
                fg_color="#D32F2F",
                hover_color="#B71C1C",
                command=lambda i=item: remover_item(i)
            )
            btn.pack(side='right')


def adicionar_item():
    produto = input_produto.get()
    preco = input_preco.get()
    mercado = input_mercado.get()
    qtd = input_qtd.get()

    if not produto or not preco or not mercado or not qtd:
        label_msg.configure(text="Preencha todos os campos")
        return

    try:
        preco = float(preco)
        qtd = int(qtd)
    except:
        label_msg.configure(text="Preço ou quantidade inválida")
        return

    label_msg.configure(text="")

    itens.append({
        'produto': produto,
        'preco': preco,
        'mercado': mercado,
        'quantidade': qtd
    })

    salvar_dados()
    atualizar_lista()

    # limpar inputs
    input_produto.delete(0, 'end')
    input_preco.delete(0, 'end')
    input_mercado.delete(0, 'end')
    input_qtd.delete(0, 'end')

    input_produto.focus()


# ------------------ UI ------------------

titulo = ctk.CTkLabel(app, text='🛒 Lista Inteligente', font=('Arial', 22, 'bold'))
titulo.pack(pady=10)

frame_topo = ctk.CTkFrame(app)
frame_topo.pack(fill='x', padx=10, pady=10)

input_produto = ctk.CTkEntry(frame_topo, placeholder_text='Produto', width=140)
input_preco = ctk.CTkEntry(frame_topo, placeholder_text='Preço', width=100)
input_mercado = ctk.CTkEntry(frame_topo, placeholder_text='Mercado', width=140)
input_qtd = ctk.CTkEntry(frame_topo, placeholder_text='Qtd', width=60)

input_produto.grid(row=0, column=0, padx=5, pady=5)
input_preco.grid(row=0, column=1, padx=5, pady=5)
input_mercado.grid(row=0, column=2, padx=5, pady=5)
input_qtd.grid(row=0, column=3, padx=5)

btn_add = ctk.CTkButton(
    frame_topo, 
    text='Adicionar', 
    command=adicionar_item)
btn_add.grid(row=0, column=4, padx=5)

btn_lista = ctk.CTkButton(
    frame_topo,
    text='Melhor Compra',
    command=mostrar_lista_compra
)
btn_lista.grid(row=1, column=0, columnspan=2, pady=5)

btn_melhor = ctk.CTkButton(
    frame_topo,
    text=' Melhor Mercado',
    command=mostrar_melhor_mercado
)
btn_melhor.grid(row=1, column=2, columnspan=1, pady=5)

btn_voltar = ctk.CTkButton(
    frame_topo,
    text=' Comparar Cenários',
    command=comparar_cenarios
)
btn_voltar.grid(row=1, column=3, columnspan=4, pady=5)

btn_comparar = ctk.CTkButton(
    frame_topo,
    text=f' Ver Todos',
    command=atualizar_lista
)
btn_comparar.grid(row=2, column=3, columnspan=2, pady=5)

label_msg = ctk.CTkLabel(app, text='', text_color='red')
label_msg.pack()

frame_lista = ctk.CTkScrollableFrame(app)
frame_lista.pack(fill='both', expand=True, padx=10, pady=10)

# Enter adiciona
app.bind("<Return>", lambda event: adicionar_item())

# carregar dados
carregar_dados()
atualizar_lista()

app.mainloop()