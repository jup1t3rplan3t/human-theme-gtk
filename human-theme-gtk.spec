Name:		human-theme-gtk
Version:	3.1.0
Release:	1
URL:       	https://github.com/luigifab/human-theme
Source0:    %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Summary:	Human theme for GTK
License:	GPL-3.0-or-later AND LGPL-2.1-or-later AND CC-BY-SA-3.0
Group:		Themes/GTK

BuildArch:     noarch
BuildRequires: aspell-fr
Recommends:    dmz-cursor-themes
Recommends:    mate-icon-theme
Recommends:    gtk-murrine-engine

%description
Human theme for GTK that works with GTK 2.24 (with gtk-murrine-engine), GTK 3.24, and GTK 4.12. Intended for MATE and XFCE.

%prep
%setup -q -n human-theme-%{version}
sed -i 's/IconTheme=gnome/IconTheme=mate/g' src/*/index.theme

%install
install -dm 755 %{buildroot}%{_datadir}/themes/

cp -a src/Human/           %{buildroot}%{_datadir}/themes/
cp -a src/Human-blue/      %{buildroot}%{_datadir}/themes/
cp -a src/Human-green/     %{buildroot}%{_datadir}/themes/
cp -a src/Human-orange/    %{buildroot}%{_datadir}/themes/

install -Dpm 644 data/profile.sh %{buildroot}%{_sysconfdir}/profile.d/%{name}.sh

%files
%license LICENSE
%doc README.md
%config(noreplace) %{_sysconfdir}/profile.d/%{name}.sh
%{_datadir}/themes/Human/
%{_datadir}/themes/Human-blue/
%{_datadir}/themes/Human-green/
%{_datadir}/themes/Human-orange/
