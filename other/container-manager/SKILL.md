---
name: container-manager
description: Inspect and control Docker or Podman containers through Personal OS — list, inspect, logs, stats, images, start/stop/restart. Use for container status or restarting a containerized service.
---

# Container manager

```sh
pc docker list --json
pc docker inspect <name> --json
pc docker logs <name> -n 200
pc docker stats --json
pc docker images --json
pc docker start|stop|restart <name>
```

Access to the Docker socket is equivalent to root on most systems; Personal OS treats
container writes as high impact. Never change user groups or socket permissions.
