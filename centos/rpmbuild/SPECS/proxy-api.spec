Name: proxy-api
Version: 1.0
Release: 1%{?dist}
Summary: Flask proxy API with Redis cache
Source0: proxy-api.tar.gz

License: MIT
BuildArch: noarch
Requires: python3, redis

%description
Flask-based proxy API with Redis caching.

%prep
%setup -q -n proxy-api

%install
mkdir -p %{buildroot}/opt/proxy
cp -r * %{buildroot}/opt/proxy/

mkdir -p %{buildroot}/etc/systemd/system
if [ -f proxy.service ]; then
    cp proxy.service %{buildroot}/etc/systemd/system/
fi

%files
/opt/proxy
/etc/systemd/system/proxy.service

%post
systemctl daemon-reload
systemctl enable proxy
systemctl start proxy

%changelog
* Tue Jan 20 2026 Arskain
- Initial build
