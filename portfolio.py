#!/usr/bin/python3

from flask import Flask, render_template

app = Flask(__name__)

# Home page
@app.route('/')
def index():
    return render_template('index.html')

# Project pages
@app.route('/project1')
def project1():
    return render_template('project1.html')

@app.route('/project2')
def project2():
    return render_template('project2.html')

@app.route('/project3')
def project3():
    return render_template('project3.html')

@app.route('/project4')
def project4():
    return render_template('project4.html')

@app.route('/project5')
def project5():
    return render_template('project5.html')

@app.route('/project6')
def project6():
    return render_template('project6.html')

@app.route('/project7')
def project7():
    return render_template('project7.html')

@app.route('/project8')
def project8():
    return render_template('project8.html')

@app.route('/Power_Electronics')
def Power_Electronics():
    return render_template('Power_Electronics_v2.html')

@app.route('/Fiber_Optical_Communication')
def Fiber_Optical_Communication():
    return render_template('Fiber_Optical_Communication_v2.html')

@app.route('/Image_Processing')
def Image_Processing():
    return render_template('Image_Processing_v2.html')

@app.route('/masters_final_project')
def masters_final_project():
    return render_template('masters_final_project.html')

# Contact page
@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/resume')
def resume():
    return render_template('resume.html')

if __name__ == '__main__':
    app.run(debug=True, port=6791)
