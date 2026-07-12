# Database Design

# AI Social Media Post Manager

Version: 1.0

---

# Overview

The application uses a relational database (SQLite) to store user information and social media posts.

The database is designed to be simple, scalable, and easy to maintain.

---

# Database Tables

## Table 1: Users

Purpose:
Stores user account information.

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary Key |
| name | Text | Full Name |
| email | Text | Unique Email |
| password | Text | Hashed Password |
| created_at | DateTime | Account Creation Date |

---

## Table 2: Posts

Purpose:
Stores all social media posts created by users.

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary Key |
| user_id | Integer | Foreign Key (Users.id) |
| title | Text | Post Title |
| content | Text | Post Caption |
| hashtags | Text | Generated Hashtags |
| status | Text | Draft / Scheduled / Published |
| tone | Text | Professional / Casual / Funny etc. |
| created_at | DateTime | Creation Time |
| updated_at | DateTime | Last Updated |

---

# Relationship

One User can create many Posts.

Users (1) --------> (Many) Posts

---

# Future Tables

These tables may be added in future versions.

## Scheduled_Posts

- id
- post_id
- scheduled_date
- platform

## Analytics

- id
- post_id
- views
- likes
- comments
- shares

## AI_History

- id
- user_id
- prompt
- generated_content
- created_at

---

# Database Choice

Database:
SQLite

Reason:

- Lightweight
- Beginner Friendly
- Easy Integration with Flask
- No Server Required
- Perfect for MVP

Future Upgrade:

SQLite → PostgreSQL

---

End of Document