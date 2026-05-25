# 1 - bibliotecas
import json         
import pytest       
import requests 

# classe

# 2.1 - atributos ou variaveis
store_id = 7864         
store_petId = 1809199701         
store_quantity = 1         
store_shipDate = "2026-05-25T09:53:31.652+0000"   
store_status = "approved"              
store_complete = True   

# informações em comum
url = 'https://petstore.swagger.io/v2/store/order'          
headers = { 'Content-Type': 'application/json' }  

# 2.2 - funções / métodos
def test_post_store():

# configura
    store=open('./fixtures/json/store1.json')       
    data=json.loads(store.read())   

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
    assert response_body['id'] == store_id
    assert response_body['petId'] == store_petId
    assert response_body['quantity'] == store_quantity
    assert response_body['shipDate'] == store_shipDate
    assert response_body['status'] == store_status
    assert response_body['complete'] == store_complete

def test_get_store():
    # Configura
    
    # Executa
    response = requests.get(
        url=f'{url}/{store_id}', 
        headers=headers
    )

    # Valida
    response_body = response.json()

    assert response.status_code == 200
    assert response_body['id'] == store_id
    assert response_body['petId'] == store_petId
    assert response_body['quantity'] == store_quantity
    assert response_body['shipDate'] == store_shipDate
    assert response_body['status'] == store_status
    assert response_body['complete'] == store_complete

def test_delete_store():
    # Configura
    
    # Executa
    response = requests.delete(
        url=f'{url}/{store_id}',
        headers=headers
    )

    # Valida
    response_body = response.json()

    assert response.status_code == 200
    assert response_body['code'] == 200
    assert response_body['type'] == 'unknown'
    assert response_body['message'] == str(store_id)
    
