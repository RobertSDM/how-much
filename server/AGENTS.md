# HowMuch

HowMuch is a price monitoring service that receives a product, searches and scrapes marketplaces to find a price that is close enough to what you want.

This is the server module containing both API and scraper module.

## Server

The server is run on FastAPI with Pydantic, and uses sqlalchemy with alembic for database migration.

## Scraper

The scraper module is inside of the server module to easy `Celery().Task` access. The scraper module searches in marketplaces using playwright, to find a price that has good rating and is close enough to what the user want.

## Flow

The app flow is like this:
1. Receives a price monitoring request on the `\track?p=` route.
2. A `Tracker` entity is created on the database (For now this is the servers only job).
3. Scheduled scraper job will run two times on a day: at the morning and evening.
4. It will search for the product the user want and when it finds a price close enough it will create a new `CollectedPrice` and a `Product` are created with the found product information and the tracker reference.
5. The user is notified with all the prices that where found.
6. The process is resumed

## Code Style Guides

- Classes should have a short documentation explaining their behavior, functions should have a short description explaining their functionality (can be extended if needed) and variables/attributes should have a description if they have some valuable not explicit information.
- Big modifications (features, bug fix, folder structure change, etc.) should be made in a new git branch and worktree. Only one worktree should be created for all IA modifications. 
- Small modifications (variable updata, documentation updata, function or classes created should should be made on the working git branch and worktree).
- After finishing a plan implementation, you should create a brief resume to the changes, why they where made and the thought process behind it.
- For branches follow the pattern `{feat|refactor|docs|fix}/{understandable_branch_name}`.


## Testing

- Tests use the `pytest` package.
- For this project only unit tests should be created.
- Tests should be created if one of the following: test bug fix, test services, test utility functions.
- All tests are going to be organized in the folder `/tests`.
