from flask import Flask, request, render_template
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import plotly.graph_objs as go
import io, base64

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('chart.html')

@app.route('/bar-chart', methods=['POST'])
def scatter_plot():
    activity_raw = request.form.get('activity', '').strip()
    calories_raw = request.form.get('calories', '').strip()

    if not activity_raw:
        activity_raw = 'Cycling, Running, Swimming, Walking'
    if not calories_raw:
        calories_raw = '200, 300, 350, 150'

        # list comprehension
        # syntax - newlist = [expression for item in iterable]
        activity = [b.strip() for b in activity_raw.split(',')]
        calories = [float(o.strip()) for o in calories_raw.split(',')]

        fig = go.Figure(data=[go.Scatter(x=activity, y=calories, mode='lines')])
        fig.update_layout(
            title={
                'text': 'Calories Burnt per Activity',
                'x': 0.5,
                'xanchor': 'center'
            },
            xaxis_title='Activity',
            yaxis_title='Number of calories burnt'
        )
        plotly_chart = fig.to_html(full_html=False, include_plotlyjs='cdn')

        return render_template('chart.html', title='Bar Chart', plotly_chart=plotly_chart)


@app.route('/pie-chart', methods=['POST'])
def pie_chart():
    categories_raw = request.form.get('categories', '').strip()
    expenses_raw = request.form.get('expenses', '').strip()

    if not categories_raw:
        categories_raw = 'Rent, Transport, Food, Bills, Entertainment'
    if not expenses_raw:
        expenses_raw = '2000, 200, 150, 350, 400'
    
    categories = [c.strip() for c in categories_raw.split(',')]
    expenses = [e.strip() for e in expenses_raw.split(',')]

    fig, ax = plt.subplots()
    ax.pie(expenses, labels=categories, autopct='%1.1f', startangle=90)
    ax.axis('equal')

    img_bytes = io.BytesIO()
    plt.savefig(img_bytes, format='png')
    img_bytes.seek(0)
    matplotlib_chart = f'<img src="data:image/png;base64, {base64.b64encode(img_bytes.getvalue()).decode()}" />'

    return render_template('chart.html', title='Expense Tracker', matplotlib_chart=matplotlib_chart)

if __name__ == '__main__':
    app.run(debug=True, port=3001)