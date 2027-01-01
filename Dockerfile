# Glama introspection, offline tools only. No host volumes or credentials required.
FROM node:24-bookworm-slim
ENV DO_NOT_TRACK=1
RUN npm install -g --ignore-scripts --no-fund --no-audit tinyscale@0.24.2 && npm cache clean --force && mkdir /samples
USER node
WORKDIR /samples
ENTRYPOINT ["tinyscale", "mcp", "--local-dir", "/samples"]
