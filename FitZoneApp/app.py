from flask import Flask, render_template, redirect, url_for
from client_form import ClientForm
from client_DAO import DAOClient
from client import Client

app=Flask(__name__)

title_app = 'Fit Zone Gym'

app.config['SECRET_KEY'] = 's3cretek3y'
@app.route('/')
@app.route('/index.html')


def index():
    clients_db = DAOClient.select()
    app.logger.debug('Main page')
    
    client = Client()
    client_form = ClientForm(obj=client)

    return render_template('index.html', title = title_app, clients = clients_db, form=client_form)

@app.route('/save', methods=['POST'])
def save():
    client = Client()
    client_form = ClientForm(obj=client)
    if client_form.validate_on_submit():
        # Populate the client object with form data
        client_form.populate_obj(client)
        # Log the client data
        if not client.id: # If ID is not set, it's a new client
            app.logger.debug(f'Inserting new client: {client}')
            DAOClient.insert(client)
        else: # If ID is set, update the existing client
            app.logger.debug(f'Updating client with ID {client.id}: {client}')
            DAOClient.update(client)
        app.logger.debug('Client saved successfully')
        # Redirect to the index page
        return redirect(url_for('index'))
    
@app.route('/edit/<int:id>')
def edit(id):
    client = DAOClient.selectById(id)
    client_form = ClientForm(obj=client)
    clients_db = DAOClient.select()
    app.logger.debug(f'Editing client with ID: {id}')
    return render_template('index.html', title=title_app, clients=clients_db, form=client_form)

@app.route('/delete/<int:id>')
def delete(id):
    client = DAOClient.selectById(id)
    if client:
        app.logger.debug(f'Deleting client with ID: {id}')
        DAOClient.delete(client)
    else:
        app.logger.error(f'Client with ID {id} not found for deletion')
    return redirect(url_for('index'))

@app.route('/clear')
def clear():
    return redirect(url_for('index'))

if __name__ == '__main__':
    #DEBUG is SET to TRUE. CHANGE FOR PROD
    app.run(port=5000,debug=True)