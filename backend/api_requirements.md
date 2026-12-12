# CodeGuard AI – Backend API Requirements

## 1. Project Overview

**Project Name:** CodeGuard AI

**Objective:** Develop an explainable machine learning framework for Just-In-Time (JIT) software defect prediction.

The backend will receive commit-related features, communicate with the Python ML service, store prediction history in MySQL, and provide prediction results to the React frontend.

## 2. Backend Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Java |
| Backend Framework | Spring Boot |
| API Development | Spring Web (REST API) |
| Database | MySQL |
| Database Integration | Spring Data JPA / Hibernate |
| Database Driver | MySQL Connector/J |
| ML Service | Python REST API |
| Frontend | React |

**Database decision:** MySQL will be used instead of PostgreSQL.

## 3. System Architecture

React Frontend → Spring Boot Backend → Python ML Service → Prediction Result

The backend will also communicate with MySQL to store and retrieve prediction history.

## 4. Required REST API Endpoints

### 4.1 Health Check

**GET** `/api/health`

Purpose:
- Check whether the backend is running.
- Verify basic API availability.

### 4.2 Create Prediction

**POST** `/api/predictions`

Purpose:
- Receive commit details and feature values.
- Forward the required features to the Python ML service.
- Receive the prediction and explanation.
- Store the result in MySQL.
- Return the prediction response to the frontend.

### 4.3 Get Prediction by ID

**GET** `/api/predictions/{id}`

Purpose:
- Retrieve a previously stored prediction using its ID.

### 4.4 Get Prediction History

**GET** `/api/predictions`

Purpose:
- Retrieve previously stored predictions.
- Support displaying prediction history in the dashboard.

## 5. Initial Prediction Request Structure

The following fields are proposed for the initial API contract.

```json
{
  "commit_id": "actual_commit_id",
  "project": "apache/groovy",
  "la": 223,
  "ld": 33,
  "nf": 7,
  "nd": 5,
  "ns": 2,
  "ent": 2.21368713,
  "ndev": 0.1428571429,
  "age": 1.8571428571,
  "nuc": 12.1428571429,
  "aexp": 104,
  "arexp": 104.0,
  "asexp": 0.0006060573
}
```

**Important:**
- The values above correspond to an actual ApacheJIT training record.
- This is an initial API structure, not a finalized ML contract.
- The final input features must be confirmed with the Data Science and ML teams.
- Do not include `buggy` in the prediction request because it is the target variable.

## 6. Prediction Response Structure

The backend should return a response with the following proposed fields:

```json
{
  "prediction_id": 1,
  "commit_id": "actual_commit_id",
  "predicted_class": "Buggy",
  "risk_score": 0.85,
  "explanation": [
    {
      "feature": "la",
      "contribution": 0.32
    },
    {
      "feature": "nf",
      "contribution": 0.21
    }
  ],
  "created_at": "2026-12-12T12:00:00"
}
```

**Note:** This is an illustrative response format. Prediction values and SHAP contributions must eventually come from the ML service, not be hard-coded as actual results.

## 7. MySQL Database Design

**Database name:** `codeguard_ai`

### Table: `prediction_history`

| Column | MySQL Data Type | Description |
|---|---|---|
| id | BIGINT AUTO_INCREMENT PRIMARY KEY | Unique prediction ID |
| commit_id | VARCHAR(255) | Commit identifier |
| project | VARCHAR(255) | Project name |
| predicted_class | VARCHAR(50) | Predicted class |
| risk_score | DOUBLE | Prediction risk score |
| explanation | JSON | Feature explanation |
| created_at | TIMESTAMP | Prediction creation time |

### Initial MySQL Database Setup

```sql
CREATE DATABASE codeguard_ai;

USE codeguard_ai;
```

The backend should connect to this database through Spring Boot configuration.

## 8. MySQL Configuration

Add the following dependency to the Maven `pom.xml` file:

```xml
<dependency>
    <groupId>com.mysql</groupId>
    <artifactId>mysql-connector-j</artifactId>
    <scope>runtime</scope>
</dependency>
```

Example `application.properties`:

```properties
spring.datasource.url=jdbc:mysql://localhost:3306/codeguard_ai
spring.datasource.username=${DB_USERNAME}
spring.datasource.password=${DB_PASSWORD}

spring.datasource.driver-class-name=com.mysql.cj.jdbc.Driver

spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
spring.jpa.properties.hibernate.dialect=org.hibernate.dialect.MySQLDialect
```

Use environment variables for database credentials. Do not commit passwords to GitHub.

## 9. Backend Development Tasks

Kripa should initially:

1. Create the Spring Boot project.
2. Add Spring Web, Spring Data JPA, and MySQL Connector/J dependencies.
3. Create and configure the MySQL database.
4. Create the prediction entity and repository.
5. Implement the REST API endpoints.
6. Validate incoming prediction requests.
7. Test database insertion and retrieval.
8. Use mock prediction responses until the Python ML service is ready.
9. Integrate the actual ML service after the ML team finalizes its API contract.

## 10. Team Integration Requirements

- **Arnab:** Dataset collection, Git mining, feature engineering, EDA, and ML-ready data.
- **Kripa:** Spring Boot backend, MySQL database, and REST APIs.
- **Arthy and Arup:** ML model training, evaluation, tuning, and SHAP explanations.
- **Saurabh and Anukrit:** React frontend and dashboard.

The final ML input and output formats must be agreed upon by the Backend and ML teams before integration.

## 11. Testing Requirements

The backend should be tested for:

- Successful database connection.
- Successful health-check response.
- Valid prediction request handling.
- Invalid or missing feature validation.
- Successful MySQL record insertion.
- Successful prediction-history retrieval.
- Correct handling of ML service errors.

Use `backend-requirements/real_commits.json` for initial API testing. These are real ApacheJIT records, not fabricated training examples.

## 12. Current Status

**Backend specification status:** Initial requirements prepared.

**Database:** MySQL.

**ML integration:** Pending final agreement on the prediction API contract.

**Prediction responses:** Mock responses can be used during initial backend development.