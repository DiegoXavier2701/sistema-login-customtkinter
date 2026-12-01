import customtkinter as ctk


# Configuração Aparência (aceita apenas 'System', 'Dark' ou 'Light')
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# Criação das funcionalidades
def validar_login(event=None):
    usuario = campo_usuario.get().strip()
    senha = campo_senha.get()

    if not usuario or not senha:
        resultado_login.configure(text='Preencha usuário e senha!', text_color='orange')
        return

    # Verificação dos campos
    if usuario == 'sousa' and senha == '123456':
        resultado_login.configure(text='Login feito com sucesso!', text_color='green')
    else:
        resultado_login.configure(text='Login incorreto!', text_color='red')


#* Criação de Janela Principal
app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('300x330')

# Criação dos Campos

# label
label_usuario = ctk.CTkLabel(app, text='Usuário:')
label_usuario.pack(pady=10)

# entry
campo_usuario = ctk.CTkEntry(app, placeholder_text='Digite seu usuário')
campo_usuario.pack(pady=10)

# label
label_senha = ctk.CTkLabel(app, text='Senha:')
label_senha.pack(pady=10)

# entry
campo_senha = ctk.CTkEntry(app, placeholder_text='Digite sua senha', show='*')
campo_senha.pack(pady=10)

# Atalho do Enter nos campos
campo_usuario.bind('<Return>', validar_login)
campo_senha.bind('<Return>', validar_login)

# Button
botao_login = ctk.CTkButton(app, text='Login', command=validar_login)
botao_login.pack(pady=10)

# campo feedback de login
resultado_login = ctk.CTkLabel(app, text='')
resultado_login.pack(pady=10)


app.mainloop()