# History Service

History Service is a Backend Service responsible for managing candidate search history in the CareerHub system. It is developed using **FastAPI** and connects to PostgreSQL to retrieve, update, and delete candidate search history and CV data. Its architecture is designed to support future expansion and the addition of new features. It can also be adapted and integrated with other systems or applications flexibly without requiring an entirely new Backend system to be developed.

# History Service Diagram

<img width="1319" height="728" alt="image" src="https://github.com/user-attachments/assets/9295ea93-42f9-4643-a1bb-c6fdf5a835d1" />

## Project Structure

```text
HistoryService/
├── .github/
├── src
    ├──Rounting.py
├── .env
```

## System Overview

This service provides three main functions:

### 1. Get Search History

Retrieves candidate search history using the User ID.

- Receives User ID through Query Parameters.
- Retrieves search history from the `SearchforPersonnel` table.
- Returns records matching the specified User ID.

### 2. Delete Search History

Deletes candidate search history and its associated CV data.

- Receives the History ID through the URL Path.
- Deletes the corresponding record from the `SearchforPersonnel` table.
- Deletes the associated CV record from the `CV` table using `Cvlink`.

### 3. Update Candidate Information

Updates candidate information and associated CV details.

- Receives the record ID and the information to be updated.
- Updates job information in the `SearchforPersonnel` table.
- Retrieves the associated CV ID through `Cvlink`.
- Updates candidate information in the `CV` table.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- Psycopg
- Psycopg Connection Pool
- Pydantic
- Uvicorn
- Python Dotenv

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Checks the API service status. |
| GET | `/History/users` | Retrieves candidate search history using User ID. |
| DELETE | `/History/Delete/{item_id}` | Deletes search history and its associated CV data. |
| PUT | `/fix/putrun/{id}` | Updates candidate information and CV data. |

## Installation

Install the required libraries using the following command:

```bash
pip install uvicorn fastapi python-dotenv "psycopg[binary,pool]"
```

## Running the Service

Run the FastAPI application using:

```bash
py RountingHistory.py
```

Once the service has started, it will be available at:

```text
http://localhost:9502
```

API documentation for testing and inspecting endpoints:

```text
http://localhost:9502/docs
```

## API Integration

This service works with API Gateway to receive requests and process candidate search history data.

### History Service Flow

```yaml
Client
  |
  v
API Gateway
  |
  v
History Service (FastAPI)
  |
  v
PostgreSQL
```

**Examples of error status codes:**

- `400 Bad Request` – User ID is missing or the CV reference is invalid.
- `404 Not Found` – Search history or CV record is not found.
- `500 Internal Server Error` – A database or server operation error occurs.

## Purpose

This service is designed to separate candidate history management from API Gateway. It is responsible for retrieving, updating, and deleting candidate search history, including associated CV data, through the defined API Endpoints.

## ER Diagram CareerHub
<img width="823" height="669" alt="image" src="https://github.com/user-attachments/assets/6156d493-d9e2-4cd0-9ebb-2572e7907c17" />



# Link Git

### CareerHub
[CareerHub](https://github.com/Lapat112/CareerHub)

### WarehouseManager
[WarehouseManager](https://github.com/Lapat112/WarehouseManager)

### Load-balancer
[Load-balancer](https://github.com/Lapat112/Load-balancer)

### API-Gateway
[API-Gateway](https://github.com/Lapat112/API-Gateway)

### ShowData
[ShowData](https://github.com/Lapat112/ShowData)

### Upload
[Upload](https://github.com/Lapat112/Upload)



# Next Version

<img width="1277" height="535" alt="image" src="https://github.com/user-attachments/assets/2af55836-1e91-4c30-943f-3994d63d4e24" />



