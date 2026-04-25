import os

class Config:
    SECRET_KEY = 'super-secret-blog-key-2024-aishw-change-this'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///blog.db'  # ← CHANGED: No 'instance/'
    SQLALCHEMY_TRACK_MODIFICATIONS = False