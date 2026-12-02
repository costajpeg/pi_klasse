
import tkinter as tk
from tkinter import ttk, messagebox
from src.domain.exceptions import ValidationError
from src.domain.utils import corresponde_busca


class TelaCadastroAlunos(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg="#E6CCB6")

        self.master = master
        self.cadastrar_aluno_uc = master.cadastrar_aluno_uc
        self.listar_alunos_uc = master.listar_alunos_uc

        lbl_titulo = tk.Label(
            self,
            text="Painel de Cadastro de Alunos",
            font=("Segoe UI", 18, "bold"),
            bg="#E6CCB6"
        )
        lbl_titulo.pack(pady=15)

        container_divisao = tk.Frame(self, bg="#E6CCB6")
        container_divisao.pack(fill="both", expand=True, padx=30)

        container_divisao.columnconfigure(0, weight=1)
        container_divisao.columnconfigure(1, weight=2)
        container_divisao.rowconfigure(0, weight=1)

        # LADO ESQUERDO: FORMULÁRIO
        lado_esquerdo = tk.LabelFrame(
            container_divisao,
            text=" Novo Aluno ",
            font=("Segoe UI", 11, "bold"),
            bg="#E6CCB6",
            padx=15,
            pady=10
        )
        lado_esquerdo.grid(
            row=0, column=0, sticky="nsew", padx=(0, 15)
        )

        abas = ttk.Notebook(lado_esquerdo)
        abas.pack(fill="both", expand=True, pady=(0, 8))
        aba_pessoal = tk.Frame(abas, bg="#E6CCB6", padx=8, pady=8)
        aba_familia = tk.Frame(abas, bg="#E6CCB6", padx=8, pady=8)
        aba_saude = tk.Frame(abas, bg="#E6CCB6", padx=8, pady=8)
        abas.add(aba_pessoal, text="Pessoal")
        abas.add(aba_familia, text="Responsável")
        abas.add(aba_saude, text="Saúde")

        def campo(pai, rotulo):
            tk.Label(pai, text=rotulo, bg="#E6CCB6", font=("Segoe UI", 10)).pack(anchor="w", pady=(3, 1))
            entrada = tk.Entry(pai, font=("Segoe UI", 10))
            entrada.pack(fill="x", pady=(0, 6))
            return entrada

        tk.Label(
            aba_pessoal,
            text="Nome Completo:",
            bg="#E6CCB6",
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(5, 1))

        self.txt_nome = tk.Entry(
            aba_pessoal, font=("Segoe UI", 10)
        )
        self.txt_nome.pack(fill="x", pady=(0, 8))

        tk.Label(
            aba_pessoal,
            text="Matrícula (opcional se quiser gerar aut.):",
            bg="#E6CCB6",
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(0, 1))

        self.txt_matricula = tk.Entry(
            aba_pessoal, font=("Segoe UI", 10)
        )
        self.txt_matricula.pack(fill="x", pady=(0, 8))

        tk.Label(
            aba_pessoal,
            text="CPF (opcional se quiser gerar aut.):",
            bg="#E6CCB6",
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(0, 1))

        self.txt_cpf = tk.Entry(
            aba_pessoal, font=("Segoe UI", 10)
        )
        self.txt_cpf.pack(fill="x", pady=(0, 8))

        tk.Label(
            aba_pessoal,
            text="Data de Nasc. (DD/MM/AAAA ou AAAA-MM-DD):",
            bg="#E6CCB6",
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(0, 1))

        self.txt_nascimento = tk.Entry(
            aba_pessoal, font=("Segoe UI", 10)
        )
        self.txt_nascimento.insert(0, "15/03/2014")
        self.txt_nascimento.pack(fill="x", pady=(0, 8))

        tk.Label(
            aba_pessoal,
            text="Série Atual:",
            bg="#E6CCB6",
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(0, 1))

        self.cb_serie = ttk.Combobox(
            aba_pessoal,
            values=self.master.series_predefinidas,
            font=("Segoe UI", 10),
            state="readonly"
        )
        self.cb_serie.pack(fill="x", pady=(0, 10))
        self.cb_serie.current(0)

        self.txt_nome_responsavel = campo(aba_familia, "Nome do responsável:")
        self.txt_parentesco = campo(aba_familia, "Parentesco:")
        self.txt_contato_responsavel = campo(aba_familia, "Telefone / WhatsApp:")
        self.txt_endereco = campo(aba_familia, "Endereço completo:")
        self.txt_cartao_sus = campo(aba_saude, "Número do cartão SUS (CNS):")

        # CAMPO OPCIONAL: LAUDO
        self.var_tem_laudo = tk.BooleanVar(value=False)

        self.chk_tem_laudo = tk.Checkbutton(
            aba_saude,
            text="Aluno possui laudo?",
            command=self.alternar_laudo,
            variable=self.var_tem_laudo,
            bg="#E6CCB6",
            font=("Segoe UI", 10),
            activebackground="#E6CCB6"
        )
        self.chk_tem_laudo.pack(anchor="w", pady=(0, 10))

        self.txt_descricao_laudo = campo(aba_saude, "Qual laudo?")
        self.txt_observacoes = campo(aba_saude, "Observações adicionais:")
        self.alternar_laudo()

        btn_salvar = tk.Button(
            lado_esquerdo,
            text="Adicionar Aluno",
            command=self.adicionar_aluno,
            bg="#B06C4B",
            fg="white",
            relief=tk.FLAT,
            font=("Segoe UI", 10, "bold"),
            height=2
        )
        btn_salvar.pack(fill="x")

        # LADO DIREITO: LISTA DOS ALUNOS
        lado_direito = tk.LabelFrame(
            container_divisao,
            text=" Alunos Registrados no Banco ",
            font=("Segoe UI", 11, "bold"),
            bg="#E6CCB6",
            padx=15,
            pady=10
        )
        lado_direito.grid(
            row=0, column=1, sticky="nsew", padx=(15, 0)
        )

        frame_pesquisa = tk.Frame(
            lado_direito, bg="#E6CCB6"
        )
        frame_pesquisa.pack(fill="x", pady=(0, 6))

        tk.Label(
            frame_pesquisa,
            text="🔍 Buscar aluno:",
            font=("Segoe UI", 9, "bold"),
            bg="#E6CCB6"
        ).pack(side="left")

        self.txt_busca = tk.Entry(
            frame_pesquisa, font=("Segoe UI", 10)
        )
        self.txt_busca.pack(
            side="left", fill="x", expand=True, padx=6
        )

        self.txt_busca.bind(
            "<KeyRelease>",
            lambda e: self.atualizar_tabela_alunos()
        )

        btn_limpar_busca = tk.Button(
            frame_pesquisa,
            text="↺",
            command=self.limpar_busca,
            bg="#D2A27F",
            fg="white",
            relief=tk.FLAT,
            font=("Segoe UI", 8, "bold"),
            width=3
        )
        btn_limpar_busca.pack(side="right")

        colunas = (
            "id", "matricula", "cpf",
            "nome", "nascimento", "serie"
        )

        self.tabela = ttk.Treeview(
            lado_direito,
            columns=colunas,
            show="headings"
        )

        self.tabela.heading("id", text="ID")
        self.tabela.heading("matricula", text="Matrícula")
        self.tabela.heading("cpf", text="CPF")
        self.tabela.heading("nome", text="Nome do Aluno")
        self.tabela.heading("nascimento", text="Nascimento")
        self.tabela.heading("serie", text="Série")

        self.tabela.column(
            "id", width=45, minwidth=40, anchor="center"
        )
        self.tabela.column(
            "matricula", width=80, minwidth=70, anchor="center"
        )
        self.tabela.column(
            "cpf", width=110, minwidth=90, anchor="center"
        )
        self.tabela.column(
            "nome", width=160, minwidth=120, anchor="w"
        )
        self.tabela.column(
            "nascimento", width=95, minwidth=85, anchor="center"
        )
        self.tabela.column(
            "serie", width=80, minwidth=70, anchor="center"
        )

        scrollbar = ttk.Scrollbar(
            lado_direito,
            orient="vertical",
            command=self.tabela.yview
        )

        self.tabela.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        self.tabela.pack(fill="both", expand=True)

        # DUPLO CLIQUE PARA ABRIR O PERFIL
        self.tabela.bind(
            "<Double-1>", self.abrir_perfil_aluno
        )

        self.atualizar_tabela_alunos()

        # BOTÃO VOLTAR
        btn_voltar = tk.Button(
            self,
            text="← Voltar ao Menu Principal",
            font=("Segoe UI", 10),
            command=master.mostrar_menu,
            bg="#D2A27F",
            fg="white",
            relief=tk.FLAT,
            width=22,
            height=1
        )
        btn_voltar.pack(pady=15)

    def atualizar_tabela_alunos(self):
        for item in self.tabela.get_children():
            self.tabela.delete(item)

        termo = self.txt_busca.get().strip()
        todos_alunos = self.listar_alunos_uc.executar()

        for aluno in todos_alunos:
            if corresponde_busca(
                termo,
                aluno.get_nome(),
                aluno.matricula,
                aluno.cpf,
                aluno.serie
            ):
                self.tabela.insert(
                    "",
                    "end",
                    values=(
                        aluno.id,
                        aluno.matricula,
                        aluno.cpf,
                        aluno.get_nome(),
                        aluno.data_nascimento,
                        aluno.serie
                    )
                )

    def limpar_busca(self):
        self.txt_busca.delete(0, tk.END)
        self.atualizar_tabela_alunos()

    def alternar_laudo(self):
        self.txt_descricao_laudo.configure(state="normal")
        if not self.var_tem_laudo.get():
            self.txt_descricao_laudo.delete(0, tk.END)
            self.txt_descricao_laudo.configure(state="disabled")

    def adicionar_aluno(self):
        nome = self.txt_nome.get().strip()
        matricula = self.txt_matricula.get().strip()
        cpf = self.txt_cpf.get().strip()
        nasc = self.txt_nascimento.get().strip()
        serie = self.cb_serie.get()
        tem_laudo = self.var_tem_laudo.get()

        try:
            self.cadastrar_aluno_uc.executar(
                nome=nome,
                serie=serie,
                matricula=matricula,
                cpf=cpf,
                data_nascimento=nasc,
                tem_laudo=tem_laudo,
                nome_responsavel=self.txt_nome_responsavel.get().strip(),
                parentesco=self.txt_parentesco.get().strip(),
                contato_responsavel=self.txt_contato_responsavel.get().strip(),
                endereco=self.txt_endereco.get().strip(),
                cartao_sus=self.txt_cartao_sus.get().strip(),
                descricao_laudo=self.txt_descricao_laudo.get().strip(),
                observacoes=self.txt_observacoes.get().strip(),
            )

            self.atualizar_tabela_alunos()

            self.txt_nome.delete(0, tk.END)
            self.txt_matricula.delete(0, tk.END)
            self.txt_cpf.delete(0, tk.END)
            self.txt_nome_responsavel.delete(0, tk.END)
            self.txt_parentesco.delete(0, tk.END)
            self.txt_contato_responsavel.delete(0, tk.END)
            self.txt_endereco.delete(0, tk.END)
            self.txt_cartao_sus.delete(0, tk.END)
            self.txt_observacoes.delete(0, tk.END)
            self.var_tem_laudo.set(False)
            self.alternar_laudo()

            messagebox.showinfo(
                "Sucesso",
                "Aluno cadastrado com sucesso!"
            )

        except ValidationError as e:
            messagebox.showwarning("Aviso", str(e))

        except Exception as e:
            messagebox.showerror("Erro", str(e))

    def abrir_perfil_aluno(self, event):
        item_selecionado = self.tabela.selection()

        if not item_selecionado:
            return

        dados = self.tabela.item(
            item_selecionado[0], "values"
        )

        aluno_id = int(dados[0])
        self.master.abrir_perfil_aluno(aluno_id)
