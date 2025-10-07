# === FRONTEND Dockerfile (React + Tailwind) ===
FROM node:18-alpine

# Set working directory
WORKDIR /app

# Copy package files first (for build cache)
COPY package*.json ./

# Install dependencies properly
RUN npm install --legacy-peer-deps

# Copy the entire project
COPY . .

# Build for production
RUN npm run build

# Install a lightweight static server
RUN npm install -g serve

# Expose port 3000
EXPOSE 3000

# Start production build
CMD ["serve", "-s", "build"]
