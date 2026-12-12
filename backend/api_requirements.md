# CodeGuard AI – Backend API Requirements

## 1. Project Overview

CodeGuard AI is an Explainable Machine Learning Framework for Just-In-Time Software Defect Prediction.

It predicts whether a software commit is likely to introduce a defect and provides explanations for its prediction.

## 2. Backend Technology

- Java
- Spring Boot
- Spring Web
- Spring Data JPA
- Hibernate
- PostgreSQL
- REST APIs

## 3. Backend Responsibilities

1. Receive commit features from React.
2. Validate incoming data.
3. Send model input features to the Python ML service.
4. Receive the ML prediction and explanation.
5. Store prediction history in PostgreSQL.
6. Return results to React.
7. Retrieve previous prediction records.

## 4. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/predictions | Submit commit for prediction |
| GET | /api/predictions/{id} | Retrieve prediction by ID |
| GET | /api/predictions | Retrieve prediction history |
| GET | /api/health | Backend health check |

## 5. Prediction Request Schema

**POST /api/predictions**

The request contains commit metadata and model candidate features.

Fields:

- commit_id
- project
- la
- ld
- nf
- nd
- ns
- ent
- ndev
- age
- nuc
- aexp
- arexp
- asexp

Important:
- `buggy` is the training target and must not be sent as a prediction input.
- `fix` is excluded from the initial request.
- The final feature list must be confirmed by the Data Science and ML teams.

Refer to `real_commits.json` for actual ApacheJIT training records.

## 6. Prediction Response

The proposed response should contain:

- prediction_id
- commit_id
- predicted_class
- risk_score
- explanation
- created_at

The ML team must define the actual prediction and explanation format.

## 7. PostgreSQL Database

Suggested table: `prediction_history`

| Column | Type |
|---|---|
| id | BIGSERIAL PRIMARY KEY |
| commit_id | VARCHAR(255) |
| project | VARCHAR(255) |
| predicted_class | VARCHAR(50) |
| risk_score | DOUBLE PRECISION |
| explanation | JSONB |
| created_at | TIMESTAMP |

## 8. Integration Architecture

React Frontend
↓
Spring Boot Backend
↓
Python ML Prediction Service
↓
Prediction + SHAP Explanation
↓
Spring Boot Backend
↓
PostgreSQL + React Frontend

## 9. Initial Backend Tasks

1. Set up Spring Boot.
2. Configure PostgreSQL.
3. Create prediction entity and repository.
4. Develop REST endpoints.
5. Implement request validation.
6. Use mock ML responses temporarily.
7. Prepare integration with the Python ML service.

## 10. Integration Agreement

The API request and response schemas are provisional.
