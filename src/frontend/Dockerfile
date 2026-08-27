FROM node:22-alpine
WORKDIR /app
COPY src/frontend/package.json .
RUN npm install
COPY src/frontend .
CMD ["npm", "run", "dev"]
