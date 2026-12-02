
import tkinter as tk
from tkinter import ttk, messagebox
from decimal import Decimal, InvalidOperation


class TelaPerfilAluno(tk.Frame):
    def __init__(self, master, aluno):
        super().__init__(master, bg="#E6CCB6")

        self.master = master
        self.aluno = aluno

        titulo = tk.Label(
            self,
            text="Perfil do Aluno",
            font=("Segoe UI", 22, "bold"),
            bg="#E6CCB6",
            fg="#49372D"
        )
        titulo.pack(pady=10)

        abas = ttk.Notebook(self)
        abas.pack(fill="both", expand=True, padx=25, pady=5)
        pessoal = tk.Frame(abas, bg="#E6CCB6")
        boletim = tk.Frame(abas, bg="#E6CCB6")
        abas.add(pessoal, text="Dados cadastrais")
        abas.add(boletim, text="Notas e desempenho")
        quadro = tk.LabelFrame(
            pessoal,
            text=" Dados Cadastrais ",
            font=("Segoe UI", 12, "bold"),
            bg="#E6CCB6",
            padx=30,
            pady=10
        )
        quadro.pack(fill="x", padx=60, pady=5)

        dados = [
            ("Nome:", aluno.get_nome()),
            ("Matrícula:", aluno.matricula or "Não informada"),
            ("CPF:", aluno.cpf or "Não informado"),
            ("Data de nascimento:", aluno.data_nascimento),
            ("Série:", aluno.serie),
            ("ID:", str(aluno.id)),
            ("Responsável:", aluno.nome_responsavel or "Não informado"),
            ("Parentesco:", aluno.parentesco or "Não informado"),
            ("Contato:", aluno.contato_responsavel or "Não informado"),
            ("Endereço:", aluno.endereco or "Não informado"),
            ("Cartão SUS:", aluno.cartao_sus or "Não informado"),
            (
                "Possui laudo:",
                "Sim" if aluno.tem_laudo else "Não"
            ),
            ("Descrição do laudo:", aluno.descricao_laudo or "Não informado" if aluno.tem_laudo else "Não se aplica"),
            ("Observações:", aluno.observacoes or "Não informado"),
        ]

        for rotulo, valor in dados:
            linha = tk.Frame(quadro, bg="#E6CCB6")
            linha.pack(fill="x", pady=2)

            tk.Label(
                linha,
                text=rotulo,
                font=("Segoe UI", 11, "bold"),
                bg="#E6CCB6",
                fg="#49372D",
                width=22,
                anchor="w"
            ).pack(side="left")

            tk.Label(
                linha,
                text=valor,
                wraplength=650,
                justify="left",
                font=("Segoe UI", 11),
                bg="#E6CCB6",
                fg="#49372D"
            ).pack(side="left")

        self.criar_boletim(boletim)

        btn_voltar = tk.Button(
            self,
            text="← Voltar para Alunos",
            command=lambda: master.mudar_tela(
                "Cadastro de Alunos"
            ),
            bg="#B06C4B",
            fg="white",
            relief=tk.FLAT,
            font=("Segoe UI", 10, "bold"),
            width=22,
            height=2
        )
        btn_voltar.pack(pady=10)

    def criar_boletim(self, painel):
        if not hasattr(self.master, "notas_demo"):
            self.master.notas_demo = {}
        self.chave_notas = (self.aluno.id, self.aluno.serie)
        salvas = self.master.notas_demo.get(self.chave_notas, {})
        materias = list(salvas) or ["Português", "Matemática", "História", "Geografia", "Ciências", "Arte", "Educação Física"]
        if not salvas and self.aluno.serie in ["6º Ano", "7º Ano", "8º Ano", "9º Ano"]:
            materias.append("Inglês")
        self.linhas_notas = {}
        tk.Label(painel, text="Boletim escolar • " + self.aluno.serie, bg="#E6CCB6", font=("Segoe UI", 16, "bold")).pack(pady=8)
        tk.Label(painel, text="Notas de 0 a 100 | Média mínima: 60 | Campos vazios: não lançados", bg="#E6CCB6").pack()
        area = tk.Frame(painel, bg="#E6CCB6")
        area.pack(fill="both", expand=True, padx=12, pady=8)
        canvas = tk.Canvas(area, bg="#E6CCB6", highlightthickness=0)
        barra = ttk.Scrollbar(area, orient="vertical", command=canvas.yview)
        barra.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        canvas.configure(yscrollcommand=barra.set)
        tabela = tk.Frame(canvas, bg="#E6CCB6")
        janela = canvas.create_window((0, 0), window=tabela, anchor="nw")
        tabela.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(janela, width=e.width))
        tabela.columnconfigure(0, weight=1)
        for c, texto in enumerate(["Matéria", "1º trim.", "2º trim.", "3º trim.", "Média", "Situação"]):
            tk.Label(tabela, text=texto, bg="#D2A27F", font=("Segoe UI", 10, "bold"), padx=8, pady=6).grid(row=0, column=c, sticky="ew")
        def adicionar_linha(materia):
            r = len(self.linhas_notas) + 1
            tk.Label(tabela, text=materia, bg="#E6CCB6", anchor="w").grid(row=r, column=0, sticky="ew", padx=5, pady=5)
            variaveis = []
            for c, valor in enumerate(salvas.get(materia, ["", "", ""]), 1):
                v = tk.StringVar(value=valor)
                ttk.Entry(tabela, textvariable=v, width=9, justify="center").grid(row=r, column=c, padx=5, pady=5)
                variaveis.append(v)
            media = tk.Label(tabela, text="—", bg="#E6CCB6", width=8)
            media.grid(row=r, column=4)
            situacao = tk.Label(tabela, bg="#E6CCB6", width=16)
            situacao.grid(row=r, column=5)
            self.linhas_notas[materia] = (variaveis, media, situacao)
            for v in variaveis:
                v.trace_add("write", lambda *_: self.atualizar_media(materia))
            self.atualizar_media(materia)
        for materia in materias:
            adicionar_linha(materia)
        controles = tk.Frame(painel, bg="#E6CCB6")
        controles.pack(fill="x", padx=12, pady=5)
        nova = ttk.Entry(controles, width=24)
        nova.pack(side="left")
        def incluir():
            nome = nova.get().strip()
            if nome and nome.casefold() not in [m.casefold() for m in self.linhas_notas]:
                adicionar_linha(nome)
                nova.delete(0, tk.END)
        ttk.Button(controles, text="Adicionar matéria", command=incluir).pack(side="left", padx=6)
        tk.Button(controles, text="Salvar notas", command=self.salvar_notas, bg="#B06C4B", fg="white", relief=tk.FLAT, padx=15, pady=5).pack(side="right")

    @staticmethod
    def ler_nota(valor):
        if not valor.strip():
            return None
        n = Decimal(valor.strip().replace(",", "."))
        if not n.is_finite() or not 0 <= n <= 100:
            raise ValueError("Nota fora do intervalo")
        return n

    def atualizar_media(self, materia):
        vs, media, situacao = self.linhas_notas[materia]
        try:
            ns = [self.ler_nota(v.get()) for v in vs]
            if None in ns:
                media.config(text="—")
                situacao.config(text="Em andamento", fg="#49372D")
            else:
                m = sum(ns) / 3
                media.config(text=f"{m:.2f}".replace(".", ","))
                situacao.config(text="Aprovado" if m >= 60 else "Abaixo da média", fg="#24633B" if m >= 60 else "#A12C2C")
        except (ValueError, InvalidOperation):
            media.config(text="—")
            situacao.config(text="Nota inválida", fg="#A12C2C")

    def salvar_notas(self):
        dados = {}
        for materia, (vs, _, _) in self.linhas_notas.items():
            try:
                for v in vs:
                    self.ler_nota(v.get())
            except (ValueError, InvalidOperation):
                messagebox.showwarning("Notas inválidas", f"Confira as notas de {materia}. Use valores de 0 a 100.")
                return
            dados[materia] = [v.get().strip() for v in vs]
        self.master.notas_demo[self.chave_notas] = dados
        messagebox.showinfo("Boletim", "Notas salvas nesta sessão de demonstração.")
