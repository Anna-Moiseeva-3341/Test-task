FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y apache2 openssh-server procps sudo && apt-get clean && rm -rf /var/lib/apt/lists/*
RUN echo "ServerName localhost" >> /etc/apache2/apache2.conf
RUN mkdir /var/run/sshd
COPY index.html /var/www/html
COPY images.jpeg /var/www/html
RUN useradd -ms /bin/bash agentuser
RUN echo "agentuser:agentpass" | chpasswd
RUN usermod -aG sudo agentuser
RUN echo "agentuser ALL=(ALL) NOPASSWD: /usr/sbin/service, /usr/bin/pgrep, /usr/bin/tail" >> /etc/sudoers
EXPOSE 80
EXPOSE 22
CMD service ssh start && apachectl -D FOREGROUND