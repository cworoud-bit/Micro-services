FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
# تأكد من نسخ كل شيء بما في ذلك index.js والمجلدات (controllers, models, services)
COPY . . 
EXPOSE 8002
CMD ["node", "index.js"]