# main.py

from flask import Flask, render_template, request, redirect, url_for, session, flash
# ATUALIZAÇÃO: Importa a ferramenta Counter para uma validação mais robusta
from collections import Counter

from model.personagem import Personagem
from model.atributos import Atributos
from model.criador_de_personagem import CriadorDeAtributos
from model.racas import Humano, Anao, Elfo
from model.classes_personagem import Guerreiro, Ladrao, Mago

# --- Configuração da Aplicação ---
app = Flask(__name__)
app.secret_key = 'old-dragon-character-creator-key' 

# --- Instâncias e Listas Globais ---
RACAS_DISPONIVEIS = {
    "Humano": Humano(),
    "Anão": Anao(),
    "Elfo": Elfo()
}
CLASSES_DISPONIVEIS = {
    "Guerreiro": Guerreiro(),
    "Ladrão": Ladrao(),
    "Mago": Mago()
}
CRIADOR = CriadorDeAtributos()

# --- Rotas (Controller) ---

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        session['personagem_info'] = {
            'nome': request.form['nome'],
            'raca': request.form['raca'],
            'classe': request.form['classe']
        }
        metodo = request.form['metodo_atributos']
        if metodo == 'classico':
            info = session['personagem_info']
            atributos = CRIADOR.criar_estilo_classico()
            raca_obj = RACAS_DISPONIVEIS[info['raca']]
            classe_obj = CLASSES_DISPONIVEIS[info['classe']]
            personagem = Personagem(info['nome'], raca_obj, classe_obj, atributos)
            return render_template('ficha.html', personagem=personagem)
        else:
            if metodo == 'aventureiro':
                session['rolagens'] = CRIADOR.gerar_rolagens_aventureiro()
            else:
                session['rolagens'] = CRIADOR.gerar_rolagens_heroico()
            return redirect(url_for('distribuir_atributos'))
    return render_template('index.html', racas=RACAS_DISPONIVEIS.values(), classes=CLASSES_DISPONIVEIS.values())


@app.route('/distribuir', methods=['GET', 'POST'])
def distribuir_atributos():
    rolagens = session.get('rolagens')
    if not rolagens:
        return redirect(url_for('index'))

    if request.method == 'POST':
        try:
            atributos = Atributos()
            atributos.forca = int(request.form['forca'])
            atributos.destreza = int(request.form['destreza'])
            atributos.constituicao = int(request.form['constituicao'])
            atributos.inteligencia = int(request.form['inteligencia'])
            atributos.sabedoria = int(request.form['sabedoria'])
            atributos.carisma = int(request.form['carisma'])
        except (KeyError, ValueError):
            flash('Ocorreu um erro ao processar os atributos. Tente novamente.', 'error')
            return redirect(url_for('distribuir_atributos'))

        # --- VALIDAÇÃO CORRIGIDA ---
        # Converte os valores do formulário para uma lista de inteiros
        valores_form_ints = [int(v) for v in request.form.values()]

        # ATUALIZAÇÃO: Compara as duas listas usando Counter. Esta é a forma correta.
        if Counter(valores_form_ints) != Counter(rolagens):
            flash('Os atributos selecionados não correspondem aos valores rolados. Por favor, use cada valor uma única vez.', 'error')
            return redirect(url_for('distribuir_atributos'))
        
        # Se a validação passar, cria o personagem
        info = session.pop('personagem_info', None)
        session.pop('rolagens', None)
        
        raca_obj = RACAS_DISPONIVEIS[info['raca']]
        classe_obj = CLASSES_DISPONIVEIS[info['classe']]
        personagem = Personagem(info['nome'], raca_obj, classe_obj, atributos)

        return render_template('ficha.html', personagem=personagem)

    nomes_atributos = ["forca", "destreza", "constituicao", "inteligencia", "sabedoria", "carisma"]
    return render_template('distribuir_atributos.html', rolagens=rolagens, atributos_nomes=nomes_atributos)


# --- Execução da Aplicação ---
if __name__ == '__main__':
    app.run(debug=True)