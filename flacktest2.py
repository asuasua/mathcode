from flask import Flask, render_template_string
import pandas as pd
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

@app.route('/')
def home():
    # Sample DataFrame
    df = pd.DataFrame({
        'Name': ['Alice', 'Bob', 'Charlie'],
        'Age': [25, 30, 35]
    })

    # Generate line plot
    plt.figure()
    df.plot(x='Name', y='Age', kind='line', marker='o')
    plt.title('Age Line Plot')
    plt.ylabel('Age')
    plt.tight_layout()

    # Save plot to base64
    img = io.BytesIO()
    plt.savefig(img, format='png')
    img.seek(0)
    plot_url = base64.b64encode(img.getvalue()).decode('utf8')
    plt.close()

    # HTML template
    html = f"""
    <html>
    <head>
        <title>Flask App with Layout</title>
        <style>
            body {{
                text-align: center;
                font-family: Arial;
            }}
            .table-container {{
                display: inline-block;
                margin-bottom: 30px;
            }}
            .box2 {{
                width: 520px;
                height: 300px;
                margin: 20px auto;
                background-color: #f0f0f0;
                border: 1px solid #ccc;
                box-shadow: 1px 1px 5px #aaa;
                display: flex;
                justify-content: center;
                align-items: center;
            }}
            .box2 img {{
                max-width: 100%;
                max-height: 100%;
            }}
            .boxes-below {{
                display: flex;
                justify-content: center;
                margin-top: 20px;
            }}
            .box {{
                width: 200px;
                height: 100px;
                margin: 10px;
                background-color: #f0f0f0;
                display: flex;
                justify-content: center;
                align-items: center;
                border: 1px solid #ccc;
                box-shadow: 1px 1px 5px #aaa;
            }}
        </style>
    </head>
    <body>
        <h2>Sample DataFrame</h2>
        <div class="table-container">
            {df.to_html(index=False)}
        </div>

        <div class="box2">
            <img src="data:image/png;base64,{plot_url}" />
        </div>

        <div class="boxes-below">
            <div class="box">Box 1</div>
            <div class="box">Box 3</div>
        </div>
    </body>
    </html>
    """
    return render_template_string(html)

if __name__ == '__main__':
    app.run(debug=True)
