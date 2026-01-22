FROM nginx:alpine

# Remove default nginx config so I can use custom config
RUN rm /etc/nginx/conf.d/default.conf

COPY flask-app.conf etc/nginx/conf.d