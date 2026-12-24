%undefine _debugsource_packages
%define oname Kooha

Name:           kooha
Version:        2.3.2
Release:        1
Summary:        Elegantly record your screen
Group:          Video

License:        GPL-3.0-or-later
URL:            https://github.com/SeaDve/%{oname}
Source0:        https://github.com/SeaDve/Kooha/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        %{name}-%{version}-vendor.tar.xz
###	Generating Source1 archive
# from within source tree
# cargo vendor;tar -cJvf kooha-VERSION-vendor.tar.xz vendor
# place vendor archive alongside spec file and Source1

BuildSystem: meson

BuildRequires: pkgconfig(glib-2.0) >= 2.80
BuildRequires: pkgconfig(gio-2.0) >= 2.80
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires: pkgconfig(gtk4) >= 4.15.3
BuildRequires: pkgconfig(libadwaita-1) >= 1.6
BuildRequires: appstream
BuildRequires: gettext
BuildRequires: rust-packaging

Requires: pipewire
Requires: gstreamer1.0-pipewire
Requires: xdg-desktop-portal
Requires: gstreamer1.0-pulse
Requires: gstreamer1.0-audiosink
Requires: gstreamer1.0-audiosrc
Requires: gstreamer1.0-plugins-base
Requires: gstreamer1.0-plugins-good
Requires: gstreamer1.0-plugins-ugly
Recommends: gstreamer1.0-plugins-bad
Recommends: gstreamer1.0-libav

%description
Kooha is a simple screen recorder with a minimal interface.

%prep
%autosetup -n %{oname}-%{version} -p 1 -a 1
%cargo_prep -v vendor

%install -a
%find_lang %{name}

%post
%{_bindir}/touch --no-create %{_datadir}/icons/hicolor &>/dev/null || :

%postun
if [ $1 -eq 0 ]
then
    %{_bindir}/touch --no-create %{_datadir}/icons/hicolor &>/dev/null
    %{_bindir}/gtk-update-icon-cache %{_datadir}/icons/hicolor &>/dev/null || :
    %{_bindir}/glib-compile-schemas %{_datadir}/glib-2.0/schemas &> /dev/null || :
fi

%posttrans
%{_bindir}/glib-compile-schemas %{_datadir}/glib-2.0/schemas &> /dev/null || :
%{_bindir}/gtk-update-icon-cache %{_datadir}/icons/hicolor &>/dev/null || :

%files -f %{name}.lang 
%{_bindir}/kooha
%{_datadir}/kooha/
%{_datadir}/glib-2.0/schemas/*
%{_datadir}/applications/io.github.seadve.Kooha.desktop
%{_datadir}/icons/hicolor/*/apps/io.github.seadve.*
%{_datadir}/metainfo/*.xml
%{_datadir}/dbus-1/services/*.service
