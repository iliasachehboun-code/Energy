# ===== FRONTEND DOCKERFILE =====
FROM node:18-alpine AS builder

WORKDIR /app

# Copier les fichiers nécessaires
COPY package*.json ./
RUN npm install

# Copier tout le projet et builder
COPY . .
RUN npm run build

# ===== SERVEUR DE PRODUCTION =====
FROM node:18-alpine

WORKDIR /app
COPY --from=builder /app/dist ./dist
RUN npm install -g serve

EXPOSE 3000

# Démarre le serveur statique
CMD ["serve", "-s", "dist", "-l", "3000"]
