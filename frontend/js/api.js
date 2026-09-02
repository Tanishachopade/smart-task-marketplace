const API_URL = "https://smart-task-marketplace-api.onrender.com";


async function getTasks() {

    const response = await fetch(
        `${API_URL}/tasks`
    );

    return await response.json();
}


async function createTask(title) {

    const response = await fetch(
        `${API_URL}/tasks`,
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                title: title
            })
        }
    );

    return await response.json();
}


async function getWorkers() {

    const response = await fetch(
        `${API_URL}/workers`
    );

    return await response.json();
}


async function createWorker(worker) {

    const response = await fetch(
        `${API_URL}/workers`,
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(worker)
        }
    );

    return await response.json();
}


async function getRecommendations(taskId) {

    const response = await fetch(
        `${API_URL}/recommend/${taskId}`
    );

    return await response.json();
}


async function assignTask(taskId, workerId) {

    const response = await fetch(
        `${API_URL}/assign/${taskId}/${workerId}`,
        {
            method: "POST"
        }
    );

    return await response.json();
}


async function completeTask(taskId) {

    const response = await fetch(
        `${API_URL}/complete/${taskId}`,
        {
            method: "POST"
        }
    );

    return await response.json();
}
