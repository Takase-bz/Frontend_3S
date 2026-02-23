from flask import Flask, render_template, request, flash

app = Flask(__name__)
app.config['SECRET_KEY'] = '1234'

@app.route('/')
def home():
    return render_template("home.html")

@app.route('/calculos')
def calculos():
    return render_template("calculos.html")


@app.route('/funcionario')
def funcionarios():
    return render_template("funcionarios.html")

@app.route('/loguin')
def loguin():
    return render_template("loguin.html")

@app.route('/operacoes')
def operacoes():
    return render_template("operacoes.html")

@app.route('/somar', methods=['GET', 'POST'])
def somar():
    if request.method == 'POST':
        if request.form['form-soma_1'] and request.form['form-soma_2']:
            n1 = int(request.form['form-soma_1'])
            n2 = int(request.form['form-soma_2'])
            soma = n1 + n2
            flash('some realizada', 'alert-success')
            return render_template("operacoes.html", n1=n1, n2=n2, soma=soma)
        else:
            #passo 1 --> Emitir a mensagem e a categoria do flash
            flash( 'preencha o campo para realizar a soma', 'alert-danger')
    return render_template("operacoes.html")

@app.route('/subtrarir', methods=['GET', 'POST'])
def subtrarir():
    if request.method == 'POST':
        if request.form['form-sub_1'] and request.form['form-sub_2']:
            n1 = int(request.form['form-sub_1'])
            n2 = int(request.form['form-sub_2'])
            subtracao = n1 - n2
            flash('some realizada', 'alert-success')
            return render_template("operacoes.html", n1=n1, n2=n2, subtracao=subtracao)
        flash('preencha o campo para realizar a subtração', 'alert-danger')
    return render_template("operacoes.html")

@app.route('/multiplicar', methods=['GET', 'POST'])
def multiply():
    if request.method == 'POST':
        if request.form['form-mult_1'] and request.form['form-mult_2']:
            n1 = int(request.form['form-mult_1'])
            n2 = int(request.form['form-mult_2'])
            multiplicar = n1 * n2
            flash('some realizada', 'alert-success')
            return render_template("operacoes.html", n1=n1, n2=n2, multiplicar=multiplicar)
        else:

            flash('preencha o campo para realizar a mutiplicação', 'alert-danger')
    return render_template("operacoes.html")

@app.route('/dividir', methods=['GET', 'POST'])
def dividir():
    if request.method == 'POST':
        if request.form['form-divi_1'] and request.form['form-divi_2']:
            n1 = int(request.form['form-divi_1'])
            n2 = int(request.form['form-divi_2'])
            divisao = n1 / n2
            flash('some realizada', 'alert-success')
            return render_template("operacoes.html", n1=n1, n2=n2, divisao=divisao)
        else:
            flash('preencha o campo para realizar a divisão', 'alert-danger')
    return render_template("operacoes.html")


@app.route('/geometria')
def geometria():
    return render_template("geometria.html")
#TODO Final do código

@app.route('/triangulo', methods=['GET', 'POST'])
def  triangulo():
    if request.method == 'POST':
        if request.form['form-n1']:
            n1 = int(request.form['form-n1'])
            perimetro = n1 + n1 + n1
            area = n1 * n1 / 2
            flash('some realizada', 'alert-success')
            return render_template("geometria.html", n1=n1, perimetro=perimetro, area=area)
        else:
            flash('preencha o campo para realizar a area e perimetro do triangulo equilatero', 'alert-danger')
        return render_template("geometria.html")





@app.route('/circulo', methods=['GET', 'POST'])
def circulo():
    if request.method == 'POST':
        if request.form['form-n1']:
            n1 = int(request.form['form-n1'])
            perimetro_2 = 2 * 3.14 * n1
            area_2 = 3.14 * n1 ** 2
            flash('some realizada', 'alert-success')
            return render_template("geometria.html", n1=n1, perimetro_2=perimetro_2, area_2=area_2)
        else:
            flash('preencha o campo para realizar a area e perimetro do circulo', 'alert-danger')
        return render_template("geometria.html")






@app.route('/quadrado', methods=['GET', 'POST'])
def quadrado():
    if request.method == 'POST':
        if request.form['form-n1']:
            n1 = int(request.form['form-n1'])
            perimetro_3 = n1 * 4
            area_3 = n1 * n1
            flash('some realizada', 'alert-success')
            return render_template("geometria.html",n1=n1, perimetro_3=perimetro_3, area_3=area_3)
        else:
            flash('preencha o campo para realizar a area e perimetro do quadrado', 'alert-danger')
        return render_template("geometria.html")






@app.route('/hexagono', methods=['GET', 'POST'])
def hexagono():
    if request.method == 'POST':
        if request.form['form-n1']:
            n1 = int(request.form['form-n1'])
            perimetro_4 = n1 * 6
            area_4 = n1 * n1 /2 * 6
            flash('some realizada', 'alert-success')
            return render_template("geometria.html", n1=n1, perimetro_4=perimetro_4, area_4=area_4)
        else:
            flash('preencha o campo para realizar a area e perimetro do hexagono', 'alert-danger')
        return render_template("geometria.html")


if __name__ == '__main__':
    app.run(debug=True)
