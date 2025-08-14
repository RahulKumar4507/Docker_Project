# Node Base Image
FROM node:12.2.0-alpine

# Working Directory
WORKDIR /node

# Copy the Code
COPY . .

# Install The Dependencies
RUN npm install
RUN npm run test

# Expose the Appilication Port
EXPOSE 3000

# Run the Code
CMD ["node","app.js"]
