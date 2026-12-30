FROM php:8.0-apache

RUN a2enmod rewrite deflate expires headers

COPY .docker/apache.conf /etc/apache2/sites-available/000-default.conf

WORKDIR /var/www/html/public

EXPOSE 80
