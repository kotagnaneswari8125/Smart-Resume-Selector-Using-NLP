# # from flask import Flask, render_template, request, redirect, url_for
# # import os
# # from werkzeug.utils import secure_filename
# # from model import rank_resumes, load_job_description

# # app = Flask(__name__)
# # app.config['UPLOAD_FOLDER'] = 'resumes'

# # @app.route('/')
# # def index():
# #     return render_template('index.html')

# # @app.route('/upload', methods=['GET', 'POST'])
# # def upload():
# #     if request.method == 'POST':
# #         if 'file' not in request.files:
# #             return redirect(request.url)
# #         file = request.files['file']
# #         if file.filename == '':
# #             return redirect(request.url)
# #         if file:
# #             filename = secure_filename(file.filename)
# #             file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
# #             return redirect(url_for('results'))
# #     return render_template('upload.html')

# # @app.route('/job_description', methods=['GET', 'POST'])
# # def job_description():
# #     if request.method == 'POST':
# #         job_desc = request.form['job_description']
# #         with open('job_description.txt', 'w') as f:
# #             f.write(job_desc)
# #         return redirect(url_for('upload'))
# #     return render_template('job_description.html')

# # @app.route('/results')
# # def results():
# #     job_description = load_job_description()
# #     ranked_resumes = rank_resumes(job_description)
# #     return render_template('results.html', resumes=ranked_resumes)

# # if __name__ == '__main__':
# #     app.run(debug=True)


# # // updated code 

# from flask import Flask, render_template, request, redirect, url_for
# import os
# from werkzeug.utils import secure_filename
# from model import rank_resumes, load_job_description

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = 'resumes'
# app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'docx', 'txt'}

# def allowed_file(filename):
#     return '.' in filename and \
#            filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/upload', methods=['GET', 'POST'])
# def upload():
#     if request.method == 'POST':
#         if 'file' not in request.files:
#             return redirect(request.url)
#         file = request.files['file']
#         if file.filename == '':
#             return redirect(request.url)
#         if file and allowed_file(file.filename):
#             filename = secure_filename(file.filename)
#             file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
#             return redirect(url_for('results'))
#     return render_template('upload.html')

# @app.route('/job_description', methods=['GET', 'POST'])
# def job_description():
#     if request.method == 'POST':
#         job_desc = request.form['job_description']
#         with open('job_description.txt', 'w', encoding='utf-8') as f:
#             f.write(job_desc)
#         return redirect(url_for('upload'))
#     return render_template('job_description.html')

# @app.route('/results')
# def results():
#     job_description = load_job_description()
#     ranked_resumes = rank_resumes(job_description)
#     if not ranked_resumes:
#         print("No ranked resumes to display.")
#     return render_template('results.html', resumes=ranked_resumes)

# if __name__ == '__main__':
#     app.run(debug=True)


from flask import Flask, render_template, request, redirect, url_for
import os
from werkzeug.utils import secure_filename
from model import rank_resumes, load_job_description

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'resumes'
app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'docx', 'txt'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            return redirect(url_for('results'))
    return render_template('upload.html')

@app.route('/job_description', methods=['GET', 'POST'])
def job_description():
    if request.method == 'POST':
        job_desc = request.form['job_description']
        with open('job_description.txt', 'w', encoding='utf-8') as f:
            f.write(job_desc)
        return redirect(url_for('upload'))
    return render_template('job_description.html')

@app.route('/results')
def results():
    job_description = load_job_description()
    ranked_resumes = rank_resumes(job_description)
    if not ranked_resumes:
        print("No ranked resumes to display.")
    return render_template('results.html', resumes=ranked_resumes, enumerate=enumerate)

if __name__ == '__main__':
    app.run(debug=True)
