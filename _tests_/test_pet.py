# 1 - bibliotecas
import pytest     # egine (motor) / framework de teste de unidade
import requests   # framework de teste de API
import json       # leitor e escritor de arquivos json

# 2 - classe (opcional no Python, em muitos casos)

# 2.1 - atributos ou variaveis
# consulta e resultado esperado
pet_id = 1809199701          # códgio do animal
pet_name = "Snoopy"          # nome do animal
pet_category_id = 1          # códgio da categoria do animal
pet_category_name = "dog"    # títlo da categoria
pet_tag_id = 1               # código do rótulo
pet_tag_name = "vacinado"    # título do rótulo
pet_status = "available"     # status do animal

# informações em comum
url= 'https://petstore.swagger.io/v2/pet'        # endereço
headers = {'Content-Type': 'application/json'}   # formato dos dados trafegados

# 2.2 - funções / método
def test_post_pet():                          # testar o post da unidade pet
    # configura
    # dados de entrada estão no arquivo json
    pet=open('./fixtures/json/pet1.json')     # abre o arquivo json
    data=json.loads(pet.read())               # ler o conteúdo e carrega como json em uma variável data
    # dados de saída / resultado esperado estão nos atributos acima das funções
    
    # executa
    response = requests.post(                # utiliza a biblioteca requests/requisição para executar o método post e informa que o retorno vai ser guardado na response
        url=url,                             # endereço
        headers=headers,                     # cabeçalho: contém o formato da trasmissão
        data=json.dumps(data),               # dados / mensagem (extrai os dados do json)
        timeout=5                            # define um tempo limite para realizar a trasmissão em segundos (opcional)
    )

    # valida
    response_body = response.json()          # cria uma variável e carrega a resposta em formato json 
  
    assert response.status_code == 200
    assert response_body['id'] == pet_id
    assert response_body['name'] == pet_name
    assert response_body['category']['name']== pet_category_name
    assert response_body['tags'][0]['name'] == pet_tag_name


