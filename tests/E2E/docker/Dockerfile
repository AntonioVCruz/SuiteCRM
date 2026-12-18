FROM composer:2@sha256:5b2137f112f939a92788ceb5e55f54859d9dbf467a44037cf7760bdda949f365 AS composer
FROM php:8.2-apache-bookworm@sha256:0937763605b7a1fa3070dc0682fe367b5974e3eb6aba2d3a44bb5f8b3469c93f

RUN apt-get update && apt-get install -y --no-install-recommends \
    git unzip curl libpng-dev libjpeg62-turbo-dev libfreetype6-dev \
    libicu-dev libzip-dev libonig-dev libxml2-dev \
    && docker-php-ext-configure gd --with-freetype --with-jpeg \
    && docker-php-ext-install -j2 gd intl zip mysqli pdo_mysql mbstring soap bcmath \
    && a2enmod rewrite headers expires \
    && rm -rf /var/lib/apt/lists/*
COPY --from=composer /usr/bin/composer /usr/local/bin/composer
RUN printf 'memory_limit=512M\nupload_max_filesize=32M\npost_max_size=32M\ndate.timezone=UTC\ndisplay_errors=Off\n' > /usr/local/etc/php/conf.d/e2e.ini \
    && printf '<Directory /var/www/html>\nAllowOverride All\nRequire all granted\n</Directory>\nServerName localhost\n' > /etc/apache2/conf-available/e2e.conf \
    && a2enconf e2e
WORKDIR /opt/suitecrm
COPY . .
ENV COMPOSER_ALLOW_SUPERUSER=1
RUN composer install --no-dev --prefer-dist --no-interaction --no-progress
ARG SOURCE_SHA
RUN test -n "$SOURCE_SHA" && printf '%s\n' "$SOURCE_SHA" > /opt/source-sha
COPY tests/E2E/docker/entrypoint.sh /usr/local/bin/suitecrm-e2e-entrypoint
COPY tests/E2E/scripts/*.php /opt/e2e/
ENTRYPOINT ["bash", "/usr/local/bin/suitecrm-e2e-entrypoint"]
CMD ["apache2-foreground"]
