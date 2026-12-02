from src.domain.entities.pessoa import Pessoa


class Aluno(Pessoa):
    def __init__(
        self,
        nome: str,
        serie: str,
        matricula: str = "",
        cpf: str = "",
        data_nascimento: str = "2015-01-01",
        turma_atual_id: int | None = None,
        id: int | None = None,
        tem_laudo: bool = False,
        nome_responsavel: str = "",
        parentesco: str = "",
        contato_responsavel: str = "",
        endereco: str = "",
        cartao_sus: str = "",
        descricao_laudo: str = "",
        observacoes: str = "",
    ):
        super().__init__(nome=nome, cpf=cpf)
        self.serie = serie
        self.matricula = matricula
        self.data_nascimento = data_nascimento
        self.turma_atual_id = turma_atual_id
        self.id = id
        self.tem_laudo = tem_laudo
        self.nome_responsavel = nome_responsavel
        self.parentesco = parentesco
        self.contato_responsavel = contato_responsavel
        self.endereco = endereco
        self.cartao_sus = cartao_sus
        self.descricao_laudo = descricao_laudo if tem_laudo else ""
        self.observacoes = observacoes

    @property
    def serie_atual(self) -> str:
        return self.serie

    @serie_atual.setter
    def serie_atual(self, valor: str) -> None:
        self.serie = valor

    def mostrar_dados(self, extra: str | None = None) -> str:
        detalhes = f"Aluno: {self.get_nome()} | Série: {self.serie}"

        if self.matricula:
            detalhes += f" | Matrícula: {self.matricula}"

        if extra:
            detalhes += f" | {extra}"

        return detalhes