
from flask import Flask
import pandas as pd

app = Flask(__name__)

@app.route('/')
# def home():
#     return 'Hello, Flask!'
# def home2():
#     class Home():
#         def __init__(self, whoopers=None):
#             self.whoopers = 'cats'
#     A = Home().whoopers
#     B = A + 'there she blows'
#     return B
#     # return '\nThis is the place'


def home():
    # Create a sample DataFrame
    df = pd.DataFrame({
        'Name': ['Alice', 'Bob', 'Charlie'],
        'Age': [25, 30, 35]
    })
    # Convert to HTML and return
    return df.to_html()


if __name__ == '__main__':
    app.run(debug=True)
