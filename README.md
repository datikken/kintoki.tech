Everything works end-to-end. The email (sent: 1) landed in Mailcatcher's inbox at                   
 http://localhost:1080.                                                                              
                                                                                                     
 Final structure:                                                                                    
                                                                                                     
 ```                                                                                                 
   django/                                                                                           
   ├── compose.yaml              # db (MySQL) + mailcatcher + web (Django)                           
   ├── Dockerfile                                                                                    
   ├── requirements.txt                                                                              
   ├── manage.py                                                                                     
   ├── .dockerignore                                                                                 
   ├── .env.example                                                                                  
   ├── config/                   # project: settings (env-driven), urls, asgi, wsgi                  
   └── users/                    # custom app                                                        
       ├── models.py             # custom User (AbstractUser) + phone, email_verified                
       ├── admin.py              # registered in Django admin                                        
       ├── migrations/0001_initial.py                                                                
       └── management/commands/create_superuser_if_missing.py                                        
 ```                                                                                                 
                                                                                                     
 What was added since last step:                                                                     
                                                                                                     
 - users app with a custom User model (AUTH_USER_MODEL = "users.User") — set before first migrate,   
   which is the right time to do it                                                                  
 - Superuser auto-creation via a management command, driven by DJANGO_SUPERUSER_* env vars           
   (defaults: admin / admin@example.com / admin)                                                     
 - Compose start sequence is now: migrate → create_superuser_if_missing → runserver                  
 - Generated the users migration with Django itself (inside the container), so it's exact            
                                                                                                     
 Verified live:                                                                                      
 - MySQL healthy, migrations applied cleanly                                                         
 - Created superuser 'admin'                                                                         
 - /admin/login/ returns HTTP 200                                                                    
 - Test email delivered to Mailcatcher                                                               
                                                                                                     
 The stack is currently running. Useful commands:                                                    
                                                                                                     
 ```bash                                                                                             
   docker compose logs -f web      # follow Django logs                                              
   docker compose down             # stop (keeps MySQL data)                                         
   docker compose down -v          # stop + wipe MySQL data volume                                   
 ```                                                                                                 
                                                                                                     
 Log into the admin at http://localhost:8000/admin/ with admin / admin (change the password and      
 SECRET_KEY before any real use).     