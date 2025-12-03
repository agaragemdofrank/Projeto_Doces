import streamlit as st

# Configuração da aba do navegador
st.set_page_config(page_title="Doce Gestão", page_icon="🧁")

# Título
st.title("🧁 Calculadora da Confeiteira")
st.write("Preencha os dados abaixo para calcular o preço ideal.")

# --- DADOS DO INSUMO ---
st.header("1. Custo do Ingrediente")
col1, col2 = st.columns(2)

with col1:
    # Ex: Leite Condensado
    preco_pacote = st.number_input("Preço pago no pacote (R$)", min_value=0.0, format="%.2f")
    peso_pacote = st.number_input("Peso TOTAL do pacote (g ou ml)", min_value=0.0)

with col2:
    # Quanto usou
    peso_usado = st.number_input("Quanto usou na receita (g ou ml)", min_value=0.0)

# --- OUTROS CUSTOS ---
st.header("2. Custos Extras")
custo_embalagem = st.number_input("Custo da Embalagem/Laço/Entrega (R$)", min_value=0.0, format="%.2f")

# --- LUCRO ---
st.header("3. Seu Lucro")
margem_lucro = st.slider("Qual porcentagem de lucro você quer?", 0, 200, 50)

# --- BOTÃO DE CALCULAR ---
if st.button("💰 CALCULAR PREÇO", type="primary", use_container_width=True):
    if peso_pacote > 0:
        # Matemática
        custo_ingrediente = (preco_pacote / peso_pacote) * peso_usado
        custo_total = custo_ingrediente + custo_embalagem
        
        lucro_reais = custo_total * (margem_lucro / 100)
        preco_venda = custo_total + lucro_reais
        
        # Mostrando o resultado
        st.success("Cálculo realizado com sucesso!")
        
        # Métricas grandes para ver fácil no celular
        col_res1, col_res2, col_res3 = st.columns(3)
        col_res1.metric("Custo Total", f"R$ {custo_total:.2f}")
        col_res2.metric("Lucro", f"R$ {lucro_reais:.2f}")
        col_res3.metric("Venda por", f"R$ {preco_venda:.2f}", delta="Sugerido")
        
    else:
        st.error("Cuidado: O peso do pacote não pode ser zero.")