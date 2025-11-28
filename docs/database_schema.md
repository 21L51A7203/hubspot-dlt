# Database Schema (PostgreSQL)

Table: deals

| Column      | Type      | Description                |
|-------------|-----------|----------------------------|
| id          | TEXT PK   | HubSpot deal ID            |
| dealname    | TEXT      | Name of the deal           |
| amount      | NUMERIC   | Deal amount                |
| dealstage   | TEXT      | Current stage              |
| createdate  | TIMESTAMP | Creation timestamp         |
