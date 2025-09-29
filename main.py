from pyscript import display, document

def sample_function(e):
    name = document.getElementById('name').value
    age = document.getElementById('agee').value
    scampus = document.getElementById('campus').value

    profile = f'''
    Student Profile
    Name\t : {name}
    Age\t : {age}
    School\t : {scampus}\n
    '''

    display(f'{profile}', target='output')