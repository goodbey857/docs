## Docker Swarm {#docker-swarm}

此安装方法需要具备 Docker Swarm 相关的知识，因为它利用了 Stack 文件将 3 个独立的容器作为服务部署在 Docker Swarm 中。

它包含各自独立的 ChromaDB、Ollama 和 OpenWebUI 容器。
此外，其中还预填了[环境变量](https://docs.openwebui.com/reference/env-configuration)以进一步说明该配置。

:::info 为什么 ChromaDB 需要作为一个独立的容器运行

此 Stack 将 ChromaDB 正确地部署为一个**独立的 HTTP 服务器**容器，Open WebUI 通过 `CHROMA_HTTP_HOST` 和 `CHROMA_HTTP_PORT` 与之连接。这对于任何多 Worker 或多副本部署都是**必需的**。

默认的 ChromaDB 模式（不带 `CHROMA_HTTP_HOST`）使用的是本地 SQLite 支持的 `PersistentClient`，这**不是 fork 安全**的——来自多个 Worker 进程的并发写入会使 Uvicorn Worker 瞬间崩溃。将 ChromaDB 作为独立服务器运行可以通过使用 HTTP 连接而不是直接访问 SQLite 来避免此问题。

如果您计划将 `openWebUI` 服务扩展到多个副本，您还应该为主数据库切换到 PostgreSQL 并设置 Redis。有关完整要求，请参阅 [扩展与高可用指南](https://docs.openwebui.com/troubleshooting/multi-replica)。

:::

请根据您的硬件配置选择合适的命令：

- **在开始之前：**

  需要在宿主机上创建挂载卷所对应的目录，或者您可以指定自定义路径或卷。

  当前示例利用了一个独立的目录 `data`，该目录位于与 `docker-stack.yaml` 相同的目录下。

      - **例如：**

        ```bash
        mkdir -p data/open-webui data/chromadb data/ollama
        ```

- **获取 GPU 支持：**

#### docker-stack.yaml

    ```yaml
    version: '3.9'

    services:
      openWebUI:
        image: ghcr.io/open-webui/open-webui:main
        depends_on:
          - chromadb
          - ollama
        volumes:
          - ./data/open-webui:/app/backend/data
        environment:
          DATA_DIR: /app/backend/data
          OLLAMA_BASE_URLS: http://ollama:11434
          CHROMA_HTTP_PORT: 8000
          CHROMA_HTTP_HOST: chromadb
          CHROMA_TENANT: default_tenant
          VECTOR_DB: chroma
          WEBUI_NAME: Awesome ChatBot
          CORS_ALLOW_ORIGIN: "*" # 这是当前的默认值，在上线前需要修改
          RAG_EMBEDDING_ENGINE: ollama
          RAG_EMBEDDING_MODEL: nomic-embed-text-v1.5
          RAG_EMBEDDING_MODEL_TRUST_REMOTE_CODE: "True"
        ports:
          - target: 8080
            published: 8080
            mode: overlay
        deploy:
          replicas: 1
          restart_policy:
            condition: any
            delay: 5s
            max_attempts: 3

      chromadb:
        hostname: chromadb
        image: chromadb/chroma:0.5.15
        volumes:
          - ./data/chromadb:/chroma/chroma
        environment:
          - IS_PERSISTENT=TRUE
          - ALLOW_RESET=TRUE
          - PERSIST_DIRECTORY=/chroma/chroma
        ports:
          - target: 8000
            published: 8000
            mode: overlay
        deploy:
          replicas: 1
          restart_policy:
            condition: any
            delay: 5s
            max_attempts: 3
        healthcheck:
          test: ["CMD-SHELL", "curl localhost:8000/api/v1/heartbeat || exit 1"]
          interval: 10s
          retries: 2
          start_period: 5s
          timeout: 10s

      ollama:
        image: ollama/ollama:latest
        hostname: ollama
        ports:
          - target: 11434
            published: 11434
            mode: overlay
        deploy:
          resources:
            reservations:
              generic_resources:
                - discrete_resource_spec:
                    kind: "NVIDIA-GPU"
                    value: 0
          replicas: 1
          restart_policy:
            condition: any
            delay: 5s
            max_attempts: 3
        volumes:
          - ./data/ollama:/root/.ollama

    ```

- **其他要求：**

      1. 确保已启用 CUDA，请遵循您的操作系统和 GPU 指南。
      2. 启用 Docker GPU 支持，请参见 [Nvidia Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html " Nvidia 官网")。
      3. 遵循 [关于配置 Docker Swarm 以配合您的 GPU 的指南](https://gist.github.com/tomlankhorst/33da3c4b9edbde5c83fc1244f010815c#configuring-docker-to-work-with-your-gpus)。
   - 确保在 `/etc/nvidia-container-runtime/config.toml` 中启用了 *GPU Resource*，并通过取消注释 `swarm-resource = "DOCKER_RESOURCE_GPU"` 来启用 GPU 资源通告。更新每个节点上的这些文件后，必须重启 Docker 守护进程。

- **仅使用 CPU：**

    修改 `docker-stack.yaml` 中的 Ollama 服务，删除包含 `generic_resources:` 的行：

    ```yaml
        ollama:
      image: ollama/ollama:latest
      hostname: ollama
      ports:
        - target: 11434
          published: 11434
          mode: overlay
      deploy:
        replicas: 1
        restart_policy:
          condition: any
          delay: 5s
          max_attempts: 3
      volumes:
        - ./data/ollama:/root/.ollama
    ```

- **部署 Docker Stack：**

  ```bash
  docker stack deploy -c docker-stack.yaml -d super-awesome-ai
  ```
