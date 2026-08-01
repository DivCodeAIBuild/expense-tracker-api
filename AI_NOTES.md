# AI Usage Notes

## AI-assisted parts

I used ChatGPT as a learning and implementation assistant while building this project. AI was mainly used to:

- Discuss the API structure before implementation.
- Understand FastAPI concepts and request/response models.
- Review code while implementing CRUD operations.
- Resolve errors during development (JSON serialization, imports, testing, etc.).
- Improve the project documentation.

## What I implemented and verified

I implemented, tested, and verified the following myself:

- FastAPI project setup
- Expense models using Pydantic
- CRUD endpoints
- Category filtering
- Total expense calculations
- JSON file storage
- API testing using Swagger
- Basic pytest test cases

Each endpoint was manually tested using Swagger before moving to the next feature.

## Changes made after AI suggestions

Some AI suggestions required changes before they worked correctly. During development I:

- Adjusted JSON serialization to correctly store date values.
- Modified the expense saving logic to store JSON-compatible dictionaries.
- Fixed import issues while configuring pytest.
- Verified every API endpoint after making changes instead of accepting suggestions without testing.

## Suggestions I did not use

I decided not to introduce a database because the assignment explicitly allowed local JSON storage.

I also avoided adding unnecessary frameworks or advanced architecture to keep the solution simple and aligned with the assignment requirements.