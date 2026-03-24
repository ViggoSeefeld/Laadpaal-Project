# Gebruik Node.js om Vue te draaien
FROM node:20-alpine

# Zet de werkmap in de container
WORKDIR /app

# Kopieer de package.json bestanden en installeer dependencies
COPY package*.json ./
RUN npm install

# Kopieer de rest van je frontend code
COPY . .

# Vertel Docker dat Vite op poort 5173 draait
EXPOSE 5173

# Start de development server
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]