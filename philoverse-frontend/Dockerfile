FROM node:18-alpine

WORKDIR /app

# Copy dependency files first (better caching)
COPY package*.json ./

# Install ALL deps (devDependencies included)
RUN npm install

# Copy the rest of the project
COPY . .

# Build using Docker-safe script
RUN npm run build-nolog

EXPOSE 8080

# Run dev server (or replace with prod server later)
CMD ["npm", "run", "dev-nolog"]
