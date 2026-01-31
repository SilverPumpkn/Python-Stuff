
import requests
import uuid
Endpoint = "https://todo.pixegami.io/"
# response = requests.get(Endpoint)
# Status_code = response.status_code
# # print(Status_code)
# Message = response.json()
# print(Message)

def test_can_call_endpoint():
    response = requests.get(Endpoint)
    assert response.status_code == 200
    pass

def test_can_create_task():
    payload = new_task_payload()
    create_task_response = create_task(payload)
    assert create_task_response.status_code == 200
    data = create_task_response.json()
    print(data)

    task_id = data['task']['task_id']

    get_task_response = get_task(task_id)
    assert get_task_response.status_code == 200
    # data = create_task_response.json()
    # print(data)
    get_task_data = get_task_response.json()
    assert get_task_data['content'] == payload['content']
    assert get_task_data['user_id'] == payload['user_id']
    pass

def test_can_update_task():
    payload = new_task_payload() # create task
    create_task_response = create_task(payload)
    task_id = create_task_response.json()['task']['task_id'] #get task id

    new_payload = {
    "user_id": payload['user_id'],
    "task_id": task_id,
    "content": "updated_test_task1",
    "is_done": True
    } 

    update_task_response = update_task(new_payload)
    assert update_task_response.status_code == 200
    get_task_response = get_task(task_id)
    get_task_data = get_task_response.json()
    print(get_task_data)
    assert get_task_data['content'] == new_payload['content']
    assert get_task_data['user_id'] == new_payload['user_id']
    pass

def test_can_list_task():
    #create n tasks
    n = 3
    payload = new_task_payload()
    for _ in range(n):
        create_task_response = create_task(payload)
        assert create_task_response.status_code == 200
    user_id = payload['user_id']
    #list tasks and verify there are n tasks
    list_task_response = list_task(user_id)
    assert list_task_response.status_code == 200
    data = list_task_response.json()
    pass

def test_can_delete_task():
    #create task
    payload = new_task_payload()
    create_task_response = create_task(payload)
    assert create_task_response.status_code == 200
    task_id = create_task_response.json()['task']['task_id']

    #delete task
    delete_task_response = delete_task(task_id)
    assert delete_task_response.status_code == 200


    #get the task to check that its not found
    get_task_response = get_task(task_id)
    assert get_task_response.status_code == 404

def create_task(payload):
    return requests.put(Endpoint + "/create-task", json=payload)
    

def update_task(payload):
    return requests.put(Endpoint + "/update-task", json=payload)
    

def get_task(task_id):
    return requests.get(Endpoint + f"/get-task/{task_id}")
    

def list_task(user_id):
    return requests.get(Endpoint + f"/list-tasks/{user_id}")
    

def delete_task(task_id):
    return requests.delete(Endpoint + f"/delete-task/{task_id}")
    

def new_task_payload():
    user_id = f"test_user_{uuid.uuid4().hex}"
    content = f"test_content_{uuid.uuid4().hex}"
    return {
    "content": content,
    "user_id": user_id,
    "is_done": False
            }

# user_id_for_deleting = user_id