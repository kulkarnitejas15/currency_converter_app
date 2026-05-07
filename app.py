from flask import Flask, render_template, request

app = Flask(__name__)

conversion_rates = {
    "USD": 83.0,
    "EUR": 90.0,
    "GBP": 105.0,
    "JPY": 0.55
}

@app.route('/', methods=['GET', 'POST'])
def home():

    converted_amount = None

    if request.method == 'POST':

        amount = float(request.form['amount'])
        currency = request.form['currency']

        rate = conversion_rates[currency]

        converted_amount = round(amount * rate, 2)

    return render_template(
        'index.html',
        converted_amount=converted_amount
    )

if __name__ == '__main__':
    app.run(debug=True)