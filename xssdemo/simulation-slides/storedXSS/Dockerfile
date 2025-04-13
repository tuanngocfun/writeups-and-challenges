# Dockerfile
FROM php:8.0-apache

# Install and enable mysqli
RUN docker-php-ext-install mysqli
RUN docker-php-ext-enable mysqli

# Copy your code into the container (optional if you’re mounting via volumes)
# COPY src/ /var/www/html/
