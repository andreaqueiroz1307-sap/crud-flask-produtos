from flask import Flask, jsonify, request

app = Flask(__name__)

produtos = []
proximo_id = 1


@app.route('/')
def home():
    return jsonify({'message': 'API Flask funcionando'})


@app.route('/produtos', methods=['GET'])
def listar_produtos():
    return jsonify(produtos)


@app.route('/produtos', methods=['POST'])
def criar_produto():
    global proximo_id

    dados = request.get_json()

    produto = {
        'id': proximo_id,
        'nome': dados['nome'],
        'preco': dados['preco'],
        'quantidade': dados['quantidade'],
    }

    produtos.append(produto)
    proximo_id += 1

    return jsonify(produto), 201


@app.route('/produtos/<int:produto_id>', methods=['GET'])
def buscar_produto(produto_id):
    for produto in produtos:
        if produto['id'] == produto_id:
            return jsonify(produto)

    return jsonify({'erro': 'Produto não encontrado'}), 404


@app.route('/produtos/<int:produto_id>', methods=['PUT'])
def atualizar_produto(produto_id):
    dados = request.get_json()

    for produto in produtos:
        if produto['id'] == produto_id:
            produto['nome'] = dados['nome']
            produto['preco'] = dados['preco']
            produto['quantidade'] = dados['quantidade']

            return jsonify(produto)

    return jsonify({'erro': 'Produto não encontrado'}), 404


@app.route('/produtos/<int:produto_id>', methods=['DELETE'])
def deletar_produto(produto_id):
    for produto in produtos:
        if produto['id'] == produto_id:
            produtos.remove(produto)
            return jsonify({'message': 'Produto deletado com sucesso'})

    return jsonify({'erro': 'Produto não encontrado'}), 404


if __name__ == '__main__':
    app.run(debug=True)