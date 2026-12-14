write-host "================================="
write-host "Start the virtual enviroment..."
write-host "================================="
py -m venv .venv
./.venv/Scripts/Activate.ps1
write-host "OK✅"

write-host "================================="
write-host "Installing python libraries..."
write-host "================================="
pip install -r requirements.txt
write-host "OK✅"

write-host "================================="
write-host "Starts docker engine & container..."
write-host "================================="
winget install Microsoft.Wsl 
winget install docker
docker desktop start
docker run --name kodkod-mysql -e MYSQL_ROOT_PASSWORD=kodkod -e MYSQL_DATABASE=school -p 3306:3306 -d mysql:8.4
write-host "OK✅"

Start-Sleep -Seconds 25

Write-Host "MySQL is ready!"

write-host "================================="
write-host "Runing the server..."
write-host "Open Swagger UI to see the project"
write-host "click http://127.0.0.1:8000/docs"
write-host "================================="
write-host "OK✅"

uvicorn main:app --reload
