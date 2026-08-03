from flask import Flask, render_template, request, jsonify
import ast

app = Flask(__name__, template_folder="../templates")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analisar', methods=['POST'])
def analisar():
    dados = request.get_json()
    codigo_fonte = dados.get('codigo', '')

    if not codigo_fonte.strip():
        return jsonify({'erro': 'Nenhum código fornecido.'}), 400

    try:
        # Front-end do Compilador: Gera a AST a partir do texto fornecido
        arvore = ast.parse(codigo_fonte)
        ast_str = ast.dump(arvore, indent=4)
        
        return jsonify({
            'sucesso': True,
            'codigo_original': codigo_fonte,
            'ast': ast_str
        })
    except SyntaxError as e:
        return jsonify({
            'sucesso': False,
            'erro': f"Erro de Sintaxe (Linha {e.lineno}): {e.msg}"
        }), 400
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': f"Erro no processamento: {str(e)}"
        }), 500

# Necessário para execução local
if __name__ == '__main__':
    app.run(debug=True)
