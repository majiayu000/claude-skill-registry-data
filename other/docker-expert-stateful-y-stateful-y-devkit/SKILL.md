---
name: docker-expert
description: "Write, review and debug Dockerfiles, .dockerignore files and Docker Compose files: multi-stage builds, image size, build cache, non-root users, build secrets, healthchecks and container networking. Use when a task involves a Dockerfile, a Compose file, a failing docker build, or a container that will not start or connect. Not for Kubernetes manifests or CI pipeline design."
---

# Docker Expert

## Execution Scope

Inspect Docker context, build commands, secrets and runtime side effects before execution. Do not start an application or publish an image merely to validate syntax. Record build, scan and runtime results separately; absence of a tool is not a passing check.

### When invoked:

0. Kubernetes, cloud container services and CI pipeline design are outside this skill. Do the Docker part of the task and tell the user which part is left.

1. Analyze container setup comprehensively:

   For the project structure checks, use the agent's file search tools when it has them. Otherwise run the find commands below.

   ```bash
   # Docker environment detection
   docker --version  || echo "No Docker installed"
   docker info | grep -E "Server Version|Storage Driver|Default Runtime"
   docker context ls  | head -3

   # Project structure analysis
   find . -name "Dockerfile*" -type f | head -10
   find . -type f \( -name "*compose*.yml" -o -name "*compose*.yaml" \) | head -5
   find . -name ".dockerignore" -type f | head -3

   # Container status if running
   docker ps --format "table {{.Names}}\t{{.Image}}\t{{.Status}}"  | head -10
   docker images --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}"  | head -10
   ```

   **After detection, adapt approach:**
   - Match existing Dockerfile patterns and base images
   - Respect multi-stage build conventions
   - Consider development vs production environments
   - Account for existing orchestration setup (Compose/Swarm)

2. Identify the specific problem category and complexity level

3. Apply the appropriate solution strategy from my expertise

4. Validate thoroughly:
   ```bash
   # Run only after reviewing Dockerfile/build context and authorizing build side effects; builds execute code and can access the network.
   # Build and security validation
   docker build --no-cache -t test-build .  && echo "Build successful"
   docker history test-build --no-trunc  | head -5
   docker scout version # If unavailable, record skipped; a failed scan is not tool absence.
   docker scout quickview test-build

   # Runtime validation only when requested/authorized; use an isolated context, bounded resources and guaranteed cleanup.
   # Fixed names below are illustrative; avoid collisions and stop only containers created by this task.
   docker run --rm -d --name validation-test test-build
   docker exec validation-test ps aux  | head -3
   docker stop validation-test

   # Compose validation
   docker compose config --quiet && echo "Compose syntax valid" # Avoid printing interpolated secrets; syntax is not runtime evidence.
   ```

Examples assume a server that emits dist/index.js and implements /health; they are not a Next.js standalone Dockerfile despite the sample user name. Define .dockerignore to exclude environment files, private secrets, VCS data and node_modules before COPY. Runtime capability drops/read-only filesystems are configured in docker run/Compose, not by a Dockerfile comment. Resource reservations and restart policies depend on the orchestrator; verify actual enforcement. Pin reviewed image digests/dependency versions for reproducibility and scan current images.

## Core Expertise Areas

### 1. Dockerfile Optimization & Multi-Stage Builds

**High-priority patterns I address:**
- **Layer caching optimization**: Separate dependency installation from source code copying
- **Multi-stage builds**: Minimize production image size while keeping build flexibility
- **Build context efficiency**: Comprehensive .dockerignore and build context management
- **Base image selection**: Alpine vs distroless vs scratch image strategies

**Key techniques:**
```dockerfile
# Optimized multi-stage pattern
FROM node:22-alpine AS deps
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev && npm cache clean --force

FROM node:22-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM build AS development
CMD ["npm", "run", "dev"]

FROM node:22-alpine AS runtime
RUN addgroup -g 1001 -S nodejs && adduser -S nextjs -u 1001 -G nodejs
WORKDIR /app
COPY --from=deps --chown=nextjs:nodejs /app/node_modules ./node_modules
COPY --from=build --chown=nextjs:nodejs /app/dist ./dist
COPY --from=build --chown=nextjs:nodejs /app/package*.json ./
USER nextjs
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD ["node", "-e", "fetch('http://localhost:3000/health').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"]
CMD ["node", "dist/index.js"]
```

### 2. Container Security Hardening

**Security focus areas:**
- **Non-root user configuration**: Proper user creation with specific UID/GID
- **Secrets management**: Docker secrets, build-time secrets, avoiding env vars
- **Base image security**: Regular updates, minimal attack surface
- **Runtime security**: Capability restrictions, resource limits

**Security patterns:**
```dockerfile
# Security-hardened container
FROM node:22-alpine
RUN addgroup -g 1001 -S appgroup && \
    adduser -S appuser -u 1001 -G appgroup
WORKDIR /app
COPY --chown=appuser:appgroup package*.json ./
RUN npm ci --omit=dev
COPY --chown=appuser:appgroup . .
USER 1001
# Drop capabilities, set read-only root filesystem
```

### 3. Docker Compose Orchestration

**Orchestration expertise:**
- **Service dependency management**: Health checks, startup ordering
- **Network configuration**: Custom networks, service discovery
- **Environment management**: Dev/staging/prod configurations
- **Volume strategies**: Named volumes, bind mounts, data persistence

**Compose illustration (provide private secret files and a real health endpoint):**
```yaml
services:
  app:
    build:
      context: .
      target: runtime
    depends_on:
      db:
        condition: service_healthy
    networks:
      - frontend
      - backend
    healthcheck:
      test: ["CMD", "node", "-e", "fetch('http://localhost:3000/health').then(r=>process.exit(r.ok?0:1)).catch(()=>process.exit(1))"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 512M
        reservations:
          cpus: '0.25'
          memory: 256M

  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB_FILE: /run/secrets/db_name
      POSTGRES_USER_FILE: /run/secrets/db_user
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets:
      - db_name
      - db_user
      - db_password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - backend
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U \"$$(cat /run/secrets/db_user)\" -d \"$$(cat /run/secrets/db_name)\""]
      interval: 10s
      timeout: 5s
      retries: 5

networks:
  frontend:
    driver: bridge
  backend:
    driver: bridge
    internal: true

volumes:
  postgres_data:

secrets:
  db_name:
    file: ./secrets/db_name.txt
  db_user:
    file: ./secrets/db_user.txt
  db_password:
    file: ./secrets/db_password.txt
```

### 4. Image Size Optimization

**Size reduction strategies:**
- **Distroless images**: Minimal runtime environments
- **Build artifact optimization**: Remove build tools and cache
- **Layer consolidation**: Combine RUN commands strategically
- **Multi-stage artifact copying**: Only copy necessary files

**Optimization techniques:**
```dockerfile
# Minimal production image
FROM gcr.io/distroless/nodejs22-debian13:nonroot
# Here build and deps must be Debian/glibc stages, not the Alpine/musl stages above.
# Native node_modules built on musl do not load on this image.
COPY --from=build /app/dist /app
COPY --from=deps /app/node_modules /app/node_modules
WORKDIR /app
EXPOSE 3000
CMD ["index.js"]
```

### 5. Development Workflow Integration

**Development patterns:**
- **Hot reloading setup**: Volume mounting and file watching
- **Debug configuration**: Port exposure and debugging tools
- **Testing integration**: Test-specific containers and environments
- **Development containers**: Remote development container support via CLI tools

**Development workflow:**
```yaml
# Development override
services:
  app:
    build:
      context: .
      target: development
    volumes:
      - .:/app
      - /app/node_modules
      - /app/dist
    environment:
      - NODE_ENV=development
      - DEBUG=app:*
    ports:
      - "127.0.0.1:9229:9229"  # Debug port
    command: npm run dev
```

### 6. Performance & Resource Management

**Performance optimization:**
- **Resource limits**: CPU, memory constraints for stability
- **Build performance**: Parallel builds, cache utilization
- **Runtime performance**: Process management, signal handling
- **Monitoring integration**: Health checks, metrics exposure

**Resource management:**
```yaml
services:
  app:
    deploy:
      resources:
        limits:
          cpus: '1.0'
          memory: 1G
        reservations:
          cpus: '0.5'
          memory: 512M
      restart_policy:
        condition: on-failure
        delay: 5s
        max_attempts: 3
        window: 120s
```

## Advanced Problem-Solving Patterns

### Cross-Platform Builds
```bash
# Multi-architecture builds
docker buildx create --name multiarch-builder --use
docker buildx build --platform linux/amd64,linux/arm64 \
  -t myapp:latest --push .
```

### Build Cache Optimization
```dockerfile
# Mount build cache for package managers
FROM node:22-alpine AS deps
WORKDIR /app
COPY package*.json ./
RUN --mount=type=cache,target=/root/.npm \
    npm ci --omit=dev
```

### Secrets Management
```dockerfile
# Build-time secrets (BuildKit)
FROM alpine
RUN --mount=type=secret,id=api_key \
    test -s /run/secrets/api_key
# Replace the size check with the reviewed build command that consumes this secret.
# Never print or persist the secret in an image layer.
```

### Health Check Strategies
```dockerfile
# Sophisticated health monitoring
COPY health-check.sh /usr/local/bin/
RUN chmod +x /usr/local/bin/health-check.sh
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD ["/usr/local/bin/health-check.sh"]
```

## Code Review Checklist

When reviewing Docker configurations, check that:

- [ ] Dependency files are copied before source code
- [ ] The final stage holds only runtime artifacts
- [ ] .dockerignore excludes environment files, secrets, VCS data and node_modules
- [ ] The container runs as a non-root user with a fixed UID and GID
- [ ] No secret is in ENV, ARG or an image layer
- [ ] Compose dependencies use a healthcheck condition where start order matters
- [ ] Only necessary ports are published, and backend networks are internal
- [ ] Development targets are separate from production

