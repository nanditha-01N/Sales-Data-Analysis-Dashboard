from flask import Flask, render_template, request
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    df = pd.read_csv(filepath)
    df['Profit'] = df['Sales'] - df['Cost']

    total_sales = df['Sales'].sum()
    total_profit = df['Profit'].sum()

    # Product-wise Sales Chart
    plt.figure()
    df.groupby('Product')['Sales'].sum().plot(kind='bar')
    plt.title('Product-wise Sales')
    plt.ylabel('Sales')
    plt.tight_layout()
    plt.savefig('static/product_sales.png')
    plt.close()

    # Profit Trend Chart
    plt.figure()
    df['Profit'].plot(kind='line')
    plt.title('Profit Trend')
    plt.ylabel('Profit')
    plt.tight_layout()
    plt.savefig('static/profit_trend.png')
    plt.close()

    table = df.to_html(index=False)

    return render_template(
        'result.html',
        total_sales=total_sales,
        total_profit=total_profit,
        table=table
    )

if __name__ == '__main__':
    os.makedirs('uploads', exist_ok=True)
    os.makedirs('static', exist_ok=True)   # ✅ ADD THIS LINE
    app.run(debug=True)

