from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/e')
def e():
    return render_template('ErrouSeulixo.html')

@app.route('/g')
def g():
    return render_template('GanhouSeulixo.html')

@app.route('/qh1')
def qh1():
    return render_template('QuestHTML1.html')

@app.route('/qh2')
def qh2():
    return render_template('QuestHTML2.html')

@app.route('/qh3')
def qh3():
    return render_template('QuestHTML3.html')

@app.route('/qh4')
def qh4():
    return render_template('QuestHTML4.html')

@app.route('/qh5')
def qh5():
    return render_template('QuestHTML5.html')

@app.route('/qh6')
def qh6():
    return render_template('QuestHTML6.html')

@app.route('/qh7')
def qh7():
    return render_template('QuestHTML7.html')

@app.route('/qh8')
def qh8():
    return render_template('QuestHTML8.html')

@app.route('/qh9')
def qh9():
    return render_template('QuestHTML9.html')

@app.route('/qh10')
def qh10():
    return render_template('QuestHTML10.html')

@app.route('/qh11')
def qh11():
    return render_template('QuestHTML11.html')

@app.route('/qh12')
def qh12():
    return render_template('QuestHTML12.html')

@app.route('/qh13')
def qh13():
    return render_template('QuestHTML13.html')

@app.route('/qh14')
def qh14():
    return render_template('QuestHTML14.html')

@app.route('/qh15')
def qh15():
    return render_template('QuestHTML15.html')

@app.route('/qc1')
def qc1():
    return render_template('Quiz_css.html')

@app.route('/qc2')
def qc2():
    return render_template('Quiz_css2.html')

@app.route('/qc3')
def qc3():
    return render_template('Quiz_css3.html')

@app.route('/qc4')
def qc4():
    return render_template('Quiz_css4.html')

@app.route('/qc5')
def qc5():
    return render_template('Quiz_css5.html')

@app.route('/qc6')
def qc6():
    return render_template('Quiz_css6.html')

@app.route('/qc7')
def qc7():
    return render_template('Quiz_css7.html')

@app.route('/qc8')
def qc8():
    return render_template('Quiz_css8.html')

@app.route('/qc9')
def qc9():
    return render_template('Quiz_css9.html')

@app.route('/qc10')
def qc10():
    return render_template('Quiz_css10.html')

@app.route('/qc11')
def qc11():
    return render_template('Quiz_css11.html')

@app.route('/qc12')
def qc12():
    return render_template('Quiz_css12.html')

@app.route('/qc13')
def qc13():
    return render_template('Quiz_css13.html')

@app.route('/qc14')
def qc14():
    return render_template('Quiz_css14.html')

@app.route('/qc15')
def qc15():
    return render_template('Quiz_css15.html')

if __name__ == '__main__':
    app.run(debug=True)