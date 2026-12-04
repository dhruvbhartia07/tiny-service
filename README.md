# Tiny HTTP service

With Docker running and Docker Compose installed, run these commands from the repo:

| Task | Windows PowerShell | macOS and Unix |
| --- | --- | --- |
| Build and start, then wait for the health check | `./dev.ps1 start` | `sh dev.sh start` |
| Check service status | `./dev.ps1 status` | `sh dev.sh status` |
| Stop the service | `./dev.ps1 stop` | `sh dev.sh stop` |

Open [Hello](http://127.0.0.1:8080/hello) or [Health](http://127.0.0.1:8080/health) in your browser.
