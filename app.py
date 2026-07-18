import streamlit as st
import re
from collections import Counter
import string

# Configuração da página
st.set_page_config(page_title="Exercícios de NLP", page_icon="🤖", layout="centered")

st.title("🤖 Análise de Texto e NLP com Streamlit")
st.write("Selecione a atividade no menu lateral para visualizar e testar cada solução.")

# Menu lateral
atividade = st.sidebar.selectbox(
    "Escolha a Atividade",
    [
        "1. Tokenização",
        "2. Frequência de Palavras",
        "3. Detecção de Palavras Negativas",
        "4. Remoção de Stopwords",
        "5. Classificação de Sentimento Simples",
        "6. Identificação de Intenção do Chatbot",
        "7. Palavras Frequentes (Reclamação)",
        "8. Classificação de Setor (Suporte/Financeiro)",
        "9. Limpeza e Normalização",
        "10. Pipeline Completo: Tokenização + Sentimento"
    ]
)

st.header(atividade)

# Função auxiliar para tokenizar e limpar (usada em várias atividades)
def extrair_palavras(texto):
    # Converte para minúsculo e extrai apenas palavras (ignorando pontuação)
    return re.findall(r'\b[A-Za-zÀ-ÿ]+\b', texto.lower())

# --- ATIVIDADE 1 ---
if atividade == "1. Tokenização":
    st.markdown("**Problemática:** Separar automaticamente o texto em palavras individuais.")
    texto = st.text_area("Digite uma mensagem:", "Olá! Gostaria de saber mais sobre o sistema.")
    if st.button("Executar Atividade 1"):
        tokens = extrair_palavras(texto)
        st.success("Texto tokenizado com sucesso!")
        st.write(tokens)

# --- ATIVIDADE 2 ---
elif atividade == "2. Frequência de Palavras":
    st.markdown("**Problemática:** Contar a frequência das palavras para entender padrões.")
    texto = st.text_area("Digite o texto de avaliação:", "O sistema é bom. O suporte é bom. Tudo muito bom.")
    if st.button("Executar Atividade 2"):
        tokens = extrair_palavras(texto)
        frequencia = Counter(tokens)
        st.success("Frequência calculada:")
        st.write(dict(frequencia))

# --- ATIVIDADE 3 ---
elif atividade == "3. Detecção de Palavras Negativas":
    st.markdown("**Problemática:** Detectar palavras negativas (ruim, péssimo, erro) para priorizar o suporte.")
    texto = st.text_area("Digite a mensagem do cliente:", "Tive um erro péssimo no sistema de vocês.")
    if st.button("Executar Atividade 3"):
        tokens = extrair_palavras(texto)
        palavras_negativas = {"ruim", "péssimo", "pessimo", "erro"}
        encontradas = [p for p in tokens if p in palavras_negativas]
        
        if encontradas:
            st.error(f"⚠️ Atenção! Palavras negativas detectadas: {', '.join(encontradas)}")
            st.write("Status: **Alta Prioridade**")
        else:
            st.success("Nenhuma palavra negativa detectada. Status: **Normal**")

# --- ATIVIDADE 4 ---
elif atividade == "4. Remoção de Stopwords":
    st.markdown("**Problemática:** Remover palavras comuns (de, a, o, para) que não ajudam na análise.")
    texto = st.text_area("Digite o texto:", "O produto foi enviado para a minha casa de forma rápida.")
    stopwords_pt = {"de", "a", "o", "as", "os", "para", "com", "por", "um", "uma", "em", "no", "na", "do", "da", "e", "que", "é", "foi"}
    
    if st.button("Executar Atividade 4"):
        tokens = extrair_palavras(texto)
        texto_limpo = [p for p in tokens if p not in stopwords_pt]
        st.success("Texto sem Stopwords:")
        st.write(texto_limpo)

# --- ATIVIDADE 5 ---
elif atividade == "5. Classificação de Sentimento Simples":
    st.markdown("**Problemática:** Classificar comentários em positivos ou negativos com base em palavras-chave.")
    texto = st.text_area("Comentário do cliente:", "Achei o produto maravilhoso e excelente!")
    if st.button("Executar Atividade 5"):
        tokens = extrair_palavras(texto)
        positivas = {"bom", "ótimo", "excelente", "maravilhoso", "gostei", "rápido"}
        negativas = {"ruim", "péssimo", "horrível", "lento", "odiei", "erro"}
        
        score = 0
        for p in tokens:
            if p in positivas: score += 1
            if p in negativas: score -= 1
            
        if score > 0:
            st.success("Sentimento Positivo 😊")
        elif score < 0:
            st.error("Sentimento Negativo 😠")
        else:
            st.info("Sentimento Neutro 😐")

# --- ATIVIDADE 6 ---
elif atividade == "6. Identificação de Intenção do Chatbot":
    st.markdown("**Problemática:** Identificar palavras-chave (cancelar, erro, pagamento) para direcionar o cliente.")
    texto = st.text_area("Mensagem no chat:", "Quero ver como faço para alterar meu pagamento.")
    if st.button("Executar Atividade 6"):
        tokens = extrair_palavras(texto)
        if "cancelar" in tokens:
            st.warning("➡️ Direcionando para: **Setor de Retenção/Cancelamento**")
        elif "erro" in tokens:
            st.error("➡️ Direcionando para: **Suporte Técnico**")
        elif "pagamento" in tokens:
            st.success("➡️ Direcionando para: **Setor Financeiro**")
        else:
            st.info("➡️ Direcionando para: **Atendimento Geral**")

# --- ATIVIDADE 7 ---
elif atividade == "7. Palavras Frequentes (Reclamação)":
    st.markdown("**Problemática:** Saber quais palavras mais aparecem em reclamações.")
    texto = st.text_area("Texto de várias reclamações:", "O aplicativo trava. O sistema trava muito. O botão de salvar trava.")
    stopwords_pt = {"o", "a", "de", "do", "da", "que", "e", "em", "um", "uma"}
    
    if st.button("Executar Atividade 7"):
        tokens = [p for p in extrair_palavras(texto) if p not in stopwords_pt]
        frequencia = Counter(tokens)
        st.write("Top 3 palavras mais frequentes na reclamação:")
        for palavra, contagem in frequencia.most_common(3):
            st.write(f"- **{palavra}**: {contagem} vezes")

# --- ATIVIDADE 8 ---
elif atividade == "8. Classificação de Setor (Suporte/Financeiro)":
    st.markdown("**Problemática:** Classificar automaticamente entre 'suporte técnico' ou 'financeiro'.")
    texto = st.text_area("Mensagem do cliente:", "Meu boleto não chegou, preciso da fatura.")
    if st.button("Executar Atividade 8"):
        tokens = extrair_palavras(texto)
        financeiro = {"boleto", "fatura", "cartão", "pagamento", "pix", "dinheiro"}
        suporte = {"bug", "erro", "tela", "login", "senha", "sistema"}
        
        is_financeiro = any(p in financeiro for p in tokens)
        is_suporte = any(p in suporte for p in tokens)
        
        if is_financeiro and is_suporte:
            st.warning("Classificação: **Necessita triagem humana (Ambos os setores detectados)**")
        elif is_financeiro:
            st.success("Classificação: **Financeiro** 💰")
        elif is_suporte:
            st.error("Classificação: **Suporte Técnico** 🛠️")
        else:
            st.info("Classificação: **Setor Geral** 🏢")

# --- ATIVIDADE 9 ---
elif atividade == "9. Limpeza e Normalização":
    st.markdown("**Problemática:** Limpar textos removendo pontuação e deixando apenas minúsculas.")
    texto = st.text_area("Texto com pontuação e Maiúsculas:", "OLÁ!!! Tudo bem??? Eu encontrei UM ERRO no sistema; me ajudem, por favor!")
    if st.button("Executar Atividade 9"):
        texto_minusculo = texto.lower()
        texto_sem_pontuacao = texto_minusculo.translate(str.maketrans('', '', string.punctuation))
        st.write("**Texto Original:**", texto)
        st.write("**Texto Normalizado:**", texto_sem_pontuacao)

# --- ATIVIDADE 10 ---
elif atividade == "10. Pipeline Completo: Tokenização + Sentimento":
    st.markdown("**Problemática:** Entender o conteúdo de avaliações combinando tokenização e condicionais.")
    texto = st.text_area("Avaliação do Produto:", "Produto incrivel, mas a entrega foi demorada. Porém, gostei!")
    if st.button("Executar Atividade 10"):
        # 1. Normalização e Tokenização
        texto_limpo = texto.lower().translate(str.maketrans('', '', string.punctuation))
        tokens = texto_limpo.split()
        
        # 2. Sentimento Básico
        positivas = {"bom", "ótimo", "excelente", "maravilhoso", "gostei", "rápido", "incrivel"}
        negativas = {"ruim", "péssimo", "horrível", "lento", "odiei", "erro", "demorada"}
        
        sentimento_positivo = sum(1 for t in tokens if t in positivas)
        sentimento_negativo = sum(1 for t in tokens if t in negativas)
        
        st.write("**Tokens extraídos:**", tokens)
        st.write(f"**Score Positivo:** {sentimento_positivo}")
        st.write(f"**Score Negativo:** {sentimento_negativo}")
        
        if sentimento_positivo > sentimento_negativo:
            st.success("Resultado Final: Cliente **Satisfeito**!")
        elif sentimento_negativo > sentimento_positivo:
            st.error("Resultado Final: Cliente **Insatisfeito**!")
        else:
            st.info("Resultado Final: Sentimento **Misto/Neutro**.")