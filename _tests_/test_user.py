# 1 - bibliotecas
import json         
import pytest       
import requests 

from utils.utils import ler_csv   

# classe

# 2.1 - atributos ou variaveis
user_id = 28081984         
user_username = "beca2808"         
user_firstName = "Rebeca"         
user_lastName = "Assis"   
user_email = "rebecasandraassis@caporal.biz"              
user_password = "tNrqARiZam"   
user_phone = "99308-8270"
user_userStatus = 1

# informações em comum
url = 'https://petstore.swagger.io/v2/user'          
headers = { 'Content-Type': 'application/json' }  

# 2.2 - funções / métodos
def test_post_user():

# configura
    user=open('./fixtures/json/user1.json')       
    data=json.loads(user.read())   

# executa
    response = requests.post(                  
        url=url,                                
        headers=headers,                        
        data=json.dumps(data),                  
        timeout=5                               
    )              
    
# valida
    response_body = response.json()           

    assert response.status_code == 200
    assert response_body['code'] == 200
    assert response_body['type'] == 'unknown'
    assert response_body['message'] == str(user_id)

def test_get_user():
    # Configura
    
    # Executa
    response = requests.get(
        url=f'{url}/{user_username}',
        headers=headers
    )

    # Valida
    response_body = response.json()

    assert response.status_code == 200 
    assert response_body['id'] == user_id 
    assert response_body['username'] == user_username 
    assert response_body['firstName'] == user_firstName 
    assert response_body['lastName'] == user_lastName 
    assert response_body['email'] == user_email 
    assert response_body['password'] == user_password 
    assert response_body['phone'] == user_phone 
    assert response_body['userStatus'] == user_userStatus

def test_put_user():
    # Configura
    user = open('./fixtures/json/user2.json')
    data = json.loads(user.read())
    
    # Executa
    response = requests.put(
        url=f'{url}/{user_username}',
        headers=headers,
        data=json.dumps(data),
        timeout=5
    ) 

    # Valida
    response_body = response.json()

    assert response.status_code == 200
    assert response_body['code'] == 200
    assert response_body['type'] == 'unknown'
    assert response_body['message'] == str(user_id)
    
def test_get_user_updated():
    updated_phone = '99940-8080'

    response = requests.get(
        url=f'{url}/{user_username}',
        headers=headers
    )

    response_body = response.json()

    assert response.status_code == 200
    assert response_body['phone'] == updated_phone

def test_delete_user():
    # Configura

    # Executa
    response = requests.delete(
        url=f'{url}/{user_username}',
        headers=headers
    )

    # Valida
    response_body = response.json()

    assert response.status_code == 200
    assert response_body['code'] == 200
    assert response_body['type'] == 'unknown'
    assert response_body['message'] == user_username

@pytest.mark.parametrize('id,username,firstName,lastName,email,password,phone,userStatus',
                         ler_csv('./fixtures/csv/users.csv'))

def test_post_user_dinamico(id,username,firstName,lastName,email,password,phone,userStatus):
    # Configura
    user = {    
    "id": int(id),
    "username": username,
    "firstName": firstName,
    "lastName": lastName,
    "email": email,
    "password": password,
    "phone": phone,
    "userStatus": int(userStatus)
    }  

    # Executa
    response = requests.post(
        url=url,
        headers=headers,
        json=user,
        timeout=5
    )

    # Compara
    response_body = response.json()

    assert response.status_code == 200
    assert response_body['code'] == 200
    assert response_body['type'] == 'unknown'
    assert response_body['message'] == str(id)

@pytest.mark.parametrize(
    'id,username,firstName,lastName,email,password,phone,userStatus',
    ler_csv('./fixtures/csv/users.csv')
)

def test_delete_user_dinamico(id, username, firstName, lastName, email, password, phone, userStatus):

    # Executa
    response = requests.delete(
        url=f'{url}/{username}',
        headers=headers,
        timeout=5
    )

    # Compara
    response_body = response.json()

    assert response.status_code == 200
    assert response_body['code'] == 200
    assert response_body['type'] == 'unknown'
    assert response_body['message'] == username