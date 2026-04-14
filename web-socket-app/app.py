import os
from flask import Flask, json, render_template, request, redirect, url_for, flash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, '..', 'templates')
DATA_FILE = os.path.join(BASE_DIR, '..', 'scrapping', 'data.json')

app = Flask(__name__, template_folder=TEMPLATE_DIR)
app.secret_key = 'admin123'  # Flash message

countryData = []
with open(DATA_FILE, 'r') as file:
    countryData = json.load(file)

def saveData():
    with open(DATA_FILE, 'w') as file:
        json.dump(countryData, file, indent=4)

def findCountryId(countryId):
    for i in countryData:
        if i["id"] == countryId:
            return i
    return None

@app.route('/')
def index():
    """Show all countries"""
    return render_template('index.html', countries=countryData)

@app.route('/add', methods=['GET', 'POST'])
def addCountry():
    """Add new country"""
    newCountryId = max([item["id"] for item in countryData], default=0) + 1
    if request.method == 'POST':
        countryId = request.form.get('id', '').strip()
        countryName = request.form.get('Country', '').strip()
        capitalCity = request.form.get('Capital', '').strip()
        population = request.form.get('Population', '')
        area = request.form.get('Area', '')
        
        # Validation
        if not countryName or not capitalCity or not population or not area:
            flash('All fields must be filled out', 'error')
            return redirect(url_for('addCountry'))
        
        # Duplicate ID check
        for i in countryData:
            if i['id'] == countryId:
                flash(f'Country with ID {countryId} already exists!', 'error')
                return redirect(url_for('addCountry'))
        
        # Create
        newData = {
            "id": newCountryId, 
            "Country": countryName,
            "Capital": capitalCity,
            "Population": population,
            "Area": area
        }
        
        countryData.append(newData)
        saveData()
        flash(f'New Country \'{countryName}\' successfully added!', 'success')
        return redirect(url_for('index'))
    
    # GET request
    return render_template('create.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def editCountry(id):
    """Edit existing country data based on ID"""
    findCountry = findCountryId(id)
    
    if not findCountry:
        flash('Country not found!', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        # Get new data from form
        countryName = request.form.get('Country', '').strip()
        capitalCity = request.form.get('Capital', '').strip()
        population = request.form.get('Population', '').strip()
        area = request.form.get('Area', '').strip()
        
        # Validation
        if not countryName or not capitalCity or not population or not area:
            flash('All fields must be filled out', 'error')
            return redirect(url_for('edit', id=id))
        
        # Duplicate ID check (excluding current record)
        for i in countryData:
            if i['id'] == id and i['id'] != id:
                flash(f'Country with id {id} already exists!', 'error')
                return redirect(url_for('edit', id=id))
        
        # Update data
        findCountry['Country'] = countryName
        findCountry['Capital'] = capitalCity
        findCountry['Population'] = population
        findCountry['Area'] = area
        saveData()

        flash(f'Country \'{countryName}\' successfully updated!', 'success')
        return redirect(url_for('index'))
    
    # GET request
    return render_template('edit.html', country=findCountry)


@app.route('/delete/<int:id>')
def deleteCountry(id):
    """Delete country data based on ID"""
    findCountry = findCountryId(id)
    
    if findCountry:
        countryName = findCountry['Country']
        countryData.remove(findCountry)
        saveData()
        flash(f'Country \'{countryName}\' deleted!', 'success')
    else:
        flash('Country data not found!', 'error')
    
    return redirect(url_for('index'))

@app.route('/search')
def searchCountries():
    """Search for countries based on keyword in name or ID"""
    keyword = request.args.get('q', '').strip()
    
    if not keyword:
        return redirect(url_for('index'))
    
    results = []
    for i in countryData:
        if keyword.lower() in i['Country'].lower() or keyword in str(i['id']):
            results.append(i)
    
    return render_template('index.html', countries=results, search_keyword=keyword)

if __name__ == '__main__':
    print("=" * 50)
    print("Testingt CRUD with web-socket")
    print("=" * 50)
    print(f"Server: http://localhost:5000")
    print(f"Total Data: {len(countryData)} countries")
    print("=" * 50)
    app.run(debug=True, host='localhost', port=5000)