# This is a books store basic CRUD project

## In order to run the project use:

## Quick way to install everything. use a script that i made for you:

```
git clone https://github.com/simaon78i-sandbox/FastApi_Book_Store.git

cd FastApi_Book_Store

./runscript.ps1
```
``
YHYHYH
``

## If you are insist not using it. welcome to the long way (:

### install the project packages

```
py -m venv .venv

./.venv/Scripts/Activate.ps1

pip install -r requirements.txt
```

### Now if you dont have docker run:

```
winget install Microsoft.Wsl 

winget install docker 
```

### then start docker engine & run a MySQL db inside docker container:

```
docker desktop start

docker run --name kodkod-mysql -e MYSQL_ROOT_PASSWORD=kodkod -e MYSQL_DATABASE=school -p 3306:3306 -d
mysql:8.4
```

Start-Sleep -Seconds 2

Write-Host "MySQL is ready!"

### Lastlly you can run the server and use the UI Swagger in this link-> [UI_SWAGGER](http://127.0.0.1:8000/docs)


```
uvicorn main:app --reload
```

### Note! you can get to the link using ctrl+c but only after the server is runing in the previous command.Also the table will be created with 5 users in it.

### Author:Shimon Ifrach 

### P.S: In case of success in inserting new book i chose status code 201 because it was the better choise to say CREATED instead of saying OK
