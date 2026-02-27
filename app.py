from flask import Flask, request, render_template


app= Flask (__name__)


@app.route("/")
def home ():
    return render_template("inicio.html")


@app.route("/suma", methods=["GET","POST"])
def Sumar ():
    if request.method =="POST":
        if not request.form.get("numero1") or not request.form.get("numero2"):
            return f"Ingrese dos número validos"
        else:
            numero1= float(request.form.get("numero1"))
            numero2= float(request.form.get("numero2"))
            resultado=numero1+numero2
            return render_template ("suma.html", resultado=resultado)
    return render_template ("suma.html")

@app.route("/division", methods=["GET","POST"])
def Dividir ():
     if request.method == "POST":
        if not request.form.get("numero1") or not request.form.get("numero2"):
            return "Ingrese dos números válidos"
        
        try:
            numero1 = float(request.form.get("numero1"))
            numero2 = float(request.form.get("numero2"))
        except ValueError:
            return "Ingrese valores numéricos válidos"
        
        if numero2 == 0:
            return "No se puede dividir entre 0"
        
        resultado = numero1 / numero2
        return render_template("division.html", resultado=resultado)

     return render_template("division.html")





if __name__ =="__main__":
    app.run(debug=True)
