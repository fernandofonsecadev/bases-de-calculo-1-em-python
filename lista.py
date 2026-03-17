import math
from fractions import Fraction

def ler_numero(prompt="Digite um número (frações aceitas, ex: 3/4): "):
    while True:
        entrada = input(prompt).strip()
        try:
            return float(Fraction(entrada)) if "/" in entrada else float(entrada)
        except Exception:
            print("  Entrada inválida, tente novamente.")


def classificar_numero(valor):
    num        = float(valor)
    e_real     = True
    e_racional = (num == float(Fraction(num).limit_denominator(10**9)))
    e_inteiro  = (num == int(num))
    e_natural  = e_inteiro and num >= 0
    return {"N": e_natural, "Z": e_inteiro, "Q": e_racional, "R": e_real}


def classificar_lista(lista):
    return [{"valor": v, **classificar_numero(v)} for v in lista]


def exibir_tabela(tabela):
    col = "{:<18} {:<6} {:<6} {:<6} {:<6}"
    print(col.format("Valor", "ℕ", "ℤ", "ℚ", "ℝ"))
    print("-" * 44)
    sim_nao = lambda b: "Sim" if b else "Não"
    for r in tabela:
        print(col.format(str(r["valor"]),
                         sim_nao(r["N"]), sim_nao(r["Z"]),
                         sim_nao(r["Q"]), sim_nao(r["R"])))


def exibir_classificacao(valor, classificacao):
    print(f"\nNúmero: {valor}")
    print(f"  Pertence a ℕ? {'Sim' if classificacao['N'] else 'Não'}  (naturais: inteiros >= 0)")
    print(f"  Pertence a ℤ? {'Sim' if classificacao['Z'] else 'Não'}  (inteiros: sem parte decimal)")
    print(f"  Pertence a ℚ? {'Sim' if classificacao['Q'] else 'Não'}  (racionais: representáveis por fração)")
    print(f"  Pertence a ℝ? {'Sim' if classificacao['R'] else 'Não'}  (reais: todos os números válidos)")


def calcular_potencia(base, expoente):
    if expoente == 0:
        return 1
    elif expoente < 0:
        return 1 / (base ** abs(expoente))
    return base ** expoente


def simplifica_raiz_quadrada(n):
    coef, radicando = 1, n
    i = 2
    while i * i <= radicando:
        while radicando % (i * i) == 0:
            coef *= i
            radicando //= (i * i)
        i += 1
    return coef, radicando


def formatar_raiz(n):
    coef, rad = simplifica_raiz_quadrada(n)
    if rad == 1:
        return f"sqrt({n}) = {coef}"
    elif coef == 1:
        return f"sqrt({n}) = sqrt({rad})  (já simplificado)"
    return f"sqrt({n}) = {coef}*sqrt({rad})"


def para_notacao_cientifica(numero):
    if numero <= 0:
        raise ValueError("O número deve ser positivo.")
    expoente = math.floor(math.log10(numero))
    mantissa = numero / (10 ** expoente)
    return mantissa, expoente


def exibir_notacao_cientifica(numero):
    m, e = para_notacao_cientifica(numero)
    print(f"  {numero}  ->  {m:.4f} x 10^{e}  (Python: {numero:.4e})")


# ============================================================
# 1
# ============================================================
def exercicio_01():
    print("\n" + "="*60)
    print("EXERCÍCIO 1 – Classificação de um número")
    print("="*60)

    valor = ler_numero()
    c = classificar_numero(valor)
    exibir_classificacao(valor, c)


# ============================================================
# 2
# ============================================================
def exercicio_02():
    print("\n" + "="*60)
    print("EXERCÍCIO 2 – Tabela de classificação de lista")
    print("="*60)

    lista = [-2, -1, 0, 1, 1/2, 0.3333333333, 3.0, 3.14]
    tabela = classificar_lista(lista)
    exibir_tabela(tabela)


# ============================================================
# 3 
# ============================================================
def exercicio_03():
    print("\n" + "="*60)
    print("EXERCÍCIO 3 – Contagem de conjuntos em 10 valores")
    print("="*60)

    valores = []
    print("Digite 10 números:")
    for i in range(1, 11):
        v = ler_numero(f"  Valor {i:2d}: ")
        valores.append(v)

    tabela = classificar_lista(valores)

    contagem = {k: sum(1 for r in tabela if r[k]) for k in ("N", "Z", "Q", "R")}
    print("\nResumo:")
    print(f"  Naturais  (ℕ): {contagem['N']}")
    print(f"  Inteiros  (ℤ): {contagem['Z']}")
    print(f"  Racionais (ℚ): {contagem['Q']}")
    print(f"  Reais     (ℝ): {contagem['R']}")


# ============================================================
# 4
# ============================================================
def exercicio_04():
    print("\n" + "="*60)
    print("EXERCÍCIO 4 – Reta numérica textual")
    print("="*60)

    numeros   = [-2, 0, 0.5, 1.4142, 3]
    ordenados = sorted(numeros)

    print("\nNúmeros em ordem crescente:")
    print("  " + "  <  ".join(str(n) for n in ordenados))

    minv, maxv = ordenados[0], ordenados[-1]
    largura = 60
    linha = ["-"] * largura
    for n in ordenados:
        pos = int((n - minv) / (maxv - minv) * (largura - 1))
        linha[pos] = "o"

    print("\n" + "".join(linha))
    esq  = str(minv)
    dir_ = str(maxv)
    print(esq + " " * (largura - len(esq) - len(dir_)) + dir_)


# ============================================================
# 5
# ============================================================
def exercicio_05():
    print("\n" + "="*60)
    print("EXERCÍCIO 5 – Avaliação de afirmações")
    print("="*60)

    afirmacoes = [
        ("Todo número natural é inteiro", True,
         "N subset Z: naturais são inteiros >= 0, logo todo natural é inteiro."),
        ("Todo inteiro é natural", False,
         "Z not_subset N: inteiros negativos (ex: -1) não são naturais."),
        ("Todo racional é real", True,
         "Q subset R: todo racional pode ser representado na reta real."),
    ]

    for afirmacao, resultado, justificativa in afirmacoes:
        print(f'\nAfirmação: "{afirmacao}"')
        print(f"  Resultado:     {'Verdadeiro' if resultado else 'Falso'}")
        print(f"  Justificativa: {justificativa}")


# ============================================================
# 6 
# ============================================================
def exercicio_06():
    print("\n" + "="*60)
    print("EXERCÍCIO 6 – Cálculo de raízes")
    print("="*60)

    calculos = [
        ("sqrt(144)",    calcular_potencia(144, Fraction(1, 2))),
        ("cbrt(125)",    calcular_potencia(125, Fraction(1, 3))),
        ("4rt(16)",      calcular_potencia(16,  Fraction(1, 4))),
        ("sqrt(9/25)",   calcular_potencia(9/25, Fraction(1, 2))),
    ]
    for expressao, resultado in calculos:
        print(f"  {expressao} = {float(resultado):.6g}")


# ============================================================
# 7
# ============================================================
def exercicio_07():
    print("\n" + "="*60)
    print("EXERCÍCIO 7 – Simplificação de raiz quadrada")
    print("="*60)

    for n in [50, 72, 18, 48, 200]:
        print(" ", formatar_raiz(n))

    n = int(ler_numero("\nDigite um inteiro positivo para simplificar a raiz: "))
    print(" ", formatar_raiz(n))


# ============================================================
# 8
# ============================================================
def exercicio_08():
    print("\n" + "="*60)
    print("EXERCÍCIO 8 – Radicais como potências fracionárias")
    print("="*60)

    casos = [
        ("sqrt(7)",    7, Fraction(1, 2)),
        ("cbrt(5^2)",  5, Fraction(2, 3)),
        ("5rt(2^3)",   2, Fraction(3, 5)),
    ]
    for nome, base, frac in casos:
        valor = calcular_potencia(base, frac)
        print(f"  {nome} = {base}^({frac}) ~= {float(valor):.6g}")


# ============================================================
# 9
# ============================================================
def exercicio_09():
    print("\n" + "="*60)
    print("EXERCÍCIO 9 – Verificação: sqrt(8) * sqrt(2) = sqrt(16)")
    print("="*60)

    lado_esq = calcular_potencia(8, Fraction(1,2)) * calcular_potencia(2, Fraction(1,2))
    lado_dir = calcular_potencia(16, Fraction(1,2))

    print(f"  sqrt(8) * sqrt(2) = {float(lado_esq):.10f}")
    print(f"  sqrt(16)          = {float(lado_dir):.10f}")
    if math.isclose(float(lado_esq), float(lado_dir)):
        print("  Resultado: IGUAIS  (sqrt(8) * sqrt(2) = sqrt(8*2) = sqrt(16))")
    else:
        print("  Resultado: DIFERENTES")


# ============================================================
# 10 
# ============================================================
def exercicio_10():
    print("\n" + "="*60)
    print("EXERCÍCIO 10 – Cálculo de potências")
    print("="*60)

    calculos = [("2^8", 2, 8), ("3^4", 3, 4), ("10^5", 10, 5), ("(-2)^3", -2, 3)]
    for nome, base, exp in calculos:
        print(f"  {nome} = {calcular_potencia(base, exp)}")


# ============================================================
# 11
# ============================================================
def exercicio_11():
    print("\n" + "="*60)
    print("EXERCÍCIO 11 – Simplificação e casos especiais de potência")
    print("="*60)

    expr1 = calcular_potencia(5, 3) * calcular_potencia(5, 2) / calcular_potencia(5, 4)
    expr2 = calcular_potencia(calcular_potencia(2, 4), 3) / calcular_potencia(2, 6)
    print(f"  (5^3 * 5^2) / 5^4 = 5^(3+2-4) = 5^1 = {expr1:.0f}")
    print(f"  (2^4)^3 / 2^6     = 2^(4*3-6) = 2^6 = {expr2:.0f}")

    print("\n  Casos especiais:")
    for base, exp in [(5, 0), (2, -3), (10, -2)]:
        print(f"    {base}^{exp} = {calcular_potencia(base, exp)}")

    print("\n  Calcule sua potência:")
    base = ler_numero("    Base: ")
    exp  = int(ler_numero("    Expoente: "))
    print(f"    {base}^{exp} = {calcular_potencia(base, exp)}")


# ============================================================
# 12
# ============================================================
def exercicio_12():
    print("\n" + "="*60)
    print("EXERCÍCIO 12 – Avaliação da afirmação (-3)^2 = -9")
    print("="*60)

    resultado_real = calcular_potencia(-3, 2)
    afirmacao      = -9

    print(f"  Valor real de (-3)^2: {resultado_real}")
    print(f"  Afirmação diz:         {afirmacao}")
    if resultado_real == afirmacao:
        print("  A afirmação é: VERDADEIRA")
    else:
        print("  A afirmação é: FALSA")
        print("  Explicação: (-3)^2 = (-3) x (-3) = +9  (negativo x negativo = positivo)")


# ============================================================
# 13 
# ============================================================
def exercicio_13():
    print("\n" + "="*60)
    print("EXERCÍCIO 13 – Notação científica")
    print("="*60)

    for n in [0.00045, 3200000, 1.5, 0.001, 9870000000]:
        exibir_notacao_cientifica(n)

    n = ler_numero("\nDigite um número positivo para converter: ")
    exibir_notacao_cientifica(n)


# ============================================================
# MENU PRINCIPAL
# ============================================================
def menu():
    exercicios = {
        "1":  exercicio_01,  "2":  exercicio_02,  "3":  exercicio_03,
        "4":  exercicio_04,  "5":  exercicio_05,  "6":  exercicio_06,
        "7":  exercicio_07,  "8":  exercicio_08,  "9":  exercicio_09,
        "10": exercicio_10,  "11": exercicio_11,  "12": exercicio_12,
        "13": exercicio_13,
    }

    while True:
        print("\n" + "="*60)
        print("  LISTA DE EXERCÍCIOS – Conjuntos, Radiciação e Potenciação")
        print("="*60)
        for k in exercicios:
            print(f"  [{k:>2}]", end="  ")
        print("\n  [ 0] Sair")

        opcao = input("\n  Opção: ").strip()
        if opcao == "0":
            print("  Até logo!")
            break
        elif opcao in exercicios:
            exercicios[opcao]()
        else:
            print("  Opção inválida.")


if __name__ == "__main__":
    menu()