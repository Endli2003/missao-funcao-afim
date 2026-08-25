import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Missão Função Afim", page_icon="🚀", layout="centered")

if "fase" not in st.session_state:
    st.session_state.fase = 0
if "pontos" not in st.session_state:
    st.session_state.pontos = 0
if "vidas" not in st.session_state:
    st.session_state.vidas = 3
if "respondido" not in st.session_state:
    st.session_state.respondido = {}

FASES = ["Início", "Aprenda", "Táxi", "Salário", "Internet", "Descubra a Função", "Boss Final", "Resultado"]

def avancar():
    st.session_state.fase += 1

def voltar_inicio():
    st.session_state.fase = 0
    st.session_state.pontos = 0
    st.session_state.vidas = 3
    st.session_state.respondido = {}

def mostrar_barra():
    progresso = st.session_state.fase / (len(FASES) - 1)
    st.progress(progresso)
    st.caption(f"❤️ Vidas: {'❤️ ' * st.session_state.vidas if st.session_state.vidas > 0 else '💀'}   |   ⭐ Pontos: {st.session_state.pontos}")

def checar_resposta(chave, correta, valor):
    if valor == correta:
        st.success("✅ Correto!")
        if chave not in st.session_state.respondido:
            st.session_state.pontos += 10
            st.session_state.respondido[chave] = True
        return True
    else:
        st.error("❌ Errado, tente calcular novamente.")
        if chave not in st.session_state.respondido:
            st.session_state.vidas -= 1
            st.session_state.respondido[chave] = True
        return False

fase = st.session_state.fase

if fase == 0:
    st.title("🚀 MISSÃO: FUNÇÃO AFIM")
    st.write("Você consegue completar todas as missões usando Python?")
    st.write("Resolva situações do dia a dia aplicando a função afim: f(x) = ax + b")
    if st.button("▶️ COMEÇAR"):
        avancar()
        st.rerun()

elif fase == 1:
    mostrar_barra()
    st.header("📘 Aprenda antes de jogar")
    st.markdown("Uma *função afim* tem a forma:")
    st.latex("f(x) = ax + b")
    st.markdown("- *a* → coeficiente angular (o quanto cresce por unidade de x)\n- *b* → coeficiente linear (valor fixo, quando x = 0)")
    st.markdown("*Exemplo:* um táxi cobra R$ 6 de bandeirada + R$ 3 por km.")
    st.latex("f(x) = 3x + 6")
    km = st.number_input("Teste você mesmo. Quilômetros:", min_value=0, value=10, key="teste_km")
    a, b = 3, 6
    resultado = a * km + b
    st.write(f"💰 Valor da corrida: R$ {resultado:.2f}")
    with st.expander("🐍 Ver código Python"):
        st.code(f"a = 3\nb = 6\nx = {km}\n\nresultado = a * x + b\nprint(resultado)  # {resultado}", language="python")
    if st.button("➡️ Ir para a Fase 1"):
        avancar()
        st.rerun()

elif fase == 2:
    mostrar_barra()
    st.header("🟢 Fase 1 — Táxi")
    st.write("Bandeirada: R$ 5,00 | Cada km: R$ 2,00")
    st.write("Qual o preço de uma corrida de *7 km*?")
    resposta = st.number_input("Sua resposta (R$):", min_value=0, step=1, key="f1")
    if st.button("CALCULAR", key="btn1"):
        checar_resposta("f1", 19, resposta)
    with st.expander("🐍 Ver código Python"):
        st.code("a = 2\nb = 5\nx = 7\n\nresultado = a * x + b\nprint(resultado)  # 19", language="python")
    if st.session_state.respondido.get("f1"):
        if st.button("➡️ Próxima fase", key="next1"):
            avancar()
            st.rerun()

elif fase == 3:
    mostrar_barra()
    st.header("🔵 Fase 2 — Salário")
    st.write("Salário fixo: R$ 1.500 | Comissão por venda: R$ 50")
    st.write("Quanto ela recebe fazendo *12 vendas*?")
    resposta = st.number_input("Sua resposta (R$):", min_value=0, step=1, key="f2")
    if st.button("CALCULAR", key="btn2"):
        checar_resposta("f2", 2100, resposta)
    with st.expander("🐍 Ver código Python"):
        st.code("a = 50\nb = 1500\nx = 12\n\nsalario = a * x + b\nprint(salario)  # 2100", language="python")
    if st.session_state.respondido.get("f2"):
        if st.button("➡️ Próxima fase", key="next2"):
            avancar()
            st.rerun()

elif fase == 4:
    mostrar_barra()
    st.header("🟣 Fase 3 — Plano de internet")
    st.write("Mensalidade: R$ 80 | Cada GB excedente: R$ 5")
    st.write("Quanto custa usando *6 GB* excedentes?")
    resposta = st.number_input("Sua resposta (R$):", min_value=0, step=1, key="f3")
    if st.button("CALCULAR", key="btn3"):
        checar_resposta("f3", 110, resposta)
    with st.expander("🐍 Ver código Python"):
        st.code("a = 5\nb = 80\nx = 6\n\nresultado = a * x + b\nprint(resultado)  # 110", language="python")
    if st.session_state.respondido.get("f3"):
        if st.button("➡️ Próxima fase", key="next3"):
            avancar()
            st.rerun()

elif fase == 5:
    mostrar_barra()
    st.header("🟠 Fase 4 — Descubra a função")
    st.write("Quando x = 0, temos y = 10. Quando x = 2, temos y = 18.")
    st.write("Qual é a função?")
    opcao = st.radio("Escolha:", [
        "A) f(x) = 4x + 10",
        "B) f(x) = 8x + 10",
        "C) f(x) = 10x + 4",
        "D) f(x) = 2x + 8"
    ], key="f4")
    if st.button("CONFIRMAR", key="btn4"):
        checar_resposta("f4", "A) f(x) = 4x + 10", opcao)
    with st.expander("🐍 Ver o raciocínio em Python"):
        st.code(
            "x1, y1 = 0, 10\nx2, y2 = 2, 18\n\na = (y2 - y1) / (x2 - x1)\nb = y1\n\nprint(f'f(x) = {a}x + {b}')  # f(x) = 4.0x + 10",
            language="python"
        )
    if st.session_state.respondido.get("f4"):
        if st.button("➡️ Ir para o Boss Final", key="next4"):
            avancar()
            st.rerun()

elif fase == 6:
    mostrar_barra()
    st.header("🏆 Boss Final — O desafio")
    st.write("Taxa fixa: R$ 12 + R$ 3 por km. Você tem R$ 60.")
    st.write("Qual a *maior distância* que você pode percorrer?")
    resposta = st.number_input("Sua resposta (km):", min_value=0, step=1, key="f5")
    if st.button("CALCULAR", key="btn5"):
        checar_resposta("f5", 16, resposta)
    with st.expander("🐍 Ver código Python"):
        st.code(
            "a = 3\nb = 12\nsaldo = 60\n\nx = (saldo - b) // a\nprint(x)  # 16",
            language="python"
        )
    if st.session_state.respondido.get("f5"):
        if st.button("🎓 Ver resultado final", key="next5"):
            avancar()
            st.rerun()

elif fase == 7:
    st.balloons()
    st.title("🎓 Missão concluída!")
    mostrar_barra()

    if st.session_state.vidas > 0:
        st.success(f"Você terminou com {st.session_state.pontos} pontos e {st.session_state.vidas} vida(s)!")
    else:
        st.warning(f"Você terminou com {st.session_state.pontos} pontos, mas perdeu todas as vidas. Tente de novo!")

    st.markdown("### Você acabou de usar uma função afim!")
    st.latex("f(x) = ax + b")
    st.write("No desafio final:")
    st.latex("f(x) = 3x + 12")
    st.markdown("- *a = 3* → valor acrescentado por quilômetro\n- *b = 12* → taxa fixa")

    a, b = 3, 12
    x_vals = list(range(0, 21))
    y_vals = [a * x + b for x in x_vals]

    fig, ax = plt.subplots()
    ax.plot(x_vals, y_vals, marker="o", color="#7c3aed")
    ax.set_xlabel("Quilômetros (x)")
    ax.set_ylabel("Preço (R$)")
    ax.set_title("f(x) = 3x + 12")
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)

    st.info("a > 0 → função crescente | b → onde a reta corta o eixo Y")

    with st.expander("🐍 Código Python completo utilizado no desafio"):
        st.code(
            "a = 3\nb = 12\nx = 16\n\nresultado = a * x + b\nprint(resultado)  # 60",
            language="python"
        )

    if st.button("🔄 Jogar novamente"):
        voltar_inicio()
        st.rerun()